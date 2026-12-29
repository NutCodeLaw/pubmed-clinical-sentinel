#!/usr/bin/env python3
"""
PubMed Clinical Sentinel (v3.1.0-HQ — Lean Top-5 Trending & Dynamic Weekly Arena)
Master Automated 7-Track Clinical Pharmacy Intelligence & Battle Arena Pipeline:
Core Clinic Tracks (Fixed Foundation):
1. Asthma & COPD Pharmacotherapy
2. Smoking Cessation Pharmacotherapy
3. Schizophrenia & Psychopharmacology
Broad Trending & Clinical Pharmacy Safety Tracks:
4. Hot Drug Trials & Landmark Pharmacotherapy (Diverse Diseases)
5. Clinical Pharmacy Services, MTM & Medication Adherence
6. Medication Safety, ADR, Drug Interactions & High-Alert Drugs
7. Rational Drug Use: Antimicrobial Stewardship (AMS) & Deprescribing

Upgrades in v3.1.0-HQ:
- Lean Top-5 Weekly Quota (3 Core Clinics + Top 2 Broad Tracks, 1:1 with Battle Arena)
- Strict Zero-Repeat Policy: Persists ONLY displayed winning PMIDs (<=5) to seen_pmids.json
- Section-Aware Abstract Condenser: Fixes negative-slice bug, packs CONCLUSIONS + RESULTS first
- Popularity & Impact Scoring (0-100): Adds PubMed Best-Match Rank + Hot Clinical Buzz weights
- Ultra-Safe 3-Call Lean Interactions API (gemini-4-hydrogen, thinking_level=low, token telemetry)

Author: ภก.รัฐนนท์ แสงไทยทวีพร, เภสัชกรชำนาญการ
Hospital: โรงพยาบาลเสิงสาง (ประธานทีม Information Management - IM)
"""

import os
import sys
import re
import json
import time
import glob
import html as html_lib
import datetime
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
import copy

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
DOCS_DIR = os.path.join(BASE_DIR, "docs")

# Auto-load local .env if present (Zero external dependencies)
ENV_FILE = os.path.join(BASE_DIR, ".env")
if os.path.exists(ENV_FILE):
    try:
        with open(ENV_FILE, "r", encoding="utf-8") as _f:
            for _line in _f:
                _line = _line.strip()
                if _line and not _line.startswith("#") and "=" in _line:
                    _k, _v = _line.split("=", 1)
                    os.environ.setdefault(_k.strip(), _v.strip())
    except Exception:
        pass

SEEN_FILE = os.path.join(DATA_DIR, "seen_pmids.json")
CACHE_FILE = os.path.join(DATA_DIR, "latest_articles_cache.json")
PAYLOAD_FILE = os.path.join(DATA_DIR, "latest_sentinel_payload.json")

NCBI_ESEARCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
NCBI_EFETCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
USER_AGENT = "PubMedClinicalSentinel/3.0-HQ (+https://github.com/NutCodeLaw/pubmed-clinical-sentinel; Soeng Sang Hospital IM Team)"

REPORT_START_MARKER = "<!-- SENTINEL_REPORT_START -->"
REPORT_END_MARKER = "<!-- SENTINEL_REPORT_END -->"

TRACK_CONFIGS = [
    {
        "id": "asthma_copd",
        "pill_label": "🫁 Asthma/COPD",
        "name": "Asthma & COPD Pharmacotherapy",
        "name_th": "เภสัชบำบัดโรคหอบหืดและปอดอุดกั้นเรื้อรัง (Asthma & COPD Clinic)",
        "icon": "🫁",
        "days": 7,
        "window_ladder": [7, 30, 90],
        "max_results": 1,
        "query": (
            '("Asthma"[Mesh] OR "Pulmonary Disease, Chronic Obstructive"[Mesh] OR asthma[tiab] OR COPD[tiab]) '
            'AND ("Drug Therapy"[sh] OR pharmacotherapy[tiab] OR inhaler[tiab] OR "triple therapy"[tiab] '
            'OR biologic[tiab] OR LAMA[tiab] OR LABA[tiab] OR corticosteroid*[tiab] OR budesonide[tiab] '
            'OR ensifentrine[tiab] OR dupilumab[tiab] OR mepolizumab[tiab] OR benralizumab[tiab] OR tezepelumab[tiab]) '
            'AND ("Randomized Controlled Trial"[pt] OR "Clinical Trial"[pt] OR "Systematic Review"[pt] '
            'OR "Meta-Analysis"[pt] OR "Practice Guideline"[pt] OR randomized[tiab] OR meta-analysis[tiab]) '
            'NOT ("Animals"[Mesh] NOT "Humans"[Mesh])'
        )
    },
    {
        "id": "smoking_cessation",
        "pill_label": "🚭 เลิกบุหรี่ (Smoking)",
        "name": "Smoking Cessation Pharmacotherapy",
        "name_th": "เภสัชบำบัดช่วยเลิกบุหรี่ (Smoking Cessation / คลินิกฟ้าใส)",
        "icon": "🚭",
        "days": 7,
        "window_ladder": [7, 30, 90],
        "max_results": 1,
        "query": (
            '("Smoking Cessation"[Mesh] OR "smoking cessation"[tiab] OR "tobacco cessation"[tiab] OR "quit smoking"[tiab] OR vaping[tiab]) '
            'AND (varenicline[tiab] OR bupropion[tiab] OR cytisine[tiab] OR cytisinicline[tiab] OR "nicotine replacement"[tiab] '
            'OR NRT[tiab] OR pharmacotherapy[tiab] OR "Drug Therapy"[sh] OR nortriptyline[tiab]) '
            'AND ("Randomized Controlled Trial"[pt] OR "Clinical Trial"[pt] OR "Systematic Review"[pt] '
            'OR "Meta-Analysis"[pt] OR "Practice Guideline"[pt] OR randomized[tiab] OR meta-analysis[tiab]) '
            'NOT ("Animals"[Mesh] NOT "Humans"[Mesh])'
        )
    },
    {
        "id": "schizophrenia_psych",
        "pill_label": "🧠 จิตเภท (Schizophrenia)",
        "name": "Schizophrenia & Psychopharmacology",
        "name_th": "เภสัชบำบัดโรคจิตเภทและยาจิตเวช (Schizophrenia & Psychopharmacology Clinic)",
        "icon": "🧠",
        "days": 7,
        "window_ladder": [7, 30, 90],
        "max_results": 1,
        "query": (
            '("Schizophrenia"[Mesh] OR schizophrenia[tiab] OR schizoaffective[tiab] OR psychosis[tiab] OR "treatment-resistant schizophrenia"[tiab]) '
            'AND ("Antipsychotic Agents"[Mesh] OR antipsychotic*[tiab] OR clozapine[tiab] OR risperidone[tiab] OR olanzapine[tiab] '
            'OR aripiprazole[tiab] OR paliperidone[tiab] OR quetiapine[tiab] OR haloperidol[tiab] OR xanomeline[tiab] '
            'OR cariprazine[tiab] OR brexpiprazole[tiab] OR "long-acting injectable"[tiab]) '
            'AND ("Randomized Controlled Trial"[pt] OR "Clinical Trial"[pt] OR "Systematic Review"[pt] '
            'OR "Meta-Analysis"[pt] OR "Practice Guideline"[pt] OR randomized[tiab] OR meta-analysis[tiab]) '
            'NOT ("Animals"[Mesh] NOT "Humans"[Mesh])'
        )
    },
    {
        "id": "trending_drug_trials",
        "pill_label": "🔥 Hot Drug Trials",
        "name": "Hot Drug Trials & Landmark Pharmacotherapy",
        "name_th": "งานวิจัยยาตัวท็อปหลากหลายโรค (Hot Drug Trials • Top Core Journals)",
        "icon": "🔥",
        "days": 7,
        "window_ladder": [7, 30, 90],
        "max_results": 1,
        "query": (
            '(jsubsetaim[text] OR "N Engl J Med"[ta] OR "Lancet"[ta] OR "JAMA"[ta] OR "BMJ"[ta] '
            'OR "Ann Intern Med"[ta] OR "Nat Med"[ta] OR "Circulation"[ta] OR "J Am Coll Cardiol"[ta] OR "Diabetes Care"[ta]) '
            'AND ("Drug Therapy"[sh] OR pharmacotherapy[tiab] OR "drug therapy"[tiab] OR inhibitor[tiab] '
            'OR agonist[tiab] OR "monoclonal antibody"[tiab] OR SGLT2[tiab] OR GLP-1[tiab] OR oral[tiab]) '
            'AND ("Randomized Controlled Trial"[pt] OR "Meta-Analysis"[pt] OR "Systematic Review"[pt] OR "Practice Guideline"[pt]) '
            'NOT ("Animals"[Mesh] NOT "Humans"[Mesh])'
        )
    },
    {
        "id": "clinical_pharmacy_practice",
        "pill_label": "💊 Clinical Pharmacy",
        "name": "Clinical Pharmacy Services & Adherence",
        "name_th": "งานบริบาลเภสัชกรรมคลินิก & ความร่วมมือในการใช้ยา (Clinical Pharmacy & MTM)",
        "icon": "💊",
        "days": 7,
        "window_ladder": [7, 30, 90],
        "max_results": 1,
        "query": (
            '("clinical pharmacist"[tiab] OR "pharmacist-led"[tiab] OR "pharmaceutical care"[tiab] '
            'OR "medication therapy management"[tiab] OR "medication reconciliation"[tiab] OR "Pharmacy Service, Hospital"[Mesh] '
            'OR ("medication adherence"[tiab] AND (pharmacist*[tiab] OR intervention[tiab]))) '
            'AND ("Randomized Controlled Trial"[pt] OR "Clinical Trial"[pt] OR "Systematic Review"[pt] '
            'OR "Meta-Analysis"[pt] OR randomized[tiab] OR meta-analysis[tiab]) '
            'NOT ("Animals"[Mesh] NOT "Humans"[Mesh])'
        )
    },
    {
        "id": "drug_safety_adr",
        "pill_label": "⚠️ Drug Safety & ADR",
        "name": "Medication Safety, ADR & High-Alert Drugs",
        "name_th": "ความปลอดภัยด้านยา, ADR, Drug Interactions & High-Alert Drugs",
        "icon": "⚠️",
        "days": 7,
        "window_ladder": [7, 30, 90],
        "max_results": 1,
        "query": (
            '("Drug-Related Side Effects and Adverse Reactions"[Mesh] OR "adverse drug reaction*"[tiab] OR "adverse drug event*"[tiab] '
            'OR "drug-drug interaction*"[tiab] OR pharmacovigilance[tiab] OR "medication error*"[tiab] OR "high-alert"[tiab] '
            'OR (("warfarin"[tiab] OR apixaban[tiab] OR rivaroxaban[tiab] OR "QT prolongation"[tiab] OR nephrotoxicity[tiab]) AND (bleeding[tiab] OR safety[tiab]))) '
            'AND ("Randomized Controlled Trial"[pt] OR "Clinical Trial"[pt] OR "Systematic Review"[pt] '
            'OR "Meta-Analysis"[pt] OR "Practice Guideline"[pt] OR meta-analysis[tiab]) '
            'NOT ("Animals"[Mesh] NOT "Humans"[Mesh])'
        )
    },
    {
        "id": "ams_deprescribing",
        "pill_label": "🛡️ AMS & Deprescribing",
        "name": "Rational Drug Use: AMS & Deprescribing",
        "name_th": "การใช้ยาสมเหตุผล: จัดการยาปฏิชีวนะ & ลดยาไม่เหมาะสม (AMS & Deprescribing)",
        "icon": "🛡️",
        "days": 7,
        "window_ladder": [7, 30, 90],
        "max_results": 1,
        "query": (
            '("Antimicrobial Stewardship"[Mesh] OR "antimicrobial stewardship"[tiab] '
            'OR (("short-course"[tiab] OR "short course"[tiab]) AND (antibiotic*[tiab] OR antimicrobial*[tiab])) '
            'OR "Deprescriptions"[Mesh] OR deprescribing[tiab] OR "Inappropriate Prescribing"[Mesh] OR "Beers criteria"[tiab] OR STOPP[tiab]) '
            'AND ("Randomized Controlled Trial"[pt] OR "Clinical Trial"[pt] OR "Systematic Review"[pt] '
            'OR "Meta-Analysis"[pt] OR "Practice Guideline"[pt] OR randomized[tiab] OR meta-analysis[tiab]) '
            'NOT ("Animals"[Mesh] NOT "Humans"[Mesh])'
        )
    }
]

# Dynamic Multi-Bout Showdown Registry (7-Track Fallback Gold Standards when Gemini API is unavailable)
DEFAULT_SHOWDOWN_BOUTS = [
    {
        "bout_id": "asthma_copd",
        "track_id": "asthma_copd",
        "tab_label": "🫁 Inhaler: Triple vs Dual",
        "headline": "🫁 ศึกมวยคู่เอก: Single-Inhaler Triple Therapy vs Dual Bronchodilators ในผู้ป่วย COPD กำเริบบ่อย",
        "red_name": "Single Inhaler Triple",
        "red_sub": "ICS/LAMA/LABA พ่นวันละ 1 ครั้ง",
        "blue_name": "Dual Bronchodilators",
        "blue_sub": "LAMA+LABA สูตร 2 ตัวยา",
        "rounds": [
            {"title": "🥊 ยก 1: ลดอัตรา Acute Exacerbation", "verdict": "Triple ชนะขาด (ลดกำเริบลง ~25%)", "red_pct": 85, "blue_pct": 40},
            {"title": "🥊 ยก 2: Adherence ในการพ่นยา", "verdict": "กระบอกเดียววันละครั้ง พ่นครบกว่า", "red_pct": 88, "blue_pct": 48},
            {"title": "🥊 ยก 3: ความเสี่ยงปอดอักเสบ (Pneumonia Risk)", "verdict": "Dual นำเล็กน้อย (ไม่มี ICS)", "red_pct": 45, "blue_pct": 75}
        ],
        "verdict_text": "ผู้ป่วย COPD กลุ่ม High-Risk ที่มีประวัติกำเริบจน Admit สูตร Triple คุ้มค่าสูงสุดในการตัดวงจร Re-admission ของ รพ.เสิงสาง!",
        "punchline": "Triple Therapy ลด Exacerbation ขาดลอยในกลุ่มเสี่ยงสูง ตัดวงจร Re-admission"
    },
    {
        "bout_id": "smoking_cessation",
        "track_id": "smoking_cessation",
        "tab_label": "🚭 คลินิกฟ้าใส: Smoking Cessation",
        "headline": "🚭 ศึกมวยคู่เอก: Pharmacotherapy ช่วยเลิกบุหรี่และคุมน้ำหนักตัว (คลินิกฟ้าใส รพ.เสิงสาง)",
        "red_name": "Varenicline / Cytisine",
        "red_sub": "Partial Nicotinic Agonist",
        "blue_name": "Bupropion + ชาหญ้าดอกขาว",
        "blue_sub": "สูตรพร้อมใช้ในคลัง รพ.เสิงสาง",
        "rounds": [
            {"title": "🥊 ยก 1: อัตราเลิกบุหรี่ต่อเนื่อง (Continuous Abstinence)", "verdict": "กลุ่ม Partial Agonist นำเล็กน้อย", "red_pct": 84, "blue_pct": 68},
            {"title": "🥊 ยก 2: คุมน้ำหนักตัว & ความอยากบุหรี่", "verdict": "Bupropion เด่นเรื่องคุมน้ำหนักไม่ให้พุ่ง", "red_pct": 55, "blue_pct": 82},
            {"title": "🥊 ยก 3: ความพร้อมเบิกจ่ายใน รพ.ชุมชน", "verdict": "Bupropion + หญ้าดอกขาว พร้อมจ่ายทันที!", "red_pct": 40, "blue_pct": 90}
        ],
        "verdict_text": "หน้างานคลินิกฟ้าใส รพ.เสิงสาง ใช้ Bupropion + ชาหญ้าดอกขาว พร้อมคัดกรองประวัติชักและปรับพฤติกรรม คุ้มค่าและเบิกจ่ายได้จริง!",
        "punchline": "คลินิกฟ้าใส รพ.เสิงสาง ชู Bupropion + หญ้าดอกขาว คุมอยากยาและน้ำหนักดีเยี่ยม"
    },
    {
        "bout_id": "schizophrenia_psych",
        "track_id": "schizophrenia_psych",
        "tab_label": "🧠 จิตเภท: LAI vs Oral",
        "headline": "🧠 ศึกมวยคู่เอก: Long-Acting Injectable (LAI) Antipsychotics vs ยากินรายวัน ในผู้ป่วยจิตเภท",
        "red_name": "LAI Antipsychotic",
        "red_sub": "ยาฉีดออกฤทธิ์เนิ่น 1–3 เดือน",
        "blue_name": "Oral Antipsychotics",
        "blue_sub": "ยากิน Risperidone / Olanzapine รายวัน",
        "rounds": [
            {"title": "🥊 ยก 1: ป้องกัน Relapse & นอน รพ. ซ้ำ", "verdict": "LAI ชนะขาด! (ลด Relapse 30–40%)", "red_pct": 88, "blue_pct": 42},
            {"title": "🥊 ยก 2: Medication Adherence ในระยะยาว", "verdict": "LAI ชนะใส ตัดปัญหาผู้ป่วยลืมกินยา", "red_pct": 92, "blue_pct": 38},
            {"title": "🥊 ยก 3: ความยืดหยุ่นปรับขนาดยา & ราคายา", "verdict": "ยากินปรับขนาดง่ายและต้นทุนต่อเม็ดถูกกว่า", "red_pct": 45, "blue_pct": 82}
        ],
        "verdict_text": "ผู้ป่วยจิตเภทที่มีประวัติขาดยาหรือ Re-admission บ่อย การใช้ยาฉีดออกฤทธิ์เนิ่น (LAI) หรือติดตาม Clozapine ANC อย่างเป็นระบบช่วยลดค่าใช้จ่ายแอดมิดได้มหาศาล!",
        "punchline": "LAI Antipsychotics ลด Relapse & Re-admission ชัดเจน ตัดปัญหาขาดยาเรื้อรัง"
    },
    {
        "bout_id": "trending_drug_trials",
        "track_id": "trending_drug_trials",
        "tab_label": "🔥 Hot Drug Trials",
        "headline": "🔥 ศึกมวยคู่เอก: ยากลุ่ม Organ-Protective (SGLT2i / GLP-1RA) vs Standard Care เดิม",
        "red_name": "SGLT2i / GLP-1RA",
        "red_sub": "Cardio-Renal-Metabolic Protection",
        "blue_name": "Standard Care เดิม",
        "blue_sub": "คุมน้ำตาล/ความดันแบบเดิม",
        "rounds": [
            {"title": "🥊 ยก 1: ลด Mortality & Heart Failure Admission", "verdict": "Organ-Protective ชนะขาด (DM & Non-DM)", "red_pct": 86, "blue_pct": 38},
            {"title": "🥊 ยก 2: ชะลอ eGFR Decline ป้องกันฟอกไต", "verdict": "ลดความเสี่ยงไตวายระยะสุดท้ายชัดเจน", "red_pct": 85, "blue_pct": 40},
            {"title": "🥊 ยก 3: ความคุ้มค่าต่อโรงพยาบาล (BI-HQ ROI)", "verdict": "Dapagliflozin ในบัญชีช่วยเซฟงบแอดมิดระยะยาว", "red_pct": 88, "blue_pct": 35}
        ],
        "verdict_text": "หลักฐานจาก Landmark Trials ยืนยันการเลือกยาที่มีผลป้องกันอวัยวะ (เช่น Dapagliflozin ในคลังยา รพ.เสิงสาง) ช่วยลดการนอน รพ. ซ้ำได้จริง!",
        "punchline": "SGLT2i ชนะขาดทั้งลด HF Admission และชะลอไตเสื่อม คุ้มค่า High ROI"
    },
    {
        "bout_id": "clinical_pharmacy_practice",
        "track_id": "clinical_pharmacy_practice",
        "tab_label": "💊 Clinical Pharmacy",
        "headline": "💊 ศึกมวยคู่เอก: Pharmacist-Led MTM & Discharge Counseling vs การจ่ายยาปกติ",
        "red_name": "Pharmacist-Led MTM",
        "red_sub": "Med Rec + Counseling + Tele-follow-up",
        "blue_name": "Usual Dispensing",
        "blue_sub": "จ่ายยาตามใบสั่งมาตรฐานเดิม",
        "rounds": [
            {"title": "🥊 ยก 1: เพิ่ม Medication Adherence ครบ 80%+", "verdict": "ทีมเภสัชกรติดตามช่วยเพิ่ม Adherence ชัดเจน", "red_pct": 85, "blue_pct": 52},
            {"title": "🥊 ยก 2: ดักจับ DRPs / Medication Errors", "verdict": "ชนะน็อค! ดักจับปัญหายาซ้ำซ้อน/ขนาดยาผิด", "red_pct": 92, "blue_pct": 30},
            {"title": "🥊 ยก 3: ลด 30-Day Hospital Readmission", "verdict": "Med Rec ก่อนกลับบ้านลดแอดมิดซ้ำได้จริง", "red_pct": 80, "blue_pct": 45}
        ],
        "verdict_text": "บทบาทเภสัชกรคลินิกในการทำ Med Rec, สอนเทคนิคพ่นยา และติดตามอาการผ่านคลินิกเฉพาะทาง ช่วยลดความคลาดเคลื่อนทางยาและสร้างคุณค่าชัดเจน!",
        "punchline": "Pharmacist-Led MTM & Med Rec ดักจับ DRPs ขาดลอย ลดแอดมิดซ้ำใน 30 วัน"
    },
    {
        "bout_id": "drug_safety_adr",
        "track_id": "drug_safety_adr",
        "tab_label": "⚠️ Drug Safety & HAD",
        "headline": "⚠️ ศึกมวยคู่เอก: Proactive HAD Monitoring & Safer DOACs vs การติดตามแบบตั้งรับ",
        "red_name": "Proactive Safety Alert",
        "red_sub": "คัดกรอง CrCl/INR + เลือกยาเลือดออกต่ำ",
        "blue_name": "Reactive Monitoring",
        "blue_sub": "รอติดตามเมื่อเกิดอาการไม่พึงประสงค์",
        "rounds": [
            {"title": "🥊 ยก 1: ป้องกัน Major & GI Bleeding", "verdict": "คัดกรองความเสี่ยงล่วงหน้าลด Bleeding ชัดเจน", "red_pct": 86, "blue_pct": 38},
            {"title": "🥊 ยก 2: ดักจับ Drug-Drug Interactions (CYP/QTc)", "verdict": "ป้องกันอันตรกิริยา Warfarin/ยาจิตเวชได้ทันท่วงที", "red_pct": 90, "blue_pct": 32},
            {"title": "🥊 ยก 3: ลดต้นทุนรักษา ADE & ค่านอน รพ.", "verdict": "คุ้มค่ากว่ามากเมื่อเทียบกับค่าแก้ภาวะเลือดออก", "red_pct": 88, "blue_pct": 35}
        ],
        "verdict_text": "การประเมิน CrCl ก่อนจ่าย DOACs, คุม Target INR ในคลินิกวาร์ฟาริน และคัดกรอง QTc/ANC ในยาจิตเวช คือกุญแจหลักของความปลอดภัยด้านยา รพ.เสิงสาง!",
        "punchline": "Proactive HAD & ADR Screening ลด Major Bleeding และดักจับ DDI ก่อนเกิดอันตราย"
    },
    {
        "bout_id": "ams_deprescribing",
        "track_id": "ams_deprescribing",
        "tab_label": "🛡️ AMS & Deprescribing",
        "headline": "🛡️ ศึกมวยคู่เอก: Short-Course Antibiotics & Stepwise Deprescribing vs สูตรยาว/ใช้ยาเกินจำเป็น",
        "red_name": "Short-Course & Tapering",
        "red_sub": "RDU 3–5 วัน & ถอนยาส่วนเกินตามเกณฑ์",
        "blue_name": "Long-Course / Polypharmacy",
        "blue_sub": "7–10 วัน & กินยาเดิมสะสมต่อเนื่อง",
        "rounds": [
            {"title": "🥊 ยก 1: ประสิทธิผลทางคลินิก (Clinical Cure)", "verdict": "เสมอกัน! (Non-inferior สมบูรณ์แบบ)", "red_pct": 50, "blue_pct": 50},
            {"title": "🥊 ยก 2: ลดเชื้อดื้อยา (AMR) & การหกล้มผู้สูงอายุ", "verdict": "สูตรสั้น + Deprescribing ชนะน็อค!", "red_pct": 88, "blue_pct": 32},
            {"title": "🥊 ยก 3: ประหยัดงบค่ายาส่วนเกิน รพ.", "verdict": "ลดมูลค่ายาส่วนเกินได้ถึง 30–40%", "red_pct": 90, "blue_pct": 30}
        ],
        "verdict_text": "จ่ายยาปฏิชีวนะสูตรสั้นใน Non-severe CAP/UTI และทำ Stepwise Deprescribing ยานอนหลับ/PPI ในผู้สูงอายุ ปลอดภัยเท่าเดิม ประหยัดงบและลดเชื้อดื้อยา!",
        "punchline": "Short-Course AMS & Deprescribing หายเท่ากัน ลดเชื้อดื้อยา-หกล้ม-ค่ายาส่วนเกิน"
    }
]


def load_json_file(filepath, default_val):
    if os.path.exists(filepath):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"[WARN] Could not read {filepath}: {e}")
    return default_val


def save_json_file(filepath, data):
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


# Fix #1: Smart 3,000-character abstract preservation (keeps both start and RESULTS/CONCLUSIONS tail)
def smart_truncate_abstract(abstract_text, max_chars=950):
    """Section-aware abstract condenser prioritizing CONCLUSIONS & RESULTS; guaranteed <= max_chars."""
    if not abstract_text:
        return "Abstract not available."
    text = re.sub(r"[ \t]+", " ", abstract_text).strip()
    if len(text) <= max_chars:
        return text

    max_chars = max(80, int(max_chars))
    sec_pattern = re.compile(
        r"(?m)^([A-Z][A-Z0-9 /\-]{2,28}):\s*(.+?)(?=\n\s*[A-Z][A-Z0-9 /\-]{2,28}:|\Z)",
        re.DOTALL,
    )
    sections = [
        (m.group(1).strip().upper(), re.sub(r"\s+", " ", m.group(2)).strip())
        for m in sec_pattern.finditer(text)
    ]
    if sections:
        priority_order = [
            ("CONCLUSIONS", "CONCLUSION", "INTERPRETATION", "SUMMARY", "MEANING"),
            ("RESULTS", "FINDINGS", "MAIN OUTCOMES AND MEASURES"),
            ("OBJECTIVE", "OBJECTIVES", "PURPOSE", "IMPORTANCE"),
            ("METHODS", "DESIGN, SETTING, AND PARTICIPANTS", "PATIENTS AND METHODS"),
        ]
        # Share budget smartly so verbose CONCLUSIONS never starves RESULTS (which holds HR/OR/p-value)
        present_groups = []
        used_idx = set()
        for group in priority_order:
            for idx, (lbl, body) in enumerate(sections):
                if idx in used_idx:
                    continue
                if any(lbl.startswith(k) for k in group):
                    used_idx.add(idx)
                    present_groups.append((group[0], f"{lbl}: {body}"))
                    break
        if present_groups:
            chosen = []
            remaining = max_chars
            has_results = any(g == "RESULTS" for g, _ in present_groups)
            has_conc = any(g == "CONCLUSIONS" for g, _ in present_groups)
            for pos, (gname, piece) in enumerate(present_groups):
                sep = "\n" if chosen else ""
                budget = remaining - len(sep)
                if budget < 40:
                    continue
                # If both CONCLUSIONS and RESULTS exist, cap CONCLUSIONS so RESULTS keeps room
                if gname == "CONCLUSIONS" and has_results and has_conc:
                    cap_share = max(80, int(max_chars * 0.45))
                    budget = min(budget, cap_share)
                elif gname == "RESULTS" and pos < len(present_groups) - 1 and max_chars >= 700:
                    budget = min(budget, max(160, int(max_chars * 0.50)))
                if len(piece) > budget:
                    piece = piece[: max(0, budget - 3)].rstrip() + "..."
                chosen.append(piece)
                remaining -= len(sep) + len(piece)
            if chosen:
                return "\n".join(chosen)[:max_chars]

    # Safe proportional head + tail fallback (never negative slice)
    marker = "\n...[ย่อ]...\n"
    avail = max_chars - len(marker)
    if avail <= 20:
        return text[:max_chars]
    head_len = max(10, int(avail * 0.35))
    tail_len = max(10, avail - head_len)
    return f"{text[:head_len].rstrip()}{marker}{text[-tail_len:].lstrip()}"[:max_chars]


# Fix #2: Comma-aware sample size extractor (handles N = 1,222 and multi-arm cohorts)
def extract_sample_size(title, abstract_text):
    combined = f"{title} {abstract_text}"
    candidates = []

    # Pattern 1: Explicit N = 1,222 or n = 49 (ignore study/center counts like n = 7 studies/hospitals)
    for match in re.finditer(
        r'\b[Nn]\s*=\s*([\d,]+)(?!\s*(?:studies|trials|articles|countries|hospitals|centers|centres|reviews|rcts|cohorts|databases))\b',
        combined,
        flags=re.IGNORECASE
    ):
        raw_num = match.group(1).replace(",", "").strip()
        if raw_num.isdigit():
            val = int(raw_num)
            if val > 0:
                candidates.append(val)

    # Pattern 2: "1,222 patients / participants / older adults / children"
    for match in re.finditer(
        r'(?<!in\s)(?<!since\s)(?<!during\s)(?<!year\s)\b(\d[\d,]*)\s+(?:patients|participants|subjects|adults|children|adolescents|individuals|residents)\b',
        combined,
        flags=re.IGNORECASE
    ):
        raw_str = match.group(1).strip()
        raw_num = raw_str.replace(",", "")
        if raw_num.isdigit():
            val = int(raw_num)
            has_comma = "," in raw_str
            # Filter out likely calendar years unless separated by comma or large cohort
            if val >= 10 and (has_comma or not (1990 <= val <= 2035)):
                candidates.append(val)

    return max(candidates) if candidates else None


NUMBER_WORDS = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
    "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15,
    "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19, "twenty": 20
}


def extract_evidence_badge(title, abstract_text, extracted_n=None):
    """
    Intelligently identifies study design and sample size/study count so that 'N=None' is NEVER displayed.
    Extracts number of studies/trials for Systematic Reviews & Meta-Analyses (e.g. '📚 19 Studies (SR/MA)'),
    marks RCTs (e.g. '👥 N=1,222 (RCT)'), and categorizes Preclinical/Translational models.
    """
    combined = f"{title} {abstract_text}".strip()
    combined_lower = combined.lower()

    # 1. Search for number of studies / trials in SR/MA
    study_count = None
    m_studies = re.search(
        r'\b(\d+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty)\s+(?:studies|trials|clinical trials|articles|rcts|cohorts)\b',
        combined_lower
    )
    if m_studies:
        raw_val = m_studies.group(1)
        if raw_val.isdigit():
            study_count = int(raw_val)
        elif raw_val in NUMBER_WORDS:
            study_count = NUMBER_WORDS[raw_val]

    # Detect study design keywords (word-boundary regex avoids substrings like 'unmatched' matching 'nma')
    is_nma = "network meta-analysis" in combined_lower or bool(re.search(r"\bnma\b", combined_lower))
    is_sr = "systematic review" in combined_lower
    is_ma = "meta-analysis" in combined_lower or "meta analysis" in combined_lower
    is_rct = (
        "randomized" in combined_lower
        or "randomised" in combined_lower
        or bool(re.search(r"\brct\b", combined_lower))
        or "clinical trial" in combined_lower
    )
    is_qualitative = "qualitative" in combined_lower
    is_guideline = "guideline" in combined_lower or "consensus" in combined_lower or "recommendations" in combined_lower
    is_animal = any(kw in combined_lower for kw in ["mouse model", "mice", "rat model", "rats", "in vivo", "bleomycin-induced"])
    is_invitro = any(kw in combined_lower for kw in ["in vitro", "in silico", "molecular dynamics", "supramolecular", "nanoplatform", "cell culture"])

    # If patient sample size N is available (ignore tiny N < 15 noise on SR/MA like N=7 included databases/regions)
    if extracted_n and (extracted_n >= 15 or not (is_sr or is_ma)):
        if study_count and (is_sr or is_ma):
            design_tag = "SR/NMA" if is_nma else ("SR/MA" if (is_sr and is_ma) else "SR")
            return f"📚 {study_count} Studies ({design_tag}) • 👥 N={extracted_n:,}"
        elif is_sr or is_ma:
            design_tag = "SR/NMA" if is_nma else ("SR/MA" if (is_sr and is_ma) else "Meta-Analysis")
            return f"📚 {design_tag} • 👥 N={extracted_n:,}"
        elif is_rct:
            return f"👥 N={extracted_n:,} (RCT)"
        else:
            return f"👥 N={extracted_n:,}"

    # If no patient sample size N was found
    if study_count and (is_sr or is_ma or is_qualitative):
        design_tag = "SR/NMA" if is_nma else ("Qualitative SR" if is_qualitative else "SR/MA")
        return f"📚 {study_count} Studies ({design_tag})"

    if is_nma:
        return "📚 Network Meta-Analysis (NMA)"
    if is_sr and is_ma:
        return "📚 Systematic Review & Meta-Analysis"
    if is_sr:
        if is_qualitative:
            return "📚 Qualitative Systematic Review"
        return "📚 Systematic Review"
    if is_ma:
        return "📚 Meta-Analysis"
    if is_guideline:
        return "📋 Clinical Guideline / Consensus"
    if is_animal:
        return "🔬 Preclinical / In Vivo Model"
    if is_invitro:
        return "🧪 In Vitro / In Silico Model"
    if is_rct:
        return "👥 Clinical Trial (RCT)"

    return "📑 Clinical Evidence Review"


def compute_dynamic_evidence_math(showdown_bouts, articles_by_track):
    """
    Computes dynamic evidence math for fallback Showdown bouts based on real trial data & meta-analyses
    isolated by track_id, while preserving Gemini-generated dynamic rounds when already populated.
    """
    updated_bouts = copy.deepcopy(showdown_bouts)

    for bout in updated_bouts:
        if bout.get("is_ai_generated"):
            continue
        tid = bout.get("track_id")
        articles = articles_by_track.get(tid, [])
        if not articles:
            continue

        try:
            combined_text = " ".join([
                f"{a.get('title', '')} {a.get('thai_takeaway', '')} {' '.join(a.get('key_metrics', []))} {a.get('abstract', '')}"
                for a in articles
            ])

            for rnd in bout.get("rounds", []):
                title = rnd.get("title", "").lower()
                verdict = rnd.get("verdict", "").lower()

                if "เสมอกัน" in verdict or "non-inferior" in verdict:
                    rnd["red_pct"] = 50
                    rnd["blue_pct"] = 50
                    continue

                if tid == "asthma_copd":
                    if "exacerbation" in title or "กำเริบ" in title:
                        m = re.search(r'(?:ลดลง|drop|reduction)\s*([0-9]+(?:\.[0-9]+)?)\s*%', combined_text + " " + verdict, re.I)
                        if m:
                            drop = float(m.group(1))
                            rnd["red_pct"] = min(95, max(50, round(50 + drop * 1.4)))
                            rnd["blue_pct"] = min(50, max(20, round(50 - drop * 0.4)))
                            rnd["evidence_math"] = f"Exacerbation Reduction {drop}%"
                elif tid == "schizophrenia_psych":
                    if "relapse" in title:
                        m = re.search(r'(?:ลด|reduction|reduce)[^\d%]*([0-9]+(?:\.[0-9]+)?)\s*%', combined_text, re.I)
                        if m:
                            drop = min(60.0, float(m.group(1)))
                            rnd["red_pct"] = min(95, max(55, round(55 + drop * 0.8)))
                            rnd["blue_pct"] = min(50, max(25, round(50 - drop * 0.3)))
                            rnd["evidence_math"] = f"Relapse Risk Reduction {drop}%"
                elif tid == "ams_deprescribing":
                    if "ลด" in title or "amr" in title or "หกล้ม" in title:
                        m = re.search(r'ลด[^\d%]*([0-9]+(?:\.[0-9]+)?)\s*%', combined_text)
                        if m:
                            drop = min(60.0, float(m.group(1)))
                            rnd["red_pct"] = min(95, max(55, round(50 + drop * 0.8)))
                            rnd["blue_pct"] = min(50, max(20, round(50 - drop * 0.4)))
                            rnd["evidence_math"] = f"Risk/Waste Reduction {drop}%"
        except Exception as e:
            print(f"[WARN] Math extraction fallback for {tid}: {e}")

    return updated_bouts


TIER1_JOURNAL_PATTERNS = [
    "new england journal of medicine", "n engl j med", "nejm",
    "the lancet", "lancet", "jama", "bmj", "british medical journal",
    "nature medicine", "nat med", "annals of internal medicine", "ann intern med",
    "circulation", "journal of the american college of cardiology", "j am coll cardiol",
    "american journal of respiratory and critical care medicine", "am j respir crit care med"
]

TIER2_JOURNAL_PATTERNS = [
    "chest", "thorax", "european respiratory journal", "eur respir j",
    "american journal of psychiatry", "am j psychiatry", "schizophrenia bulletin",
    "world psychiatry", "biological psychiatry", "pharmacotherapy", "drugs",
    "clinical pharmacology", "british journal of clinical pharmacology", "drug safety",
    "bmj quality", "american journal of health-system pharmacy", "ajhp",
    "annals of pharmacotherapy", "diabetes care", "kidney international",
    "journal of allergy and clinical immunology", "nicotine & tobacco research",
    "addiction", "journal of internal medicine", "age and ageing"
]


HOT_CLINICAL_BUZZ_KEYWORDS = [
    "glp-1", "semaglutide", "tirzepatide", "sglt2", "empagliflozin", "dapagliflozin",
    "dupilumab", "tezepelumab", "ensifentrine", "xanomeline", "cytisine", "cytisinicline",
    "pharmacist-led", "deprescribing", "black box", "fda", "phase 3", "double-blind", "multicenter"
]


def score_article_impact(article, matched_window_days, relevance_rank=None):
    """
    Computes a Popularity, Impact & Freshness Score (0-100) to prioritize popular,
    high-impact, fresh, and clinically actionable pharmacy papers on PubMed.
    """
    score = 0
    journal_l = (article.get("journal") or "").lower().strip()
    text_l = f"{article.get('title', '')} {article.get('abstract', '')}".lower()

    # 1. Journal Tier (up to 30 pts)
    if any(p == journal_l or p in journal_l for p in TIER1_JOURNAL_PATTERNS):
        score += 30
    elif any(p in journal_l for p in TIER2_JOURNAL_PATTERNS):
        score += 22
    elif journal_l and journal_l != "unknown journal":
        score += 12
    else:
        score += 6

    # 2. Study Design Strength (up to 22 pts)
    if "network meta-analysis" in text_l or "meta-analysis" in text_l or "meta analysis" in text_l:
        score += 22
    elif "guideline" in text_l or "systematic review" in text_l or "consensus" in text_l:
        score += 20
    elif "randomized" in text_l or "randomised" in text_l or re.search(r"\brct\b", text_l) or "phase 3" in text_l:
        score += 18
    else:
        score += 8

    # 3. Sample Size Power (up to 14 pts)
    n_val = article.get("extracted_n") or 0
    if n_val >= 5000:
        score += 14
    elif n_val >= 1000:
        score += 11
    elif n_val >= 300:
        score += 8
    elif n_val >= 100:
        score += 5
    elif n_val >= 30:
        score += 2

    # 4. Freshness Bonus (up to 12 pts)
    if matched_window_days <= 7:
        score += 12
    elif matched_window_days <= 30:
        score += 8
    else:
        score += 4

    # 5. Free PMC Full-Text Bonus (+8 pts)
    if article.get("has_free_fulltext"):
        score += 8

    # 6. PubMed Best-Match Popularity Rank (up to 9 pts)
    if isinstance(relevance_rank, int) and relevance_rank > 0:
        if relevance_rank <= 3:
            score += 9
        elif relevance_rank <= 8:
            score += 6
        elif relevance_rank <= 15:
            score += 3

    # 7. Hot Clinical Drug / Topic Buzz (up to 5 pts)
    buzz_hits = sum(1 for kw in HOT_CLINICAL_BUZZ_KEYWORDS if kw in text_l)
    if buzz_hits >= 2:
        score += 5
    elif buzz_hits == 1:
        score += 3

    score = max(0, min(100, int(score)))
    article["impact_score"] = score
    article["discovery_window_days"] = matched_window_days
    article["impact_badge"] = f"🔥 Impact {score}/100" if score >= 70 else f"📊 Score {score}/100"
    return score


# Fix #6 & #7: Rx-Sentinel HQ + The Economic BI-HQ Deterministic Enrichment
def enrich_article_metadata(article, track_id):
    title = article.get('title', '')
    abstract = article.get('abstract', '')
    text_lower = f"{title} {abstract}".lower()

    # 0. Intelligent Evidence Badge (Guarantees zero 'N=None' and rich study design badges)
    if not article.get("extracted_n"):
        article["extracted_n"] = extract_sample_size(title, abstract)
    article["evidence_badge"] = extract_evidence_badge(title, abstract, article.get("extracted_n"))

    # 1. Soeng Sang Hospital Formulary Status Badge
    in_formulary_keywords = [
        "dapagliflozin", "warfarin", "aspirin", "bupropion", "nicotine",
        "amoxicillin", "rifampicin", "isoniazid", "budesonide", "salbutamol", "ipratropium", "theophylline",
        "risperidone", "haloperidol", "chlorpromazine", "fluphenazine", "clozapine", "olanzapine",
        "lithium", "valproate", "sertraline", "fluoxetine", "amitriptyline", "lorazepam", "diazepam",
        "metformin", "amlodipine", "enalapril", "losartan", "simvastatin", "atorvastatin", "omeprazole"
    ]
    j2_restricted_keywords = [
        "rivaroxaban", "apixaban", "enoxaparin", "mepolizumab", "benralizumab", "omalizumab",
        "empagliflozin", "aripiprazole", "quetiapine", "paliperidone"
    ]
    ptc_candidate_keywords = [
        "tezepelumab", "dupilumab", "ensifentrine", "itepekimab", "finerenone",
        "semaglutide", "tirzepatide", "varenicline", "cytisine", "cytisinicline", "zonisamide",
        "edoxaban", "dabigatran", "xanomeline", "cobenfy", "cariprazine", "brexpiprazole", "lumateperone"
    ]

    if any(k in text_lower for k in ptc_candidate_keywords):
        formulary_badge = "🔴 ยานอกบัญชี รพ. / ผู้ท้าชิงเข้า PTC"
        formulary_tier = "PTC_CANDIDATE"
    elif any(k in text_lower for k in j2_restricted_keywords):
        formulary_badge = "🟡 ยาบัญชี จ(2) / เงื่อนไขเฉพาะ รพ."
        formulary_tier = "J2_RESTRICTED"
    elif any(k in text_lower for k in in_formulary_keywords):
        formulary_badge = "🟢 มีในคลังยา รพ.เสิงสาง"
        formulary_tier = "IN_FORMULARY"
    else:
        formulary_badge = "📋 แนวทางบริบาลเภสัชกรรมคลินิก"
        formulary_tier = "CLINICAL_PROTOCOL"

    # 2. Rx-Sentinel HQ Clinical & ADR/Renal/CYP450 Alert
    if track_id == "schizophrenia_psych" or any(k in text_lower for k in ["clozapine", "risperidone", "olanzapine", "antipsychotic", "schizophrenia"]):
        rx_alert = "Psych Safety Guard: ติดตาม ANC/WBC ในผู้ใช้ Clozapine (เสี่ยง Agranulocytosis) • เฝ้าระวัง QTc prolongation, EPS/TD และ Metabolic syndrome"
    elif track_id == "asthma_copd":
        rx_alert = "ทบทวนเทคนิคการพ่นยา (Inhaler Technique) ทุกครั้งก่อนปรับ Step ยา • ยากลุ่ม Biologics ต้องคัดกรอง Eosinophils/FeNO ตามเกณฑ์"
    elif track_id == "smoking_cessation":
        rx_alert = "คัดกรองประวัติโรคลมชัก (Seizure risk) ก่อนจ่าย Bupropion ในคลินิกฟ้าใส • ติดตามอาการนอนไม่หลับและน้ำหนักตัว"
    elif track_id == "drug_safety_adr" or any(k in text_lower for k in ["warfarin", "apixaban", "rivaroxaban", "bleeding"]):
        rx_alert = "ประเมินค่าไต CrCl ก่อนจ่าย DOACs • กรณีใช้ Warfarin ให้คุม Target INR 2.0–3.0 และตรวจสอบ DDI กับยาฆ่าเชื้อ/สมุนไพร/จิตเวช"
    elif track_id == "clinical_pharmacy_practice":
        rx_alert = "เชื่อมข้อมูล Medication Reconciliation ตั้งแต่แรกรับถึงจำหน่าย (Discharge Counseling) พร้อมตรวจสอบ DRPs และ Adherence ซ้ำทุกนัด"
    elif track_id == "ams_deprescribing":
        rx_alert = "ใช้ Short-Course AMS เฉพาะเคส Non-severe ที่อาการดีขึ้นครบ 48 ชม. • การหยุด BZD/PPI ในผู้สูงอายุต้องทำ Stepwise Tapering เสมอ"
    else:
        rx_alert = "ตรวจสอบเกณฑ์การปรับขนาดยาตาม eGFR/ตับ และคัดกรองอันตรกิริยาระหว่างยาก่อนประยุกต์ใช้ในผู้ป่วยนอก/ใน รพ.เสิงสาง"

    # 3. The Economic / BI-HQ Cost-Effectiveness & Budget Impact Note
    if track_id == "schizophrenia_psych":
        bi_note = "ลดต้นทุน Re-admission จิตเวช: การคุม Adherence หรือใช้ยาฉีด LAI ในกลุ่มขาดยาซ้ำ ช่วยลดค่าใช้จ่ายแอดมิดฉุกเฉินและการส่งต่อ รพ.จิตเวชชัดเจน"
    elif track_id == "asthma_copd":
        bi_note = "ยากลุ่ม Biologics มีราคาสูง ควรจำกัดเฉพาะเคส Severe Refractory ที่ลดการแอดมิดหรือลด Oral Steroid ได้ชัดเจน"
    elif track_id == "smoking_cessation":
        bi_note = "การช่วยให้ผู้ป่วยเลิกบุหรี่สำเร็จในคลินิกฟ้าใส ให้ผลตอบแทนทางเศรษฐศาสตร์สาธารณสุขสูงสุดในการลดโรคหัวใจและ COPD กำเริบ"
    elif track_id == "drug_safety_adr":
        bi_note = "การคัดกรอง ADE/Bleeding ล่วงหน้าและเลือกยาปลอดภัยในกลุ่มเสี่ยงสูง ช่วยลดค่านอน รพ. จากภาวะแทรกซ้อนรุนแรงได้มหาศาล"
    elif track_id == "clinical_pharmacy_practice":
        bi_note = "บริการ MTM และ Med Rec โดยเภสัชกรช่วยลดมูลค่าค่ายาสูญเปล่าและลด 30-day Readmission สร้าง High ROI ให้ทีมสหวิชาชีพ"
    elif track_id == "ams_deprescribing":
        bi_note = "ประหยัดงบยาปฏิชีวนะ 40–50% ต่อคอร์ส ลดเชื้อดื้อยาแพง และลด Polypharmacy Waste ในคลินิกผู้สูงอายุ"
    else:
        bi_note = "ประเมิน Cost-Effectiveness & 1-Yr Budget Impact เทียบกับยาที่มีในบัญชียาหลักแห่งชาติ รพ.เสิงสาง ก่อนเสนอเข้า PTC"

    article["formulary_badge"] = formulary_badge
    article["formulary_tier"] = formulary_tier
    article["rx_sentinel_alert"] = rx_alert
    article["bi_hq_note"] = bi_note
    return article


def search_pubmed_pmids(term, reldate=14, retmax=15, sort_mode="relevance"):
    params = {
        "db": "pubmed",
        "term": term,
        "reldate": reldate,
        "datetype": "edat",
        "retmax": retmax,
        "retmode": "json",
        "sort": sort_mode
    }
    url = f"{NCBI_ESEARCH}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data.get("esearchresult", {}).get("idlist", [])
    except Exception as e:
        print(f"[WARN] PubMed search failed for query ({sort_mode}, {reldate}d): {e}")
        return []


def collect_unseen_articles_for_track(track, seen_set, used_in_run_pmids):
    """
    Strict Zero-Repeat adaptive collector:
    Expands window (7 -> 30 -> 90 days), blends Best Match (relevance) + Latest (pub_date),
    excludes any PMID already in seen_set or used_in_run_pmids BEFORE XML fetch,
    scores by Impact & Freshness (0-100), and returns top unseen articles.
    """
    tid = track["id"]
    max_results = track["max_results"]
    ladder = track.get("window_ladder", [7, 30, 90])

    candidates_by_pmid = {}
    tried_fetch_pmids = set()

    for window_days in ladder:
        rel_pmids = search_pubmed_pmids(track["query"], reldate=window_days, retmax=18, sort_mode="relevance")
        time.sleep(0.4)
        pub_pmids = search_pubmed_pmids(track["query"], reldate=window_days, retmax=12, sort_mode="pub_date")
        time.sleep(0.4)

        rel_rank_map = {pmid: idx for idx, pmid in enumerate(rel_pmids, 1)}
        merged_pmids = list(dict.fromkeys(rel_pmids + pub_pmids))
        unseen_pmids = [
            p for p in merged_pmids
            if p not in seen_set and p not in used_in_run_pmids and p not in tried_fetch_pmids
        ]
        print(f"  [WINDOW {window_days}d] Found {len(merged_pmids)} total -> {len(unseen_pmids)} unseen candidate PMID(s)")

        if not unseen_pmids:
            continue

        batch_to_fetch = unseen_pmids[:12]
        tried_fetch_pmids.update(batch_to_fetch)
        fetched_articles = fetch_pubmed_articles(batch_to_fetch, tid)
        time.sleep(0.4)

        for fa in fetched_articles:
            if fa["pmid"] in candidates_by_pmid:
                continue
            score_article_impact(fa, window_days, relevance_rank=rel_rank_map.get(fa["pmid"]))
            candidates_by_pmid[fa["pmid"]] = fa

        if len(candidates_by_pmid) >= max(2, max_results * 2):
            break

    if not candidates_by_pmid:
        return [], ladder[-1]

    ranked = sorted(
        candidates_by_pmid.values(),
        key=lambda a: (
            -a.get("impact_score", 0),
            -int(bool(a.get("has_free_fulltext"))),
            -(a.get("extracted_n") or 0)
        )
    )
    selected = ranked[:max_results]
    for a in selected:
        used_in_run_pmids.add(a["pmid"])

    max_window_used = max((a.get("discovery_window_days", ladder[0]) for a in selected), default=ladder[-1])
    return selected, max_window_used


def fetch_pubmed_articles(pmids, track_id):
    if not pmids:
        return []
    params = {
        "db": "pubmed",
        "id": ",".join(pmids),
        "retmode": "xml"
    }
    url = f"{NCBI_EFETCH}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            xml_data = resp.read()
    except Exception as e:
        print(f"[ERROR] Failed to fetch PubMed XML: {e}")
        return []

    articles = []
    try:
        root = ET.fromstring(xml_data)
        for article_tag in root.findall(".//PubmedArticle"):
            pmid_tag = article_tag.find(".//MedlineCitation/PMID")
            pmid = pmid_tag.text if pmid_tag is not None else ""

            title_tag = article_tag.find(".//ArticleTitle")
            title = "".join(title_tag.itertext()).strip() if title_tag is not None else "No Title"

            journal_tag = article_tag.find(".//Journal/Title")
            if journal_tag is None:
                journal_tag = article_tag.find(".//Journal/ISOAbbreviation")
            journal = journal_tag.text if journal_tag is not None else "Unknown Journal"

            year = article_tag.find(".//JournalIssue/PubDate/Year")
            month = article_tag.find(".//JournalIssue/PubDate/Month")
            pub_date = f"{year.text if year is not None else ''} {month.text if month is not None else ''}".strip()

            abstract_parts = []
            for ab_text in article_tag.findall(".//Abstract/AbstractText"):
                label = ab_text.get("Label", "")
                text = "".join(ab_text.itertext()).strip()
                if label:
                    abstract_parts.append(f"{label}: {text}")
                else:
                    abstract_parts.append(text)
            abstract = "\n\n".join(abstract_parts) if abstract_parts else "Abstract not available."

            # Process Filter 1: Free PMC Full-Text detection
            pmc_id = ""
            for id_tag in article_tag.findall(".//ArticleIdList/ArticleId"):
                if id_tag.get("IdType") == "pmc":
                    raw_pmc = (id_tag.text or "").strip()
                    if raw_pmc:
                        pmc_id = raw_pmc if raw_pmc.upper().startswith("PMC") else f"PMC{raw_pmc}"
                    break
            pmc_url = f"https://www.ncbi.nlm.nih.gov/pmc/articles/{pmc_id}/" if pmc_id else ""

            # Process Filter 2: Comma-aware Sample Size Sentinel (Fix #2)
            extracted_n = extract_sample_size(title, abstract)
            is_review_or_meta = any(
                kw in f"{title} {abstract}".lower()
                for kw in ["systematic review", "meta-analysis", "network meta-analysis", "guideline"]
            )
            if extracted_n is not None and extracted_n < 30 and not is_review_or_meta:
                print(f"  [DE-NOISER] Skipping underpowered study (N={extracted_n}): {title[:50]}...")
                continue

            doi = ""
            for id_tag in article_tag.findall(".//ArticleIdList/ArticleId"):
                if id_tag.get("IdType") == "doi":
                    doi = id_tag.text or ""
                    break

            article_obj = {
                "pmid": pmid,
                "track_id": track_id,
                "title": title,
                "journal": journal,
                "pub_date": pub_date,
                "doi": doi,
                "pmc_id": pmc_id,
                "pmc_url": pmc_url,
                "has_free_fulltext": bool(pmc_id),
                "extracted_n": extracted_n,
                "abstract": abstract,
                "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
            }
            enrich_article_metadata(article_obj, track_id)
            articles.append(article_obj)
    except Exception as e:
        print(f"[ERROR] XML parsing error: {e}")

    return articles


def parse_existing_markdown_summaries(reports_dir):
    """Extracts previously generated Thai summaries per PMID from existing reports so cached articles retain their Thai clinical pearls."""
    summaries_by_pmid = {}
    if os.path.isdir(reports_dir):
        report_files = sorted(glob.glob(os.path.join(reports_dir, "*_sentinel.md")))
    elif os.path.isfile(reports_dir):
        report_files = [reports_dir]
    else:
        report_files = sorted(glob.glob(os.path.join(REPORTS_DIR, "*_sentinel.md")))

    for md_path in report_files:
        try:
            with open(md_path, "r", encoding="utf-8") as f:
                content = f.read()
            blocks = re.split(r'\n(?=####\s+\d+\.|###\s+\d+\.)', content)
            for blk in blocks:
                m_pmid = re.search(r'PMID:\s*(\d+)', blk)
                if not m_pmid:
                    continue
                pmid = m_pmid.group(1)
                m_takeaway = re.search(r'ใจความสำคัญ 1 บรรทัด:\*\*\s*(.+)', blk)
                m_action = re.search(r'สิ่งที่ต้องรู้ใน รพ\.เสิงสาง:\*\*\s*(.+)', blk)
                metrics = re.findall(r'^\s+•\s*\[?([^\]\n]+)\]?', blk, flags=re.MULTILINE)
                clean_metrics = [
                    m.strip() for m in metrics
                    if m.strip() and not m.strip().startswith("PMID:") and "อ่านฟรี PMC" not in m
                ]
                summaries_by_pmid[pmid] = {
                    "thai_takeaway": m_takeaway.group(1).strip() if m_takeaway else "",
                    "soeng_sang_action": m_action.group(1).strip() if m_action else "",
                    "key_metrics": clean_metrics[:3]
                }
        except Exception as e:
            print(f"[WARN] Could not parse existing summaries from {md_path}: {e}")
    return summaries_by_pmid


GEMINI_MODELS_PRIORITY = [
    "gemini-4-hydrogen",
    "gemini-3.8-flash",
    "gemini-3.5-flash-lite",
    "gemini-flash-latest"
]

CORE_TRACK_IDS = ["asthma_copd", "smoking_cessation", "schizophrenia_psych"]
BROAD_TRACK_IDS = [
    "trending_drug_trials",
    "clinical_pharmacy_practice",
    "drug_safety_adr",
    "ams_deprescribing"
]
MAX_WEEKLY_ARTICLES = 5
WEEKLY_TOKEN_USAGE = {"calls": 0, "in": 0, "out": 0, "think": 0}


def _parse_lenient_json(raw_text):
    """Strips markdown fences and repairs minor trailing commas before json.loads."""
    cleaned = (raw_text or "").strip()
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
        cleaned = re.sub(r"\s*```$", "", cleaned)
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        no_trailing = re.sub(r",\s*([}\]])", r"\1", cleaned)
        return json.loads(no_trailing)


def _extract_interaction_text(res_data):
    """Extracts text output from Interactions API REST steps array."""
    parts = []
    for step in res_data.get("steps", []):
        if step.get("type") == "model_output":
            for item in step.get("content", []):
                if item.get("type") == "text" and item.get("text"):
                    parts.append(item["text"])
    return "".join(parts).strip()


def _call_gemini_json(prompt, task_label="synthesis", max_output_tokens=4096):
    """Calls Gemini Interactions REST API with Hydrogen-first priority, thinking_level=low, and token logging."""
    load_dotenv_if_exists()
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        print(f"[INFO] GEMINI_API_KEY missing; using deterministic fallback for {task_label}.")
        return None

    url = "https://generativelanguage.googleapis.com/v1beta/interactions"
    for model_name in GEMINI_MODELS_PRIORITY:
        try:
            gen_cfg = {
                "temperature": 0.2,
                "max_output_tokens": max_output_tokens,
            }
            if "lite" not in model_name:
                gen_cfg["thinking_level"] = "low"
            req_body = {
                "model": model_name,
                "input": prompt,
                "generation_config": gen_cfg,
                "response_format": {
                    "type": "text",
                    "mime_type": "application/json",
                },
            }
            req = urllib.request.Request(
                url,
                data=json.dumps(req_body).encode("utf-8"),
                headers={
                    "Content-Type": "application/json",
                    "x-goog-api-key": api_key,
                },
            )
            with urllib.request.urlopen(req, timeout=90) as resp:
                res_data = json.loads(resp.read().decode("utf-8"))
                usage = res_data.get("usage", {})
                in_tok = int(usage.get("total_input_tokens", 0) or 0)
                out_tok = int(usage.get("total_output_tokens", 0) or 0)
                think_tok = int(usage.get("total_thought_tokens", 0) or 0)
                WEEKLY_TOKEN_USAGE["calls"] += 1
                WEEKLY_TOKEN_USAGE["in"] += in_tok
                WEEKLY_TOKEN_USAGE["out"] += out_tok
                WEEKLY_TOKEN_USAGE["think"] += think_tok
                print(
                    f"[INFO] Gemini [{task_label}] model={model_name} (Interactions) | "
                    f"in={in_tok} out={out_tok} think={think_tok}"
                )
                raw_text = _extract_interaction_text(res_data)
                if not raw_text:
                    raise ValueError("Empty model_output text in Interactions response")
                return _parse_lenient_json(raw_text)
        except Exception as e:
            print(f"[WARN] Gemini [{task_label}] with {model_name} failed: {e}")
    return None


def select_weekly_top_articles(raw_articles_by_track, max_total=MAX_WEEKLY_ARTICLES):
    """
    Selects up to max_total (default 5) unique winning articles from the 7 scanned tracks:
    1) Core Clinics first (up to 1 top paper per Core Clinic).
    2) Remaining slots filled by the highest-impact distinct Broad tracks.
    Returns (final_by_track, skipped_by_cap_tracks) so non-winning Broad candidates
    are NOT prematurely burned in seen_pmids.json.
    """
    final_by_track = {t["id"]: [] for t in TRACK_CONFIGS}
    chosen_pmids = set()
    skipped_by_cap = set()

    # Step 1: Core Clinics priority (max 1 per Core track)
    for tid in CORE_TRACK_IDS:
        arts = raw_articles_by_track.get(tid, [])
        for art in arts:
            if art["pmid"] not in chosen_pmids:
                final_by_track[tid] = [art]
                chosen_pmids.add(art["pmid"])
                break

    # Step 2: Broad track competition by Impact/Popularity score
    broad_candidates = []
    for tid in BROAD_TRACK_IDS:
        arts = raw_articles_by_track.get(tid, [])
        for art in arts:
            if art["pmid"] not in chosen_pmids:
                broad_candidates.append((tid, art))
                break

    broad_candidates.sort(
        key=lambda x: (
            -x[1].get("impact_score", 0),
            -int(bool(x[1].get("has_free_fulltext"))),
            -(x[1].get("extracted_n") or 0)
        )
    )

    remaining = max(0, max_total - sum(len(v) for v in final_by_track.values()))
    for tid, art in broad_candidates:
        if remaining > 0 and art["pmid"] not in chosen_pmids:
            final_by_track[tid] = [art]
            chosen_pmids.add(art["pmid"])
            remaining -= 1
        else:
            skipped_by_cap.add(tid)

    return final_by_track, skipped_by_cap


def enrich_articles_with_gemini(articles_by_track, report_date, existing_summaries):
    """Uses Gemini (if GEMINI_API_KEY is available) or deterministic clinical synthesis to populate Thai Quick-Scan fields."""
    needs_ai_pmids = []
    for tid, articles in articles_by_track.items():
        for a in articles:
            pmid = a["pmid"]
            if pmid in existing_summaries and existing_summaries[pmid].get("thai_takeaway"):
                a["thai_takeaway"] = existing_summaries[pmid]["thai_takeaway"]
                a["soeng_sang_action"] = existing_summaries[pmid]["soeng_sang_action"]
                a["key_metrics"] = existing_summaries[pmid]["key_metrics"]
            elif not a.get("thai_takeaway"):
                needs_ai_pmids.append(a)

    if needs_ai_pmids:
        payload_items = [
            {
                "pmid": a["pmid"],
                "track_id": a["track_id"],
                "title": a["title"],
                "journal": a["journal"],
                "extracted_n": a.get("extracted_n"),
                "evidence_badge": a.get("evidence_badge"),
                "abstract": smart_truncate_abstract(a["abstract"], 950)
            }
            for a in needs_ai_pmids
        ]

        prompt = f"""คุณคือเภสัชกรคลินิก รพ.เสิงสาง สรุปเปเปอร์ต่อไปนี้เป็น JSON Object (key=PMID) แบบสั้นคม อ่านจบไว จำไปใช้ได้ทันที ทับศัพท์คลินิกได้ (ห้ามใส่ " ซ้อนในข้อความ):
{json.dumps(payload_items, ensure_ascii=False, separators=(",", ":"))}
ตอบ JSON เท่านั้น:
{{"<pmid>":{{"thai_takeaway":"สรุป 1 บรรทัดกระชับอ่านจบใน 3 วิ (<=110 ตัวอักษร)","key_metrics":["ตัวเลขสำคัญข้อ 1 (N/HR/OR/RR/%/p, <=75 ตัวอักษร)","ตัวเลขความปลอดภัย/ผลรองข้อ 2 (<=75 ตัวอักษร)"],"soeng_sang_action":"คำแนะนำหน้างาน รพ.เสิงสาง 1 ประโยคคมๆ (<=110 ตัวอักษร)"}}}}"""
        parsed_ai = _call_gemini_json(prompt, task_label="article-summary", max_output_tokens=4096)
        if isinstance(parsed_ai, dict):
            for a in needs_ai_pmids:
                info = parsed_ai.get(a["pmid"])
                if isinstance(info, dict):
                    a["thai_takeaway"] = info.get("thai_takeaway", "")
                    a["key_metrics"] = info.get("key_metrics", [])
                    a["soeng_sang_action"] = info.get("soeng_sang_action", "")

    # Deterministic fallback for any article still missing Thai summary fields
    for tid, articles in articles_by_track.items():
        for a in articles:
            if not a.get("thai_takeaway"):
                ab = a.get("abstract", "")
                m_conc = re.search(r'(?:CONCLUSIONS?|INTERPRETATION|SUMMARY|FINDINGS):\s*([^\n]+)', ab, re.IGNORECASE)
                conc_text = m_conc.group(1).strip() if m_conc else ab[:220].strip()
                a["thai_takeaway"] = f"หลักฐานทางคลินิกล่าสุดจาก {a['journal']}: {conc_text}"
            if not a.get("key_metrics"):
                ev_str = a.get("evidence_badge") or (f"กลุ่มตัวอย่าง N={a['extracted_n']:,} ราย" if a.get("extracted_n") else "การศึกษาทบทวนวรรณกรรมอย่างเป็นระบบ")
                a["key_metrics"] = [
                    f"{ev_str} • ตีพิมพ์ในวารสาร {a['journal']} ({a['pub_date']})",
                    f"สกัดจากบทคัดย่อฉบับเต็ม ({len(a.get('abstract', '')):,} ตัวอักษร)"
                ]
            if not a.get("soeng_sang_action"):
                a["soeng_sang_action"] = a.get("rx_sentinel_alert", "ประยุกต์ใช้ในการติดตามความปลอดภัยและประสิทธิภาพการใช้ยาในผู้ป่วย รพ.เสิงสาง")


def select_weekly_bout_candidates(articles_by_track, fallback_bouts, max_bouts=MAX_WEEKLY_ARTICLES):
    """
    Implements User's 3-Main-Event Priority + Dynamic Shrink Rule (0 to max_bouts real bouts, default 5):
    - First up to 3 slots (Main Events): Prioritize Core Clinic tracks (asthma_copd, smoking_cessation, schizophrenia_psych)
      that have brand-new unseen articles this week. If any Core track has 0 new articles, backfill the remaining
      Main Event slot(s) from the highest-impact Broad tracks.
    - Remaining slots (up to max_bouts): Add remaining Broad tracks that actually have new unseen articles.
    - ZERO FILLER POLICY: Never pad with fake/old fallback bouts! If only 3 tracks have new papers,
      only 3 bouts run that week (5 -> 4 -> 3... dynamically).
    """
    fallback_by_track = {b["track_id"]: copy.deepcopy(b) for b in fallback_bouts}
    track_icons = {t["id"]: t["icon"] for t in TRACK_CONFIGS}
    slots = []
    used_pmids = set()

    # Track the #1 article of each broad track sorted by impact_score descending
    broad_ranked_primary = []
    for tid in BROAD_TRACK_IDS:
        arts = articles_by_track.get(tid, [])
        if arts:
            broad_ranked_primary.append((tid, arts[0]))
    broad_ranked_primary.sort(key=lambda x: -x[1].get("impact_score", 0))

    # 1) Fill up to 3 Main Event slots: Core Clinics first
    used_broad_for_main = set()
    for tid in CORE_TRACK_IDS:
        arts = articles_by_track.get(tid, [])
        if arts:
            art = arts[0]
            used_pmids.add(art["pmid"])
            slots.append({
                "slot_key": f"slot_{len(slots) + 1}_{tid}",
                "bout_id": tid,
                "track_id": tid,
                "icon": track_icons.get(tid, "🥊"),
                "is_main_event": True,
                "article": art,
                "fallback": fallback_by_track.get(tid)
            })

    for tid, art in broad_ranked_primary:
        if len(slots) >= 3:
            break
        if art["pmid"] in used_pmids:
            continue
        used_pmids.add(art["pmid"])
        used_broad_for_main.add(tid)
        slots.append({
            "slot_key": f"slot_{len(slots) + 1}_{tid}",
            "bout_id": tid,
            "track_id": tid,
            "icon": track_icons.get(tid, "🔥"),
            "is_main_event": True,
            "article": art,
            "fallback": fallback_by_track.get(tid)
        })

    # 2) Fill remaining slots strictly from Broad tracks that actually have new unseen articles (max_bouts total, zero filler)
    for tid, art in broad_ranked_primary:
        if len(slots) >= max_bouts:
            break
        if tid in used_broad_for_main or art["pmid"] in used_pmids:
            continue
        used_pmids.add(art["pmid"])
        slots.append({
            "slot_key": f"slot_{len(slots) + 1}_{tid}",
            "bout_id": tid,
            "track_id": tid,
            "icon": track_icons.get(tid, "💊"),
            "is_main_event": False,
            "article": art,
            "fallback": fallback_by_track.get(tid)
        })

    return slots[:max_bouts]


def _clamp_pct(val, default_val=50):
    try:
        return max(15, min(95, int(round(float(val)))))
    except Exception:
        return default_val


def generate_dynamic_showdown_bouts(articles_by_track, report_date, fallback_bouts):
    """
    Generates up to 5 fresh Showdown Bouts per week grounded in this week's winning articles,
    prioritizing the 3 Core Clinics for Main Events and filling remaining slots from top Broad tracks.
    """
    slots = select_weekly_bout_candidates(articles_by_track, fallback_bouts, max_bouts=MAX_WEEKLY_ARTICLES)
    ai_input = []
    for rank, s in enumerate(slots, 1):
        art = s.get("article")
        if not art:
            continue
        ai_input.append({
            "slot_key": s["slot_key"],
            "bout_rank": rank,
            "is_main_event": s["is_main_event"],
            "track_id": s["track_id"],
            "pmid": art["pmid"],
            "title": art["title"],
            "journal": art["journal"],
            "evidence_badge": art.get("evidence_badge", ""),
            "impact_score": art.get("impact_score", 0),
            "thai_takeaway": art.get("thai_takeaway", ""),
            "key_metrics": art.get("key_metrics", []),
            "soeng_sang_action": art.get("soeng_sang_action", ""),
            "abstract_excerpt": smart_truncate_abstract(art.get("abstract", ""), 400)
        })

    def _flatten_dict_bouts(obj):
        out = {}
        if isinstance(obj, dict):
            for k, v in obj.items():
                if isinstance(v, dict) and ("rounds" in v or "headline" in v):
                    out[k] = v
                elif isinstance(v, dict):
                    out.update(_flatten_dict_bouts(v))
        return out

    def _find_cand_for_slot(parsed_map, slot_obj, rank_num):
        sk = slot_obj["slot_key"]
        tid = slot_obj["track_id"]
        if sk in parsed_map:
            return parsed_map[sk]
        for k, v in parsed_map.items():
            if tid in str(k) or str(k).endswith(f"_{rank_num}") or str(k) == str(rank_num):
                return v
        return None

    def _validate_bout_cand(cand):
        if not isinstance(cand, dict):
            return None
        rounds_raw = cand.get("rounds")
        valid_rounds = []
        if isinstance(rounds_raw, list) and len(rounds_raw) >= 3:
            for r in rounds_raw[:3]:
                if isinstance(r, dict) and r.get("title") and r.get("verdict"):
                    valid_rounds.append({
                        "title": str(r["title"]).strip(),
                        "verdict": str(r["verdict"]).strip(),
                        "evidence_math": str(r.get("evidence_math", "")).strip(),
                        "red_pct": _clamp_pct(r.get("red_pct"), 60),
                        "blue_pct": _clamp_pct(r.get("blue_pct"), 45)
                    })
        if len(valid_rounds) != 3:
            return None
        if not all(str(cand.get(k, "")).strip() for k in ["tab_label", "headline", "red_name", "blue_name", "verdict_text", "punchline"]):
            return None
        return valid_rounds

    def _build_prompt(batch_items):
        compact_items = [
            {
                "slot_key": item["slot_key"],
                "title": item["title"],
                "journal": item["journal"],
                "evidence_badge": item["evidence_badge"],
                "thai_takeaway": item["thai_takeaway"],
                "key_metrics": item["key_metrics"],
                "soeng_sang_action": item["soeng_sang_action"],
                "abstract_excerpt": smart_truncate_abstract(item["abstract_excerpt"], 400)
            }
            for item in batch_items
        ]
        return f"""โปรโมเตอร์เวทีมวยคลินิก รพ.เสิงสาง ({report_date}): แปลงงานวิจัยนี้เป็น JSON ศึกดวล 3 ยก (key=slot_key เดิมตรงตัว) อ้างอิงข้อเท็จจริงและตัวเลขจริงเท่านั้น สนุกกระชับ ทับศัพท์แพทย์ได้ ห้ามใส่ " ซ้อนใน String (ใช้ '...' แทน) และ red_pct/blue_pct เป็นจำนวนเต็ม 15-95:
{json.dumps(compact_items, ensure_ascii=False, separators=(",", ":"))}
ตอบ JSON เท่านั้น:
{{"<slot_key>":{{"tab_label":"ไอคอน+ชื่อคู่ (<=24 ตัวอักษร)","headline":"พาดหัว 1 บรรทัด (<=72 ตัวอักษร)","red_name":"มุมแดง (<=28 ตัวอักษร)","red_sub":"ขยายสั้น (<=34 ตัวอักษร)","blue_name":"มุมน้ำเงิน (<=28 ตัวอักษร)","blue_sub":"ขยายสั้น (<=34 ตัวอักษร)","rounds":[{{"title":"🥊 ยก 1: ... (<=34 ตัวอักษร)","verdict":"ผลตัดสิน (<=52 ตัวอักษร)","evidence_math":"สถิติสั้น (<=36 ตัวอักษร)","red_pct":85,"blue_pct":45}},{{"title":"🥊 ยก 2: ... (<=34 ตัวอักษร)","verdict":"ผลตัดสิน (<=52 ตัวอักษร)","evidence_math":"สถิติสั้น (<=36 ตัวอักษร)","red_pct":80,"blue_pct":50}},{{"title":"🥊 ยก 3: ... (<=34 ตัวอักษร)","verdict":"ผลตัดสิน (<=52 ตัวอักษร)","evidence_math":"คุ้มค่า/ปลอดภัย (<=36 ตัวอักษร)","red_pct":75,"blue_pct":55}}],"verdict_text":"ฟันธงหน้างาน รพ.เสิงสาง 1 ประโยค (<=115 ตัวอักษร)","punchline":"หมัดเด็ดสั้นสำหรับ Telegram (<=72 ตัวอักษร)"}}}}"""

    parsed_bouts = {}
    if ai_input:
        batches = [("main-events", ai_input[:3]), ("broad-highlights", ai_input[3:])]
        for batch_name, batch_items in batches:
            if not batch_items:
                continue
            res = _call_gemini_json(_build_prompt(batch_items), task_label=f"dynamic-showdown-{batch_name}", max_output_tokens=4096)
            parsed_bouts.update(_flatten_dict_bouts(res))

        # Per-slot recovery retry for any slot still missing or malformed after batch generation
        ai_item_by_sk = {it["slot_key"]: it for it in ai_input}
        for rank_num, s in enumerate(slots, 1):
            sk = s["slot_key"]
            if sk not in ai_item_by_sk:
                continue
            cand = _find_cand_for_slot(parsed_bouts, s, rank_num)
            if _validate_bout_cand(cand) is None:
                print(f"[INFO] Retrying single slot dynamic showdown generation for {sk}...")
                res_retry = _call_gemini_json(_build_prompt([ai_item_by_sk[sk]]), task_label=f"retry-{sk}", max_output_tokens=4096)
                flat_retry = _flatten_dict_bouts(res_retry)
                if flat_retry:
                    if sk in flat_retry:
                        parsed_bouts[sk] = flat_retry[sk]
                    else:
                        first_val = next(iter(flat_retry.values()))
                        parsed_bouts[sk] = first_val

    final_bouts = []
    for rank, s in enumerate(slots, 1):
        sk = s["slot_key"]
        tid = s["track_id"]
        art = s.get("article")
        fb = copy.deepcopy(s.get("fallback") or fallback_bouts[0])
        is_main = bool(s["is_main_event"] and rank <= 3)
        main_badge = f"⭐ คู่เอก #{rank}" if is_main else f"🥊 ไฮไลต์ #{rank}"

        cand = _find_cand_for_slot(parsed_bouts, s, rank)
        valid_rounds = _validate_bout_cand(cand)

        if valid_rounds is not None:
            bout_obj = {
                "bout_id": s["bout_id"],
                "track_id": tid,
                "bout_rank": rank,
                "is_main_event": is_main,
                "main_event_badge": main_badge,
                "is_ai_generated": True,
                "source_pmid": art["pmid"] if art else "",
                "source_url": art["url"] if art else "",
                "tab_label": str(cand["tab_label"]).strip(),
                "headline": str(cand["headline"]).strip(),
                "red_name": str(cand["red_name"]).strip(),
                "red_sub": str(cand.get("red_sub", "")).strip(),
                "blue_name": str(cand["blue_name"]).strip(),
                "blue_sub": str(cand.get("blue_sub", "")).strip(),
                "rounds": valid_rounds,
                "verdict_text": str(cand["verdict_text"]).strip(),
                "punchline": str(cand["punchline"]).strip()
            }
        else:
            # Paper-grounded fail-safe fallback (NEVER mixes old template fighters onto a different new paper)
            if art:
                short_title = art["title"][:68].rstrip(" .") + ("..." if len(art["title"]) > 68 else "")
                metrics_list = art.get("key_metrics") or []
                m1 = metrics_list[0][:70] if len(metrics_list) > 0 else art.get("evidence_badge", "")
                m2 = metrics_list[1][:70] if len(metrics_list) > 1 else art.get("rx_sentinel_alert", "")[:70]
                takeaway = art.get("thai_takeaway") or short_title
                bout_obj = {
                    "bout_id": s["bout_id"],
                    "track_id": tid,
                    "bout_rank": rank,
                    "is_main_event": is_main,
                    "main_event_badge": main_badge,
                    "is_ai_generated": False,
                    "source_pmid": art["pmid"],
                    "source_url": art["url"],
                    "tab_label": f"{s['icon']} {short_title[:20].strip()}",
                    "headline": f"{s['icon']} วิเคราะห์ล่าสุด ({art['journal']}): {short_title}",
                    "red_name": "Intervention / Drug Studied",
                    "red_sub": art.get("evidence_badge", ""),
                    "blue_name": "Comparator / Standard Care",
                    "blue_sub": f"Benchmark ({art['journal']})",
                    "rounds": [
                        {"title": "🥊 ยก 1: ประสิทธิผลหลักจากงานวิจัย", "verdict": m1 or "อ้างอิงผลหลักฐานใหม่", "evidence_math": art.get("impact_badge", ""), "red_pct": 80, "blue_pct": 50},
                        {"title": "🥊 ยก 2: ความปลอดภัย & เฝ้าระวัง", "verdict": m2 or "ติดตาม ADR ตามมาตรฐาน", "evidence_math": "Safety Profile", "red_pct": 75, "blue_pct": 55},
                        {"title": "🥊 ยก 3: ความคุ้มค่า & หน้างาน รพ.เสิงสาง", "verdict": art.get("bi_hq_note", "")[:65], "evidence_math": art.get("formulary_badge", ""), "red_pct": 82, "blue_pct": 48}
                    ],
                    "verdict_text": art.get("soeng_sang_action") or takeaway,
                    "punchline": takeaway[:80] + ("..." if len(takeaway) > 80 else "")
                }
            else:
                bout_obj = fb
                bout_obj["bout_id"] = s["bout_id"]
                bout_obj["track_id"] = tid
                bout_obj["bout_rank"] = rank
                bout_obj["is_main_event"] = is_main
                bout_obj["main_event_badge"] = main_badge
                bout_obj["is_ai_generated"] = False
                bout_obj["source_pmid"] = ""
                bout_obj["source_url"] = ""

        final_bouts.append(bout_obj)

    return final_bouts


def build_markdown_report(articles_by_track, report_date, skipped_by_cap_tracks=None):
    skipped_set = set(skipped_by_cap_tracks or [])
    total_selected = sum(len(v) for v in articles_by_track.values())
    lines = [
        f"# 🩺 สรุปรายงานวิจัยทางคลินิก Top {total_selected} ประจำสัปดาห์ (สแกน 7 หมวดสำคัญ)",
        f"**ประจำวันที่:** {report_date} | **เวอร์ชันเครื่องยนต์:** `v3.1.0-HQ (Lean Top-5 PubMed & Dynamic Arena)`  ",
        f"*กลุ่มงานเภสัชกรรมและทีมสารสนเทศทางการแพทย์ (IM Team) โรงพยาบาลเสิงสาง*\n",
        "---\n"
    ]

    for idx, track in enumerate(TRACK_CONFIGS, 1):
        tid = track["id"]
        tname = track["name_th"]
        icon = track["icon"]
        articles = articles_by_track.get(tid, [])

        lines.append(f"### {idx}. {icon} {tname}\n")
        if not articles:
            if tid in skipped_set:
                lines.append(f"- 🏆 **สถานะประจำสัปดาห์:** คัดเฉพาะ Top 5 ฮอตสุดประจำสัปดาห์ — หมวดนี้มีเปเปอร์ใหม่แต่ไม่ติด Top 2 หมวดเปิดกว้างรอบนี้ (เก็บเปเปอร์ไว้พิจารณาสัปดาห์ถัดไปโดยไม่เผาสิทธิ์ Zero-Repeat)\n")
            else:
                lines.append(f"- 🎯 **สถานะประจำสัปดาห์:** สัปดาห์นี้ไม่พบเปเปอร์ใหม่ที่ยังไม่เคยอ่าน (Strict Zero-Repeat) ในรอบ {track['days']} วันที่ผ่านมา\n")
            lines.append("---\n")
            continue

        for i, a in enumerate(articles, 1):
            free_badge = f" • 📖 [อ่านฟรี PMC Full-Text]({a['pmc_url']})" if a.get("has_free_fulltext") else ""
            badge_str = a.get("evidence_badge") or (f"👥 N={a['extracted_n']:,}" if a.get("extracted_n") else "📚 Systematic Review")
            impact_str = f" • `{a['impact_badge']}`" if a.get("impact_badge") else ""
            n_badge = f" • `{badge_str}`"
            form_badge = a.get("formulary_badge", "")

            lines.append(f"#### {i}. {a['title']}")
            lines.append(f"- **วารสาร & PMID:** {a['journal']} • [PMID: {a['pmid']}]({a['url']}){n_badge}{impact_str}{free_badge}")
            lines.append(f"- **สถานะบัญชียา รพ.เสิงสาง:** `{form_badge}`")
            lines.append(f"- 🎯 **ใจความสำคัญ 1 บรรทัด:** {a.get('thai_takeaway', '')}")
            lines.append(f"- 📊 **ตัวเลขผลลัพธ์สำคัญ:**")
            for m in a.get("key_metrics", []):
                lines.append(f"  • [{m}]")
            lines.append(f"- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** {a.get('soeng_sang_action', '')}")
            lines.append(f"- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** {a.get('rx_sentinel_alert', '')}")
            lines.append(f"- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** {a.get('bi_hq_note', '')}")
            lines.append(f"- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →]({a['url']})\n")

        lines.append("---\n")

    lines.append("**จัดทำโดย:** ภก.รัฐนนท์ แสงไทยทวีพร, เภสัชกรชำนาญการ  ")
    lines.append("*ประธานทีม Information Management (IM) โรงพยาบาลเสิงสาง*")
    return "\n".join(lines)


def update_readme_non_destructive(markdown_report):
    """Fix #5: Injects the latest clinical report into README.md between markers without wiping project documentation."""
    readme_path = os.path.join(BASE_DIR, "README.md")
    report_section = f"{REPORT_START_MARKER}\n\n{markdown_report}\n\n{REPORT_END_MARKER}"

    if os.path.exists(readme_path):
        with open(readme_path, "r", encoding="utf-8") as f:
            content = f.read()
        if REPORT_START_MARKER in content and REPORT_END_MARKER in content:
            pattern = re.compile(
                re.escape(REPORT_START_MARKER) + r".*?" + re.escape(REPORT_END_MARKER),
                re.DOTALL
            )
            updated = pattern.sub(lambda _: report_section, content)
        else:
            updated = content.rstrip() + "\n\n---\n\n## 📋 รายงานสรุปงานวิจัยทางคลินิกล่าสุด (Latest Weekly Digest)\n\n" + report_section + "\n"
        with open(readme_path, "w", encoding="utf-8") as f:
            f.write(updated)
    else:
        with open(readme_path, "w", encoding="utf-8") as f:
            f.write(report_section)


def generate_html_dashboard(markdown_content, report_date, articles_by_track, showdown_bouts, skipped_by_cap_tracks=None):
    """Fixes #3, #4, #6, #7 + v3.1-HQ Lean Top-5 Impact Badges & Dynamic Weekly Showdown preserving v2.3 3-Mode UI."""
    skipped_set = set(skipped_by_cap_tracks or [])
    total_articles = sum(len(v) for v in articles_by_track.values())
    free_pmc_count = sum(1 for arts in articles_by_track.values() for a in arts if a.get("has_free_fulltext"))

    # Build filter pills HTML
    pills_html = [f'<button class="pill-btn active" onclick="filterTrack(\'all\', this)">🌟 ทั้งหมด (Top {total_articles} / 7 หมวด)</button>']
    for track in TRACK_CONFIGS:
        tid = track["id"]
        cnt = len(articles_by_track.get(tid, []))
        pills_html.append(
            f'<button class="pill-btn" data-pill-track="{tid}" onclick="filterTrack(\'{tid}\', this)">'
            f'{track["pill_label"]} <span class="pill-count">{cnt}</span></button>'
        )
    pills_joined = "\n      ".join(pills_html)

    # Build Quick-Scan Cards per track (wrapped in <section class="track-section" data-track-id="...">)
    track_sections_html = []
    for idx, track in enumerate(TRACK_CONFIGS, 1):
        tid = track["id"]
        icon = track["icon"]
        tname = html_lib.escape(track["name_th"])
        articles = articles_by_track.get(tid, [])

        cards_html = []
        if not articles:
            if tid in skipped_set:
                empty_msg = "🏆 <strong>สถานะประจำสัปดาห์:</strong> คัดเฉพาะ Top 5 ฮอตสุดประจำสัปดาห์ — หมวดนี้มีเปเปอร์ใหม่แต่ไม่ติด Top 2 หมวดเปิดกว้างรอบนี้ (เก็บเปเปอร์ไว้พิจารณาสัปดาห์ถัดไปโดยไม่เผาสิทธิ์ Zero-Repeat)"
            else:
                empty_msg = f"🎯 <strong>สถานะประจำสัปดาห์:</strong> สัปดาห์นี้ไม่พบเปเปอร์ใหม่ที่ยังไม่เคยอ่าน (Strict Zero-Repeat) ในรอบ {track['days']} วันที่ผ่านมา"
            cards_html.append(f"""
            <div class="paper-card empty-card">
              <div class="paper-takeaway">{empty_msg}</div>
            </div>""")
        else:
            for i, a in enumerate(articles, 1):
                title_esc = html_lib.escape(a.get("title", ""))
                journal_esc = html_lib.escape(a.get("journal", ""))
                pmid_esc = html_lib.escape(a.get("pmid", ""))
                url_esc = html_lib.escape(a.get("url", ""))
                takeaway_esc = html_lib.escape(a.get("thai_takeaway", ""))
                action_esc = html_lib.escape(a.get("soeng_sang_action", ""))
                rx_esc = html_lib.escape(a.get("rx_sentinel_alert", ""))
                bi_esc = html_lib.escape(a.get("bi_hq_note", ""))
                form_badge = html_lib.escape(a.get("formulary_badge", ""))
                tier = a.get("formulary_tier", "CLINICAL_PROTOCOL")

                badge_text = html_lib.escape(a.get("evidence_badge") or (f"👥 N={a['extracted_n']:,}" if a.get("extracted_n") else "📚 Systematic Review"))
                n_badge_html = f'<span class="meta-badge n-badge">{badge_text}</span>'
                impact_badge_text = html_lib.escape(a.get("impact_badge", ""))
                impact_badge_html = f'<span class="meta-badge impact-badge">{impact_badge_text}</span>' if impact_badge_text else ""
                pmc_badge_html = (
                    f'<a href="{html_lib.escape(a["pmc_url"])}" target="_blank" class="meta-badge pmc-badge">📖 อ่านฟรี PMC Full-Text</a>'
                    if a.get("has_free_fulltext") else ""
                )
                metrics_li = "".join(
                    f"<li>{html_lib.escape(m)}</li>" for m in a.get("key_metrics", [])
                )

                cards_html.append(f"""
            <article class="paper-card">
              <div class="paper-top-bar">
                <span class="formulary-tag tier-{tier}">{form_badge}</span>
                <div class="badge-group">
                  {impact_badge_html}
                  {n_badge_html}
                  {pmc_badge_html}
                </div>
              </div>
              <h3 class="paper-title">{i}. {title_esc}</h3>
              <div class="paper-meta">
                📰 <strong>{journal_esc}</strong> ({html_lib.escape(a.get("pub_date", ""))}) •
                <a href="{url_esc}" target="_blank">PMID: {pmid_esc}</a>
              </div>
              <div class="paper-takeaway">
                🎯 <strong>ใจความสำคัญ 1 บรรทัด:</strong> {takeaway_esc}
              </div>
              <div class="paper-metrics">
                <div class="metrics-header">📊 ตัวเลขผลลัพธ์สำคัญ:</div>
                <ul>{metrics_li}</ul>
              </div>
              <div class="hq-grid">
                <div class="hq-box action-box">
                  💡 <strong>สิ่งที่ต้องรู้ใน รพ.เสิงสาง:</strong> {action_esc}
                </div>
                <div class="hq-box rx-box">
                  🏥 <strong>Rx-Sentinel Safety Alert:</strong> {rx_esc}
                </div>
                <div class="hq-box bi-box">
                  💰 <strong>มุมมองความคุ้มค่า (BI-HQ):</strong> {bi_esc}
                </div>
              </div>
              <div class="paper-footer">
                <a href="{url_esc}" target="_blank" class="read-btn">🔗 เปิดอ่านบทคัดย่อตัวเต็มบน PubMed →</a>
              </div>
            </article>""")

        track_sections_html.append(f"""
        <section class="track-section" data-track-id="{tid}">
          <div class="track-header">
            <span class="track-icon">{icon}</span>
            <h2 class="track-title">{idx}. {tname}</h2>
            <span class="track-window">สแกน {track['days']} วัน (Zero-Repeat)</span>
          </div>
          {"".join(cards_html)}
        </section>""")

    all_sections_joined = "\n".join(track_sections_html)

    # Build Championship Fight Cards for Battle Mode (Clean, Punchy, No Heavy Clutter)
    champ_cards_html = []
    for b in showdown_bouts:
        btid = b.get("track_id", "")
        bbout_id = b.get("bout_id", btid)
        punch = b.get("punchline") or b.get("verdict_text", "")
        status_lbl = html_lib.escape(b.get("main_event_badge", "🥊 KO VERDICT"))
        champ_cards_html.append(f"""
        <div class="champ-card" data-track-id="{btid}" data-bout-id="{html_lib.escape(bbout_id)}" onclick="handleChampCardClick('{html_lib.escape(bbout_id)}', event)">
          <div class="champ-header">
            <span class="champ-tag">{html_lib.escape(b.get('tab_label', ''))}</span>
            <span class="champ-status">{status_lbl}</span>
          </div>
          <div class="champ-matchup">
            <div class="champ-fighter red">🔴 {html_lib.escape(b.get('red_name', ''))}</div>
            <div class="champ-vs">VS</div>
            <div class="champ-fighter blue">🔵 {html_lib.escape(b.get('blue_name', ''))}</div>
          </div>
          <div class="champ-verdict">
            🎯 <strong>หมัดเด็ดฟันธง:</strong> {html_lib.escape(punch)}
          </div>
          <div class="champ-footer">
            <button type="button" class="champ-read-btn" onclick="goToFormalTrack('{btid}')">📄 อ่านวิเคราะห์ฉบับเต็มในโหมดทางการ →</button>
          </div>
        </div>""")
    champ_deck_joined = "\n".join(champ_cards_html)

    md_escaped = json.dumps(markdown_content, ensure_ascii=False).replace("</", r"<\/")
    bouts_escaped = json.dumps(showdown_bouts, ensure_ascii=False).replace("</", r"<\/")

    html = f"""<!DOCTYPE html>
<html lang="th">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="color-scheme" content="light dark">
  <script>
    try {{
      var t = localStorage.getItem('hq_theme');
      var m = document.querySelector('meta[name="color-scheme"]');
      if (t === 'light' || t === 'sepia' || t === 'dark') {{
        document.documentElement.setAttribute('data-theme', t);
        if (m) m.content = (t === 'dark' ? 'dark' : 'light');
      }} else if (m) {{
        m.content = 'light dark';
      }}
    }} catch (e) {{}}
  </script>
  <title>⚔️ Clinical Battle Arena (v3.1.0-HQ) | ภก.รัฐนนท์ แสงไทยทวีพร</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Prompt:wght@400;500;600;700;800;900&family=Sarabun:wght@400;500;600;700&family=Bungee&display=swap" rel="stylesheet">
  <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
  <style>
    /* Modern Web 2026 Color Scheme Root + 3 Tailored Themes (Apple Light / Claude Sepia / Linear Dark) */
    :root {{
      color-scheme: light dark;
      --bg: #f5f5f7;
      --card-bg: #ffffff;
      --surface-elevated: #fafafc;
      --surface-inset: #efeff4;
      --border: #e0e0e0;
      --text: #1d1d1f;
      --text-secondary: #333333;
      --text-muted: #6e6e73;
      --accent: #0066cc;
      --neon-cyan: #0066cc;
      --gold: #b45309;
      --emerald: #047857;
      --red-fighter: #dc2626;
      --blue-fighter: #0066cc;
      --purple: #6d28d9;
      --glass-bg: rgba(255, 255, 255, 0.86);
      --hero-glow: radial-gradient(circle at 50% 0%, rgba(0, 102, 204, 0.08) 0%, transparent 60%);
      --card-shadow: 0 4px 16px rgba(15, 23, 42, 0.06);
      --card-hover-shadow: 0 10px 24px rgba(15, 23, 42, 0.1);
      --header-title-grad: linear-gradient(135deg, #0066cc 0%, #1d1d1f 55%, #b45309 100%);
      --scrollbar-thumb: #b4b4bb;
      --scrollbar-track: #efeff4;
      --tone-emerald-bg: #ecfdf5;
      --tone-emerald-border: #a7f3d0;
      --tone-emerald-ink: #065f46;
      --tone-amber-bg: #fffbeb;
      --tone-amber-border: #fde68a;
      --tone-amber-ink: #92400e;
      --tone-rose-bg: #fef2f2;
      --tone-rose-border: #fecaca;
      --tone-rose-ink: #991b1b;
      --tone-violet-bg: #f5f3ff;
      --tone-violet-border: #ddd6fe;
      --tone-violet-ink: #5b21b6;
      --tone-cyan-bg: #eff6ff;
      --tone-cyan-border: #bfdbfe;
      --tone-cyan-ink: #1e40af;
    }}
    :root:has(> head > meta[name="color-scheme"][content="dark"]) {{ color-scheme: dark; }}
    :root:has(> head > meta[name="color-scheme"][content="light"]) {{ color-scheme: light; }}

    @media (prefers-color-scheme: dark) {{
      html:not([data-theme]) {{
        --bg: #010102;
        --card-bg: #0f1011;
        --surface-elevated: #141516;
        --surface-inset: #18191a;
        --border: #23252a;
        --text: #f7f8f8;
        --text-secondary: #d0d6e0;
        --text-muted: #8a8f98;
        --accent: #5e6ad2;
        --neon-cyan: #38bdf8;
        --gold: #fbbf24;
        --emerald: #34d399;
        --red-fighter: #f87171;
        --blue-fighter: #60a5fa;
        --purple: #a78bfa;
        --glass-bg: rgba(15, 16, 17, 0.86);
        --hero-glow: radial-gradient(circle at 50% 0%, rgba(94, 106, 210, 0.16) 0%, transparent 60%);
        --card-shadow: 0 8px 24px rgba(0, 0, 0, 0.45);
        --card-hover-shadow: 0 10px 28px rgba(0, 0, 0, 0.65);
        --header-title-grad: linear-gradient(135deg, #38bdf8 0%, #c084fc 50%, #fbbf24 100%);
        --scrollbar-thumb: #3e3e44;
        --scrollbar-track: #0f1011;
        --tone-emerald-bg: rgba(16, 185, 129, 0.14);
        --tone-emerald-border: rgba(16, 185, 129, 0.4);
        --tone-emerald-ink: #a7f3d0;
        --tone-amber-bg: rgba(245, 158, 11, 0.14);
        --tone-amber-border: rgba(245, 158, 11, 0.4);
        --tone-amber-ink: #fde68a;
        --tone-rose-bg: rgba(239, 68, 68, 0.14);
        --tone-rose-border: rgba(239, 68, 68, 0.4);
        --tone-rose-ink: #fca5a5;
        --tone-violet-bg: rgba(139, 92, 246, 0.15);
        --tone-violet-border: rgba(139, 92, 246, 0.4);
        --tone-violet-ink: #ddd6fe;
        --tone-cyan-bg: rgba(56, 189, 248, 0.13);
        --tone-cyan-border: rgba(56, 189, 248, 0.35);
        --tone-cyan-ink: #bae6fd;
      }}
    }}

    html[data-theme="sepia"] {{
      --bg: #f5f0e8;
      --card-bg: #faf9f5;
      --surface-elevated: #efe9de;
      --surface-inset: #e8e0d2;
      --border: #dfd6c7;
      --text: #141413;
      --text-secondary: #3d3d3a;
      --text-muted: #6c6a64;
      --accent: #a9583e;
      --neon-cyan: #a9583e;
      --gold: #9a5b13;
      --emerald: #2f6f4f;
      --red-fighter: #b83b3b;
      --blue-fighter: #2c628c;
      --purple: #6f4e8c;
      --glass-bg: rgba(250, 249, 245, 0.9);
      --hero-glow: radial-gradient(circle at 50% 0%, rgba(204, 120, 92, 0.12) 0%, transparent 60%);
      --card-shadow: 0 4px 16px rgba(61, 45, 25, 0.07);
      --card-hover-shadow: 0 8px 24px rgba(61, 45, 25, 0.12);
      --header-title-grad: linear-gradient(135deg, #a9583e 0%, #141413 55%, #9a5b13 100%);
      --scrollbar-thumb: #b5aa97;
      --scrollbar-track: #efe9de;
      --tone-emerald-bg: #e7f0ea;
      --tone-emerald-border: #a7cab5;
      --tone-emerald-ink: #1e4b34;
      --tone-amber-bg: #f7eedc;
      --tone-amber-border: #dfc28e;
      --tone-amber-ink: #70410b;
      --tone-rose-bg: #f9e6e4;
      --tone-rose-border: #e3b2ad;
      --tone-rose-ink: #7f2323;
      --tone-violet-bg: #efeaf6;
      --tone-violet-border: #cbbce0;
      --tone-violet-ink: #4b3163;
      --tone-cyan-bg: #f6ebe5;
      --tone-cyan-border: #dfb7a6;
      --tone-cyan-ink: #7c3822;
    }}

    html[data-theme="dark"] {{
      --bg: #010102;
      --card-bg: #0f1011;
      --surface-elevated: #141516;
      --surface-inset: #18191a;
      --border: #23252a;
      --text: #f7f8f8;
      --text-secondary: #d0d6e0;
      --text-muted: #8a8f98;
      --accent: #5e6ad2;
      --neon-cyan: #38bdf8;
      --gold: #fbbf24;
      --emerald: #34d399;
      --red-fighter: #f87171;
      --blue-fighter: #60a5fa;
      --purple: #a78bfa;
      --glass-bg: rgba(15, 16, 17, 0.86);
      --hero-glow: radial-gradient(circle at 50% 0%, rgba(94, 106, 210, 0.16) 0%, transparent 60%);
      --card-shadow: 0 8px 24px rgba(0, 0, 0, 0.45);
      --card-hover-shadow: 0 10px 28px rgba(0, 0, 0, 0.65);
      --header-title-grad: linear-gradient(135deg, #38bdf8 0%, #c084fc 50%, #fbbf24 100%);
      --scrollbar-thumb: #3e3e44;
      --scrollbar-track: #0f1011;
      --tone-emerald-bg: rgba(16, 185, 129, 0.14);
      --tone-emerald-border: rgba(16, 185, 129, 0.4);
      --tone-emerald-ink: #a7f3d0;
      --tone-amber-bg: rgba(245, 158, 11, 0.14);
      --tone-amber-border: rgba(245, 158, 11, 0.4);
      --tone-amber-ink: #fde68a;
      --tone-rose-bg: rgba(239, 68, 68, 0.14);
      --tone-rose-border: rgba(239, 68, 68, 0.4);
      --tone-rose-ink: #fca5a5;
      --tone-violet-bg: rgba(139, 92, 246, 0.15);
      --tone-violet-border: rgba(139, 92, 246, 0.4);
      --tone-violet-ink: #ddd6fe;
      --tone-cyan-bg: rgba(56, 189, 248, 0.13);
      --tone-cyan-border: rgba(56, 189, 248, 0.35);
      --tone-cyan-ink: #bae6fd;
    }}

    :root {{
      accent-color: var(--accent);
      scrollbar-color: var(--scrollbar-thumb) var(--scrollbar-track);
    }}
    ::selection {{
      background: var(--accent);
      color: #ffffff;
    }}

    * {{ box-sizing: border-box; margin: 0; padding: 0; -webkit-tap-highlight-color: transparent; }}
    html {{ overflow-y: auto; scroll-behavior: smooth; }}
    body {{
      font-family: 'Prompt', 'Sarabun', sans-serif;
      background-color: var(--bg);
      background-image: var(--hero-glow);
      color: var(--text);
      line-height: 1.58;
      padding-bottom: 4rem;
      overflow-x: hidden;
    }}
    .tabular-nums {{ font-variant-numeric: tabular-nums; }}

    :where(a:any-link, button, input, select):focus-visible {{
      outline: 3px solid var(--accent);
      outline-offset: 2px;
    }}

    @media (prefers-reduced-motion: reduce) {{
      ::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) {{
        animation: none !important;
      }}
      html {{ scroll-behavior: auto; }}
    }}

    /* Sticky Top Glass Bar + Scroll-Driven Reading Progress */
    .top-utility-bar {{
      position: sticky;
      top: 0;
      z-index: 800;
      background: var(--glass-bg);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--border);
    }}
    .top-utility-inner {{
      max-width: 900px;
      margin: 0 auto;
      padding: 6px 10px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
    }}
    .util-brand {{
      font-size: 0.8rem;
      font-weight: 800;
      color: var(--text);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      min-width: 0;
    }}
    .util-actions {{
      display: flex;
      align-items: center;
      gap: 6px;
      flex-shrink: 0;
    }}
    .theme-seg-wrap {{
      display: inline-flex;
      align-items: center;
      gap: 2px;
      background: var(--surface-inset);
      border: 1px solid var(--border);
      padding: 2px;
      border-radius: 10px;
    }}
    .theme-seg-btn {{
      appearance: none;
      border: none;
      background: transparent;
      color: var(--text-muted);
      font-family: inherit;
      font-size: 0.74rem;
      font-weight: 700;
      padding: 4px 8px;
      border-radius: 8px;
      cursor: pointer;
      white-space: nowrap;
      display: inline-flex;
      align-items: center;
      gap: 4px;
    }}
    .theme-seg-btn.is-active {{
      background: var(--card-bg);
      color: var(--accent);
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.14);
    }}
    .util-search-btn {{
      appearance: none;
      background: var(--surface-elevated);
      border: 1px solid var(--border);
      color: var(--text);
      font-family: inherit;
      font-size: 0.76rem;
      font-weight: 700;
      padding: 5px 9px;
      border-radius: 10px;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 4px;
      white-space: nowrap;
    }}
    .util-search-btn:hover {{ border-color: var(--accent); }}
    .kbd-hint {{
      font-size: 0.68rem;
      padding: 1px 4px;
      border-radius: 4px;
      background: var(--surface-inset);
      border: 1px solid var(--border);
      color: var(--text-muted);
      font-family: monospace;
    }}
    .lbl-compact {{ display: none; }}
    @media (max-width: 540px) {{
      .lbl-full-sepia {{ display: none; }}
      .lbl-compact {{ display: inline; }}
      .kbd-hint {{ display: none; }}
      .util-brand-text {{ display: none; }}
      .theme-seg-btn {{ padding: 4px 7px; font-size: 0.72rem; }}
    }}
    @media (pointer: coarse) {{
      .theme-seg-btn, .util-search-btn {{ min-height: 40px; }}
    }}

    .reading-progress {{
      height: 3px;
      width: 100%;
      background: linear-gradient(90deg, var(--accent), var(--emerald));
      transform-origin: 0 50%;
      transform: scaleX(0);
    }}
    @keyframes grow-progress {{
      from {{ transform: scaleX(0); }}
      to {{ transform: scaleX(1); }}
    }}
    @media (prefers-reduced-motion: no-preference) {{
      @supports (animation-timeline: scroll()) {{
        .reading-progress {{
          animation: grow-progress auto linear;
          animation-timeline: scroll(root);
        }}
      }}
    }}

    /* Native Quick Jump Modal Dialog */
    dialog#quick-jump-dialog {{
      margin: auto;
      width: min(560px, 92vw);
      max-height: 82dvh;
      border: 1px solid var(--border);
      border-radius: 16px;
      background: var(--card-bg);
      color: var(--text);
      padding: 0;
      box-shadow: 0 24px 60px rgba(0, 0, 0, 0.35);
      overflow: hidden;
    }}
    dialog#quick-jump-dialog:modal {{
      overscroll-behavior: contain;
    }}
    dialog#quick-jump-dialog::backdrop {{
      background: rgba(15, 23, 42, 0.56);
      backdrop-filter: blur(4px);
    }}
    .qj-head {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 12px 16px;
      border-bottom: 1px solid var(--border);
      background: var(--surface-elevated);
    }}
    .qj-title {{ font-size: 0.92rem; font-weight: 800; color: var(--text); }}
    .qj-close {{
      appearance: none;
      background: var(--surface-inset);
      border: 1px solid var(--border);
      color: var(--text);
      width: 32px;
      height: 32px;
      border-radius: 8px;
      cursor: pointer;
      font-weight: 800;
    }}
    .qj-search-wrap {{ padding: 12px 16px 8px; }}
    .qj-input {{
      width: 100%;
      padding: 10px 12px;
      border-radius: 10px;
      border: 1px solid var(--border);
      background: var(--surface-elevated);
      color: var(--text);
      font-family: inherit;
      font-size: 0.9rem;
    }}
    .qj-list {{
      max-height: 55dvh;
      overflow-y: auto;
      padding: 4px 12px 14px;
      display: grid;
      gap: 6px;
    }}
    .qj-item {{
      appearance: none;
      width: 100%;
      text-align: left;
      background: var(--surface-elevated);
      border: 1px solid var(--border);
      color: var(--text);
      padding: 9px 12px;
      border-radius: 10px;
      cursor: pointer;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      font-family: inherit;
      font-size: 0.83rem;
    }}
    .qj-item:hover, .qj-item:focus-visible {{ border-color: var(--accent); }}
    .qj-item-tag {{
      font-size: 0.7rem;
      font-weight: 700;
      color: var(--accent);
      background: var(--tone-cyan-bg);
      padding: 2px 7px;
      border-radius: 999px;
      flex-shrink: 0;
    }}

    .arena-header {{
      text-align: center;
      padding: 1.5rem 1rem 1.15rem 1rem;
      border-bottom: 1px solid var(--border);
    }}
    .live-tag {{
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      background: var(--tone-emerald-bg);
      border: 1px solid var(--tone-emerald-border);
      color: var(--tone-emerald-ink);
      padding: 0.25rem 0.85rem;
      border-radius: 9999px;
      font-size: 0.74rem;
      font-weight: 700;
      margin-bottom: 0.5rem;
    }}
    .arena-title {{
      font-size: clamp(1.35rem, 4vw, 1.85rem);
      font-weight: 900;
      background: var(--header-title-grad);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }}
    .arena-subtitle {{
      font-size: 0.82rem;
      color: var(--text-muted);
      margin-top: 0.25rem;
    }}
    .kpi-strip {{
      display: flex;
      justify-content: center;
      gap: 0.55rem;
      flex-wrap: wrap;
      margin-top: 0.75rem;
    }}
    .kpi-chip {{
      background: var(--surface-elevated);
      border: 1px solid var(--border);
      border-radius: 0.65rem;
      padding: 0.28rem 0.7rem;
      font-size: 0.74rem;
      color: var(--text-secondary);
      font-variant-numeric: tabular-nums;
    }}
    .kpi-chip strong {{ color: var(--accent); }}
    .sound-btn {{
      background: var(--tone-amber-bg);
      border: 1px solid var(--tone-amber-border);
      color: var(--tone-amber-ink);
      padding: 0.38rem 0.95rem;
      border-radius: 9999px;
      font-size: 0.76rem;
      font-weight: 700;
      cursor: pointer;
      margin-top: 0.65rem;
      transition: transform 0.15s;
    }}
    .sound-btn:active {{ transform: scale(0.95); }}

    .container {{
      max-width: 820px;
      margin: 0 auto;
      padding: 1rem;
    }}
    .mode-switch-bar {{
      display: flex;
      background: var(--surface-inset);
      border-radius: 9999px;
      padding: 0.28rem;
      margin-bottom: 0.9rem;
      border: 1px solid var(--border);
    }}
    .mode-btn {{
      flex: 1;
      text-align: center;
      padding: 0.52rem;
      font-size: 0.83rem;
      font-weight: 700;
      border-radius: 9999px;
      color: var(--text-muted);
      cursor: pointer;
      border: none;
      background: transparent;
      transition: all 0.2s ease;
    }}
    .mode-btn.active {{
      background: var(--accent);
      color: #ffffff;
      box-shadow: 0 2px 10px rgba(0, 0, 0, 0.18);
    }}
    .filter-scroll {{
      display: flex;
      gap: 0.45rem;
      overflow-x: auto;
      margin-bottom: 1.1rem;
      padding-bottom: 0.35rem;
      scrollbar-width: none;
    }}
    .filter-scroll::-webkit-scrollbar {{ display: none; }}
    .pill-btn {{
      white-space: nowrap;
      padding: 0.4rem 0.85rem;
      border-radius: 9999px;
      font-size: 0.77rem;
      font-weight: 600;
      border: 1px solid var(--border);
      background: var(--surface-elevated);
      color: var(--text-secondary);
      cursor: pointer;
      transition: all 0.2s;
      display: inline-flex;
      align-items: center;
      gap: 0.35rem;
    }}
    .pill-count {{
      background: var(--surface-inset);
      color: var(--text-muted);
      padding: 0.05rem 0.42rem;
      border-radius: 9999px;
      font-size: 0.68rem;
      font-variant-numeric: tabular-nums;
    }}
    .pill-btn.active {{
      background: var(--accent);
      color: #ffffff;
      border-color: var(--accent);
    }}
    .pill-btn.active .pill-count {{
      background: rgba(255, 255, 255, 0.22);
      color: #ffffff;
    }}

    /* Dynamic Multi-Bout Battle Card */
    .battle-card {{
      position: relative;
      background: var(--card-bg);
      border: 1.5px solid var(--tone-amber-border);
      border-radius: 1.25rem;
      padding: 1.2rem;
      margin-bottom: 1.2rem;
      box-shadow: var(--card-shadow);
    }}
    .bout-tabs {{
      display: flex;
      gap: 0.35rem;
      overflow-x: auto;
      margin-bottom: 0.85rem;
      padding-bottom: 0.25rem;
      scrollbar-width: none;
    }}
    .bout-tabs::-webkit-scrollbar {{ display: none; }}
    .bout-tab {{
      white-space: nowrap;
      padding: 0.3rem 0.7rem;
      border-radius: 0.6rem;
      font-size: 0.72rem;
      font-weight: 700;
      border: 1px solid var(--tone-amber-border);
      background: var(--tone-amber-bg);
      color: var(--tone-amber-ink);
      cursor: pointer;
    }}
    .bout-tab.active {{
      background: linear-gradient(135deg, var(--gold), var(--red-fighter));
      color: #ffffff;
      border-color: transparent;
    }}
    .fighters-arena {{
      display: grid;
      grid-template-columns: 1fr auto 1fr;
      align-items: center;
      gap: 0.5rem;
      margin: 0.9rem 0;
      text-align: center;
    }}
    .fighter-box {{
      padding: 0.7rem 0.5rem;
      border-radius: 0.75rem;
    }}
    .fighter-box.red {{
      background: var(--tone-rose-bg);
      border: 1px solid var(--tone-rose-border);
    }}
    .fighter-box.blue {{
      background: var(--tone-cyan-bg);
      border: 1px solid var(--tone-cyan-border);
    }}
    .fighter-name {{ font-size: 0.86rem; font-weight: 800; }}
    .fighter-tag {{ font-size: 0.71rem; color: var(--text-muted); margin-top: 0.15rem; }}
    .fighter-box.red .fighter-name {{ color: var(--red-fighter); }}
    .fighter-box.blue .fighter-name {{ color: var(--blue-fighter); }}
    .vs-circle {{
      font-family: 'Bungee', cursive;
      font-size: 1.15rem;
      color: var(--gold);
    }}
    .round-row {{
      background: var(--surface-elevated);
      border-radius: 0.65rem;
      padding: 0.55rem 0.75rem;
      border: 1px solid var(--border);
      margin-bottom: 0.42rem;
    }}
    .round-lbl {{
      display: flex;
      justify-content: space-between;
      font-size: 0.75rem;
      font-weight: 600;
      color: var(--text);
      margin-bottom: 0.32rem;
      gap: 0.5rem;
      font-variant-numeric: tabular-nums;
    }}
    .round-bars {{
      display: flex;
      height: 8px;
      gap: 4px;
      border-radius: 4px;
      overflow: hidden;
      background: var(--surface-inset);
    }}
    .bar-fill.red {{ background: var(--red-fighter); transition: width 0.35s ease; }}
    .bar-fill.blue {{ background: var(--blue-fighter); transition: width 0.35s ease; }}
    .winner-banner {{
      background: var(--tone-emerald-bg);
      border: 1px solid var(--tone-emerald-border);
      color: var(--tone-emerald-ink);
      border-radius: 0.75rem;
      padding: 0.7rem 0.85rem;
      margin-top: 0.85rem;
      display: flex;
      align-items: center;
      gap: 0.6rem;
    }}
    .winner-banner-text {{
      font-size: 0.82rem;
      color: var(--tone-emerald-ink);
    }}

    /* Chibi Callout */
    .chibi-callout {{
      display: flex;
      gap: 0.75rem;
      align-items: flex-start;
      margin: 1rem 0 1.25rem 0;
    }}
    .chibi-avatar {{
      width: 44px;
      height: 44px;
      border-radius: 50%;
      background: linear-gradient(135deg, var(--accent), var(--purple));
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.45rem;
      flex-shrink: 0;
    }}
    .speech-bubble {{
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-left: 3px solid var(--accent);
      border-radius: 0.95rem;
      border-top-left-radius: 0.2rem;
      padding: 0.75rem 0.95rem;
      font-size: 0.82rem;
      color: var(--text-secondary);
      box-shadow: var(--card-shadow);
    }}

    /* Track Sections & Quick-Scan Paper Cards */
    .track-section {{
      margin-bottom: 1.5rem;
    }}
    .track-header {{
      display: flex;
      align-items: center;
      gap: 0.5rem;
      margin-bottom: 0.75rem;
      padding-bottom: 0.45rem;
      border-bottom: 1px solid var(--border);
    }}
    .track-icon {{ font-size: 1.3rem; }}
    .track-title {{
      font-size: 1.05rem;
      font-weight: 800;
      color: var(--accent);
      flex: 1;
    }}
    .track-window {{
      font-size: 0.7rem;
      color: var(--text-muted);
      background: var(--surface-elevated);
      border: 1px solid var(--border);
      padding: 0.15rem 0.55rem;
      border-radius: 9999px;
      font-variant-numeric: tabular-nums;
    }}
    .paper-card {{
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 1rem;
      padding: 1.05rem;
      margin-bottom: 0.9rem;
      box-shadow: var(--card-shadow);
    }}
    .paper-top-bar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 0.4rem;
      margin-bottom: 0.55rem;
    }}
    .formulary-tag {{
      font-size: 0.7rem;
      font-weight: 700;
      padding: 0.18rem 0.6rem;
      border-radius: 9999px;
    }}
    .tier-IN_FORMULARY {{
      background: var(--tone-emerald-bg);
      border: 1px solid var(--tone-emerald-border);
      color: var(--tone-emerald-ink);
    }}
    .tier-J2_RESTRICTED {{
      background: var(--tone-amber-bg);
      border: 1px solid var(--tone-amber-border);
      color: var(--tone-amber-ink);
    }}
    .tier-PTC_CANDIDATE {{
      background: var(--tone-rose-bg);
      border: 1px solid var(--tone-rose-border);
      color: var(--tone-rose-ink);
    }}
    .tier-CLINICAL_PROTOCOL {{
      background: var(--tone-violet-bg);
      border: 1px solid var(--tone-violet-border);
      color: var(--tone-violet-ink);
    }}
    .badge-group {{
      display: flex;
      gap: 0.35rem;
      flex-wrap: wrap;
    }}
    .meta-badge {{
      font-size: 0.69rem;
      font-weight: 700;
      padding: 0.15rem 0.55rem;
      border-radius: 9999px;
      text-decoration: none;
      font-variant-numeric: tabular-nums;
    }}
    .n-badge {{
      background: var(--tone-cyan-bg);
      border: 1px solid var(--tone-cyan-border);
      color: var(--tone-cyan-ink);
    }}
    .pmc-badge {{
      background: var(--tone-emerald-bg);
      border: 1px solid var(--tone-emerald-border);
      color: var(--tone-emerald-ink);
    }}
    .impact-badge {{
      background: var(--tone-amber-bg);
      border: 1px solid var(--tone-amber-border);
      color: var(--tone-amber-ink);
    }}
    .paper-title {{
      font-size: 0.96rem;
      font-weight: 700;
      color: var(--text);
      margin-bottom: 0.3rem;
    }}
    .paper-meta {{
      font-size: 0.76rem;
      color: var(--text-muted);
      margin-bottom: 0.65rem;
    }}
    .paper-meta a {{ color: var(--accent); text-decoration: none; font-weight: 600; }}
    .paper-takeaway {{
      background: var(--tone-cyan-bg);
      border-left: 3px solid var(--accent);
      padding: 0.55rem 0.75rem;
      border-radius: 0.45rem;
      font-size: 0.84rem;
      color: var(--text);
      margin-bottom: 0.65rem;
    }}
    .paper-metrics {{
      font-size: 0.8rem;
      color: var(--text-secondary);
      margin-bottom: 0.7rem;
      padding-left: 0.2rem;
      font-variant-numeric: tabular-nums;
    }}
    .metrics-header {{ font-weight: 700; color: var(--accent); margin-bottom: 0.25rem; }}
    .paper-metrics ul {{ padding-left: 1.2rem; }}
    .paper-metrics li {{ margin-bottom: 0.2rem; }}
    .hq-grid {{
      display: grid;
      gap: 0.45rem;
      margin-bottom: 0.7rem;
    }}
    .hq-box {{
      font-size: 0.78rem;
      padding: 0.5rem 0.7rem;
      border-radius: 0.5rem;
    }}
    .action-box {{
      background: var(--tone-emerald-bg);
      border: 1px solid var(--tone-emerald-border);
      color: var(--tone-emerald-ink);
    }}
    .rx-box {{
      background: var(--tone-amber-bg);
      border: 1px solid var(--tone-amber-border);
      color: var(--tone-amber-ink);
    }}
    .bi-box {{
      background: var(--tone-violet-bg);
      border: 1px solid var(--tone-violet-border);
      color: var(--tone-violet-ink);
    }}
    .paper-footer {{ text-align: right; }}
    .read-btn {{
      display: inline-block;
      font-size: 0.76rem;
      font-weight: 700;
      color: var(--accent);
      text-decoration: none;
      padding: 0.32rem 0.75rem;
      border-radius: 0.5rem;
      background: var(--tone-cyan-bg);
      border: 1px solid var(--tone-cyan-border);
    }}

    /* Formal Mode Container */
    .formal-box {{
      display: none;
      background: var(--card-bg);
      border-radius: 1.25rem;
      padding: 1.25rem;
      border: 1px solid var(--border);
      box-shadow: var(--card-shadow);
    }}
    .formal-box h1, .formal-box h2, .formal-box h3, .formal-box h4 {{
      color: var(--accent);
      margin: 1rem 0 0.4rem 0;
    }}
    .formal-box p, .formal-box li {{
      color: var(--text-secondary);
      font-size: 0.86rem;
      margin-bottom: 0.35rem;
    }}
    .formal-box a {{ color: var(--accent); }}
    .formal-box hr {{ border: none; border-top: 1px solid var(--border); margin: 1rem 0; }}

    /* Championship Deck Grid */
    .deck-header {{
      margin: 1.1rem 0 0.8rem 0;
      padding: 0.65rem 0.9rem;
      background: var(--surface-elevated);
      border: 1px solid var(--border);
      border-radius: 0.8rem;
      border-left: 3px solid var(--gold);
    }}
    .deck-title {{
      font-size: 0.95rem;
      font-weight: 800;
      color: var(--gold);
      display: flex;
      align-items: center;
      gap: 0.4rem;
    }}
    .deck-subtitle {{
      font-size: 0.74rem;
      color: var(--text-muted);
      margin-top: 0.2rem;
    }}
    .champ-deck-grid {{
      display: grid;
      grid-template-columns: 1fr;
      gap: 0.75rem;
      margin-bottom: 1.5rem;
    }}
    @media (min-width: 640px) {{
      .champ-deck-grid {{
        grid-template-columns: repeat(2, 1fr);
      }}
    }}
    .champ-card {{
      background: var(--card-bg);
      border: 1px solid var(--border);
      border-radius: 1rem;
      padding: 0.95rem;
      box-shadow: var(--card-shadow);
      transition: all 0.2s ease;
      cursor: pointer;
    }}
    .champ-card:hover {{
      border-color: var(--accent);
      transform: translateY(-2px);
      box-shadow: var(--card-hover-shadow);
    }}
    .champ-header {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 0.55rem;
    }}
    .champ-tag {{
      font-size: 0.72rem;
      font-weight: 700;
      color: var(--tone-cyan-ink);
      background: var(--tone-cyan-bg);
      padding: 0.18rem 0.55rem;
      border-radius: 9999px;
      border: 1px solid var(--tone-cyan-border);
    }}
    .champ-status {{
      font-size: 0.68rem;
      font-weight: 700;
      color: var(--tone-amber-ink);
      background: var(--tone-amber-bg);
      padding: 0.15rem 0.5rem;
      border-radius: 9999px;
      border: 1px solid var(--tone-amber-border);
    }}
    .champ-matchup {{
      display: grid;
      grid-template-columns: 1fr auto 1fr;
      align-items: center;
      gap: 0.4rem;
      text-align: center;
      background: var(--surface-elevated);
      border-radius: 0.65rem;
      padding: 0.55rem 0.4rem;
      margin-bottom: 0.55rem;
      border: 1px solid var(--border);
    }}
    .champ-fighter {{
      font-size: 0.76rem;
      font-weight: 700;
      line-height: 1.25;
    }}
    .champ-fighter.red {{ color: var(--red-fighter); }}
    .champ-fighter.blue {{ color: var(--blue-fighter); }}
    .champ-vs {{
      font-family: 'Bungee', cursive;
      font-size: 0.8rem;
      color: var(--gold);
    }}
    .champ-verdict {{
      font-size: 0.79rem;
      color: var(--text);
      line-height: 1.42;
      background: var(--tone-cyan-bg);
      border-left: 3px solid var(--accent);
      padding: 0.48rem 0.65rem;
      border-radius: 0.4rem;
      margin-bottom: 0.65rem;
    }}
    .champ-footer {{
      text-align: right;
    }}
    .champ-read-btn {{
      background: var(--surface-elevated);
      border: 1px solid var(--border);
      color: var(--text-secondary);
      font-size: 0.72rem;
      font-weight: 600;
      padding: 0.34rem 0.7rem;
      border-radius: 0.5rem;
      cursor: pointer;
      transition: all 0.2s;
    }}
    .champ-read-btn:hover {{
      background: var(--tone-cyan-bg);
      border-color: var(--accent);
      color: var(--accent);
    }}

    /* Formal Box Styles */
    .formal-header-card {{
      background: var(--surface-elevated);
      border: 1px solid var(--border);
      border-radius: 1rem;
      padding: 1.1rem;
      margin-bottom: 1.2rem;
    }}
    .formal-title-row {{
      display: flex;
      align-items: center;
      gap: 0.75rem;
      margin-bottom: 0.85rem;
    }}
    .formal-crest {{ font-size: 2rem; }}
    .formal-heading {{
      font-size: 1.05rem;
      font-weight: 800;
      color: var(--text);
      margin: 0 !important;
    }}
    .formal-subheading {{
      font-size: 0.74rem;
      color: var(--accent);
      margin: 0.15rem 0 0 0 !important;
    }}
    .formal-meta-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
      gap: 0.5rem;
      font-size: 0.75rem;
      color: var(--text-secondary);
      background: var(--surface-inset);
      padding: 0.6rem 0.8rem;
      border-radius: 0.6rem;
      font-variant-numeric: tabular-nums;
    }}
    .formal-divider {{
      border: none;
      border-top: 1px solid var(--border);
      margin: 1.5rem 0;
    }}
    .formal-section-header {{ margin-bottom: 1rem; }}
    .formal-section-title {{
      font-size: 1.05rem;
      font-weight: 800;
      color: var(--gold);
      margin-bottom: 0.25rem;
    }}
    .formal-section-sub {{
      font-size: 0.75rem;
      color: var(--text-muted);
    }}
    .highlight-flash {{ animation: flash-highlight 1.8s ease; }}
    @keyframes flash-highlight {{
      0% {{ box-shadow: 0 0 0 4px var(--accent); }}
      100% {{ box-shadow: none; }}
    }}
    .footer-link-canva {{ color: var(--purple); text-decoration: none; font-weight: 600; }}
    .footer-link-repo {{ color: var(--accent); text-decoration: none; font-weight: 600; }}

    /* White-Paper Clean Print Normalization (GW-K02) */
    @media print {{
      html, body {{
        color-scheme: light !important;
        background: #ffffff !important;
        color: #0f172a !important;
        -webkit-print-color-adjust: exact !important;
        print-color-adjust: exact !important;
      }}
      .no-print, dialog, .sound-btn, .mode-switch-bar, .filter-scroll, .bout-tabs {{ display: none !important; }}
      .battle-card, .paper-card, .champ-card, .formal-box {{
        background: #ffffff !important;
        color: #0f172a !important;
        border-color: #cbd5e1 !important;
        box-shadow: none !important;
        break-inside: avoid;
      }}
      #formal-content {{ display: block !important; }}
    }}
  </style>
</head>
<body>
  <nav class="top-utility-bar no-print" aria-label="แถบเครื่องมือและสลับธีมสี">
    <div class="top-utility-inner">
      <div class="util-brand">⚔️ <span class="util-brand-text">Clinical Sentinel • รพ.เสิงสาง</span></div>
      <div class="util-actions">
        <div class="theme-seg-wrap" role="group" aria-label="เลือกโหมดสีหน้าจอ">
          <button type="button" class="theme-seg-btn" data-theme-btn="light" aria-pressed="false" onclick="setTheme('light')">☀️ สว่าง</button>
          <button type="button" class="theme-seg-btn" data-theme-btn="sepia" aria-pressed="false" onclick="setTheme('sepia')">📖 <span class="lbl-full-sepia">ถนอมสายตา</span><span class="lbl-compact">ถนอม</span></button>
          <button type="button" class="theme-seg-btn" data-theme-btn="dark" aria-pressed="false" onclick="setTheme('dark')">🌙 มืด</button>
        </div>
        <button type="button" id="quick-jump-btn" class="util-search-btn" aria-label="ค้นหาและกระโดดหมวด">🔍 <kbd class="kbd-hint">⌘K</kbd></button>
      </div>
    </div>
    <div id="reading-progress" class="reading-progress" aria-hidden="true"></div>
  </nav>

  <header class="arena-header">
    <div class="live-tag">🟢 PUBMED SENTINEL v3.1.0-HQ • LEAN TOP-5 &amp; DYNAMIC ARENA</div>
    <h1 class="arena-title">⚔️ CLINICAL BATTLE ARENA</h1>
    <div class="arena-subtitle">ระบบเฝ้าระวังงานวิจัยยา PubMed รายสัปดาห์ (3 คลินิกหลัก + 4 หมวดเปิดกว้างเภสัชกรรมคลินิก &amp; ความปลอดภัย) • รพ.เสิงสาง</div>
    <div class="kpi-strip">
      <div class="kpi-chip">📅 อัปเดตล่าสุด: <strong>{report_date}</strong></div>
      <div class="kpi-chip">📚 เปเปอร์ผ่านเกณฑ์: <strong>{total_articles} เรื่อง</strong></div>
      <div class="kpi-chip">📖 PMC Full-Text: <strong>อ่านฟรี {free_pmc_count} เรื่อง</strong></div>
    </div>
    <button type="button" class="sound-btn no-print" onclick="playGong()">🔔 เคาะระฆังเปิดศึก (Fight Bell)</button>
  </header>

  <div class="container">
    <div class="mode-switch-bar no-print">
      <button type="button" class="mode-btn active" id="btn-fun" onclick="switchMode('fun')">🥊 โหมดศึกดวล Quick-Scan ({len(showdown_bouts)} คู่)</button>
      <button type="button" class="mode-btn" id="btn-formal" onclick="switchMode('formal')">📑 โหมดเอกสารทางการ (Formal Dossier)</button>
    </div>

    <div class="filter-scroll no-print" id="trackPills">
      {pills_joined}
    </div>

    <!-- DYNAMIC MULTI-BOUT MAIN EVENT ARENA (0 to 7 Bouts, Zero Filler) -->
    <div class="battle-card" id="main-showdown">
      <div class="bout-tabs no-print" id="boutTabs"></div>
      <div id="boutHeadline" style="font-size: 0.83rem; color: var(--gold); font-weight: 700;"></div>
      <div class="fighters-arena" id="fightersArena">
        <div class="fighter-box red">
          <div class="fighter-name" id="redName"></div>
          <div class="fighter-tag" id="redSub"></div>
        </div>
        <div class="vs-circle">VS</div>
        <div class="fighter-box blue">
          <div class="fighter-name" id="blueName"></div>
          <div class="fighter-tag" id="blueSub"></div>
        </div>
      </div>
      <div class="battle-rounds" id="battleRounds"></div>
      <div class="winner-banner" id="winnerBanner">
        <div style="font-size: 1.45rem;">🏆</div>
        <div class="winner-banner-text" id="boutVerdict"></div>
      </div>
    </div>

    <!-- CHIBI PHARMACIST CALLOUT -->
    <div class="chibi-callout">
      <div class="chibi-avatar">👨‍⚕️</div>
      <div class="speech-bubble">
        <strong>โน้ตจาก ภก.รัฐนนท์ (ประธานทีม IM รพ.เสิงสาง):</strong>
        "โหมดศึกดวลคัดเฉพาะงานวิจัยฮอตประจำสัปดาห์ (สูงสุด 5 คู่จากเรดาร์ 7 หมวด • ไม่ยัดไส้คู่เก่า) ให้อ่านสนุก กระชับ สแกนผลตัดสินได้ใน 1 นาที! ถอดศัพท์แพทย์เป็นภาษาคลินิกทับศัพท์มาตรฐานตามหน้างานจริง หากต้องการอ่านบทคัดย่อฉบับเต็ม สถิติ N, PMC Full-Text และบทวิเคราะห์ 3 มิติ รพ.เสิงสาง (Action, Rx-Sentinel, BI-HQ) คลิกปุ่ม <strong>'อ่านวิเคราะห์ฉบับเต็ม'</strong> หรือสลับไป <strong>'โหมดเอกสารทางการ'</strong> ด้านบนได้ทันทีครับ!"
      </div>
    </div>

    <!-- BATTLE MODE: CHAMPIONSHIP DECK (Sleek, Fast, Fun, Zero-Clutter) -->
    <div id="battle-cards-container">
      <div class="deck-header">
        <div class="deck-title">🥊 ไฮไลต์ศึกดวล {len(showdown_bouts)} คู่ประจำสัปดาห์ (Championship Deck)</div>
        <div class="deck-subtitle">คลิกการ์ดเพื่อสลับคู่มวยด้านบน หรือกดปุ่มอ่านวิเคราะห์เพื่อดูเอกสารและหลักฐานทางการแพทย์ฉบับเต็ม</div>
      </div>
      <div id="battle-filter-empty" class="paper-card empty-card" style="display:none;">
        <div class="paper-takeaway">🎯 <strong>หมวดนี้ไม่มีคู่มวยในรอบ Top 5 สัปดาห์นี้:</strong> อาจไม่พบเปเปอร์ใหม่ (Strict Zero-Repeat) หรือไม่ติด Top 2 หมวดเปิดกว้างที่คัดเข้าศึก — ระบบงดแสดงคู่เก่าซ้ำเพื่อคงความสดใหม่และกระชับ 100% ครับ</div>
      </div>
      <div class="champ-deck-grid">
        {champ_deck_joined}
      </div>
    </div>

    <!-- FORMAL MODE: COMPLETE CLINICAL DOSSIER & EVIDENCE CARDS -->
    <main class="formal-box" id="formal-content">
      <div class="formal-header-card">
        <div class="formal-title-row">
          <div class="formal-crest">🏛️</div>
          <div>
            <h2 class="formal-heading">เอกสารรายงานทางการ: การเฝ้าระวังหลักฐานเชิงประจักษ์ 7 สายงานคลินิก (Evidence Surveillance Dossier)</h2>
            <p class="formal-subheading">กลุ่มงานเภสัชกรรมและคุ้มครองผู้บริโภค • คณะกรรมการเภสัชกรรมและการบำบัด (PTC) &amp; ทีม IM โรงพยาบาลเสิงสาง</p>
          </div>
        </div>
        <div class="formal-meta-grid">
          <div class="formal-meta-item">📅 <strong>วันที่จัดทำ:</strong> {report_date}</div>
          <div class="formal-meta-item">📚 <strong>งานวิจัยผ่านเกณฑ์คัดกรอง N ≥ 30:</strong> {total_articles} เรื่อง</div>
          <div class="formal-meta-item">📖 <strong>วารสารเปิดอ่านฟรี PMC Full-Text:</strong> {free_pmc_count} เรื่อง</div>
          <div class="formal-meta-item">👨‍⚕️ <strong>ผู้รับผิดชอบระบบ:</strong> ภก.รัฐนนท์ แสงไทยทวีพร (ภก.ชพ.)</div>
        </div>
      </div>

      <!-- Formal Markdown Dossier Body -->
      <div id="formal-markdown-body" class="formal-markdown-body"></div>

      <hr class="formal-divider">

      <!-- Full Track Sections with Paper Cards -->
      <div class="formal-evidence-section">
        <div class="formal-section-header">
          <h3 class="formal-section-title">📑 รายการบทคัดย่อและบทวิเคราะห์เชิงลึกประจำสายงาน (Clinical Evidence Cards)</h3>
          <p class="formal-section-sub">บทวิเคราะห์เฉพาะทาง รพ.เสิงสาง (Action) • การเฝ้าระวังความปลอดภัย (Rx-Sentinel) • ความคุ้มค่าทางเศรษฐศาสตร์ (BI-HQ)</p>
        </div>
        <div id="formal-track-cards">
          {all_sections_joined}
        </div>
      </div>
    </main>

    <footer style="text-align: center; margin-top: 2rem; font-size: 0.76rem; color: var(--text-muted);">
      <p><strong>ผู้รับผิดชอบระบบ:</strong> ภก.รัฐนนท์ แสงไทยทวีพร, เภสัชกรชำนาญการ</p>
      <p>ประธานทีม Information Management (IM) โรงพยาบาลเสิงสาง</p>
      <p style="margin-top: 0.35rem;">
        <a href="https://canva.link/v9g5tfxdg349vbg" target="_blank" class="footer-link-canva">🎨 เปิดสไลด์ใน Canva Pro →</a>
        &nbsp;|&nbsp;
        <a href="https://github.com/NutCodeLaw/pubmed-clinical-sentinel" target="_blank" class="footer-link-repo">📦 GitHub Repository →</a>
      </p>
    </footer>
  </div>

  <dialog id="quick-jump-dialog" closedby="any" aria-labelledby="qj-dialog-title">
    <div class="qj-head">
      <div id="qj-dialog-title" class="qj-title">🔍 ค้นหาและกระโดดหมวด (Clinical Sentinel)</div>
      <button type="button" id="qj-close-btn" class="qj-close" aria-label="ปิดหน้าต่างค้นหา">✕</button>
    </div>
    <div class="qj-search-wrap">
      <input type="search" id="qj-search-input" class="qj-input" placeholder="พิมพ์ชื่อยา, โรค, คู่ดวล, หรือเลือกธีมสี..." autocomplete="off">
    </div>
    <div id="qj-results-list" class="qj-list"></div>
  </dialog>

  <script>
    const mdContent = {md_escaped};
    const boutsData = {bouts_escaped};
    let currentBoutIndex = 0;
    let currentMode = 'fun';
    let currentTrackFilter = 'all';
    let gongCtx = null;

    function getEffectiveTheme() {{
      try {{
        const saved = localStorage.getItem('hq_theme');
        if (saved === 'light' || saved === 'sepia' || saved === 'dark') return saved;
      }} catch (e) {{}}
      return (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) ? 'dark' : 'light';
    }}

    function syncThemeUI() {{
      const active = getEffectiveTheme();
      document.querySelectorAll('[data-theme-btn]').forEach((btn) => {{
        const isMatch = btn.getAttribute('data-theme-btn') === active;
        btn.classList.toggle('is-active', isMatch);
        btn.setAttribute('aria-pressed', String(isMatch));
      }});
    }}

    function setTheme(theme) {{
      if (!['light', 'sepia', 'dark'].includes(theme)) theme = 'light';
      const apply = () => {{
        document.documentElement.setAttribute('data-theme', theme);
        const metaCS = document.querySelector('meta[name="color-scheme"]');
        if (metaCS) metaCS.content = (theme === 'dark' ? 'dark' : 'light');
        try {{ localStorage.setItem('hq_theme', theme); }} catch (e) {{}}
        syncThemeUI();
      }};
      if (typeof document.startViewTransition === 'function') {{
        try {{
          const vt = document.startViewTransition(apply);
          if (vt && vt.ready) vt.ready.catch(() => {{}});
          if (vt && vt.finished) vt.finished.catch(() => {{}});
        }} catch (e) {{
          apply();
        }}
      }} else {{
        apply();
      }}
    }}

    window.addEventListener('storage', (e) => {{
      if (e.key === 'hq_theme') {{
        const v = e.newValue;
        const metaCS = document.querySelector('meta[name="color-scheme"]');
        if (v === 'light' || v === 'sepia' || v === 'dark') {{
          document.documentElement.setAttribute('data-theme', v);
          if (metaCS) metaCS.content = (v === 'dark' ? 'dark' : 'light');
        }} else {{
          document.documentElement.removeAttribute('data-theme');
          if (metaCS) metaCS.content = 'light dark';
        }}
        syncThemeUI();
      }}
    }});

    if (window.matchMedia) {{
      window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', () => {{
        let saved = null;
        try {{ saved = localStorage.getItem('hq_theme'); }} catch (e) {{}}
        if (!saved) syncThemeUI();
      }});
    }}
    syncThemeUI();

    if (!CSS.supports('animation-timeline', 'scroll()')) {{
      const progEl = document.getElementById('reading-progress');
      const onScroll = () => {{
        if (!progEl) return;
        const max = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
        const pct = Math.max(0, Math.min(1, window.scrollY / max));
        progEl.style.transform = `scaleX(${{pct}})`;
      }};
      window.addEventListener('scroll', onScroll, {{ passive: true }});
      onScroll();
    }}

    // Render Formal Markdown
    const formalMarkdownEl = document.getElementById('formal-markdown-body');
    if (formalMarkdownEl) {{
      if (window.marked) {{
        formalMarkdownEl.innerHTML = marked.parse(mdContent);
      }} else {{
        formalMarkdownEl.textContent = mdContent;
      }}
    }}

    function escHtml(s) {{
      return String(s == null ? '' : s)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;')
        .replace(/'/g, '&#39;');
    }}

    function clampPct(v) {{
      const n = Number(v);
      return Number.isFinite(n) ? Math.max(0, Math.min(100, Math.round(n))) : 50;
    }}

    function renderBout(index) {{
      const tabsEl = document.getElementById('boutTabs');
      const headlineEl = document.getElementById('boutHeadline');
      const arenaEl = document.getElementById('fightersArena');
      const roundsEl = document.getElementById('battleRounds');
      const verdictEl = document.getElementById('boutVerdict');

      if (!Array.isArray(boutsData) || boutsData.length === 0) {{
        tabsEl.innerHTML = '';
        headlineEl.textContent = '🎯 สัปดาห์นี้ไม่พบเปเปอร์ใหม่ที่ยังไม่เคยอ่านใน PubMed (Strict Zero-Repeat Active)';
        if (arenaEl) arenaEl.style.display = 'none';
        roundsEl.innerHTML = '';
        verdictEl.innerHTML = '<strong>สถานะระบบ:</strong> กรองเปเปอร์เก่าออกทั้งหมดเพื่อไม่ให้ซ้ำ รอดึงเปเปอร์สดใหม่ในรอบจันทร์หน้าหรือเปิดดูรายละเอียดในโหมดเอกสารทางการครับ';
        return;
      }}

      if (arenaEl) arenaEl.style.display = '';
      currentBoutIndex = Math.max(0, Math.min(index, boutsData.length - 1));
      const b = boutsData[currentBoutIndex];
      if (!b) return;

      tabsEl.innerHTML = boutsData.map((item, idx) =>
        `<button type="button" class="bout-tab ${{idx === currentBoutIndex ? 'active' : ''}}" onclick="renderBout(${{idx}})">${{escHtml(item.tab_label)}}</button>`
      ).join('');

      headlineEl.textContent = '';
      if (b.main_event_badge) {{
        const mb = document.createElement('span');
        mb.style.cssText = 'display:inline-block;margin-right:6px;padding:1px 7px;border-radius:999px;background:var(--tone-amber-bg);border:1px solid var(--tone-amber-border);color:var(--tone-amber-ink);font-size:0.72rem;';
        mb.textContent = b.main_event_badge;
        headlineEl.appendChild(mb);
      }}
      headlineEl.appendChild(document.createTextNode(b.headline || ''));
      if (b.source_pmid) {{
        const pLink = document.createElement('a');
        pLink.href = b.source_url || `https://pubmed.ncbi.nlm.nih.gov/${{encodeURIComponent(b.source_pmid)}}/`;
        pLink.target = '_blank';
        pLink.rel = 'noopener';
        pLink.style.cssText = 'margin-left:8px;font-size:0.72rem;color:var(--accent);text-decoration:underline;';
        pLink.textContent = `[PMID: ${{b.source_pmid}}]`;
        headlineEl.appendChild(pLink);
      }}
      document.getElementById('redName').textContent = b.red_name || '';
      document.getElementById('redSub').textContent = b.red_sub || '';
      document.getElementById('blueName').textContent = b.blue_name || '';
      document.getElementById('blueSub').textContent = b.blue_sub || '';

      roundsEl.innerHTML = (b.rounds || []).map(r => `
        <div class="round-row">
          <div class="round-lbl">
            <span>${{escHtml(r.title)}}${{r.evidence_math ? ` <span style="font-size: 0.72rem; color: var(--accent); opacity: 0.9;">📊 ${{escHtml(r.evidence_math)}}</span>` : ''}}</span>
            <span style="color: var(--emerald);">${{escHtml(r.verdict)}}</span>
          </div>
          <div class="round-bars">
            <div class="bar-fill red" style="width: ${{clampPct(r.red_pct)}}%;"></div>
            <div class="bar-fill blue" style="width: ${{clampPct(r.blue_pct)}}%;"></div>
          </div>
        </div>
      `).join('');

      verdictEl.innerHTML = `<strong>ฟันธงหน้างาน รพ.เสิงสาง:</strong> ${{escHtml(b.verdict_text)}}`;
    }}

    // Deterministic Track Filtering across Battle & Formal modes
    function filterTrack(trackId, btn) {{
      currentTrackFilter = trackId;
      document.querySelectorAll('.pill-btn').forEach(b => b.classList.remove('active'));
      if (btn) {{
        btn.classList.add('active');
      }} else {{
        const matchingBtn = document.querySelector(`.pill-btn[data-pill-track="${{trackId}}"]`) || document.querySelector('.pill-btn');
        if (matchingBtn) matchingBtn.classList.add('active');
      }}

      // Filter Championship Cards in Battle Mode
      const champCards = document.querySelectorAll('.champ-card');
      let visibleChampCount = 0;
      champCards.forEach(card => {{
        const show = (trackId === 'all' || card.getAttribute('data-track-id') === trackId);
        card.style.display = show ? 'block' : 'none';
        if (show) visibleChampCount++;
      }});
      const emptyBattleNotice = document.getElementById('battle-filter-empty');
      if (emptyBattleNotice) {{
        emptyBattleNotice.style.display = (visibleChampCount === 0) ? 'block' : 'none';
      }}

      // Filter Track Sections in Formal Mode
      const formalSections = document.querySelectorAll('#formal-track-cards .track-section');
      formalSections.forEach(sec => {{
        if (trackId === 'all' || sec.getAttribute('data-track-id') === trackId) {{
          sec.style.display = 'block';
        }} else {{
          sec.style.display = 'none';
        }}
      }});

      // Sync Main Event Showdown card if available
      if (trackId !== 'all') {{
        const matchIdx = boutsData.findIndex(b => b.track_id === trackId);
        if (matchIdx !== -1) {{
          renderBout(matchIdx);
        }}
      }}
    }}

    function switchMode(mode) {{
      currentMode = mode;
      document.getElementById('btn-fun').classList.toggle('active', mode === 'fun');
      document.getElementById('btn-formal').classList.toggle('active', mode === 'formal');

      const isFun = (mode === 'fun');
      document.getElementById('main-showdown').style.display = isFun ? 'block' : 'none';
      document.getElementById('battle-cards-container').style.display = isFun ? 'block' : 'none';
      document.getElementById('formal-content').style.display = isFun ? 'none' : 'block';

      filterTrack(currentTrackFilter, null);
    }}

    function handleChampCardClick(boutOrTrackId, event) {{
      if (event.target.closest('.champ-read-btn')) return;
      const matchIdx = boutsData.findIndex(b => b.bout_id === boutOrTrackId || b.track_id === boutOrTrackId);
      if (matchIdx !== -1) {{
        renderBout(matchIdx);
        document.getElementById('main-showdown').scrollIntoView({{ behavior: 'smooth', block: 'start' }});
      }}
    }}

    function goToFormalTrack(trackId) {{
      switchMode('formal');
      const pill = document.querySelector(`.pill-btn[data-pill-track="${{trackId}}"]`);
      filterTrack(trackId, pill);

      setTimeout(() => {{
        const target = document.querySelector(`#formal-track-cards .track-section[data-track-id="${{trackId}}"]`);
        if (target) {{
          target.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
          target.classList.add('highlight-flash');
          setTimeout(() => {{ target.classList.remove('highlight-flash'); }}, 2000);
        }}
      }}, 150);
    }}

    function playGong() {{
      try {{
        if (!gongCtx) {{
          gongCtx = new (window.AudioContext || window.webkitAudioContext)();
        }}
        if (gongCtx.state === 'suspended') {{
          gongCtx.resume();
        }}
        const osc = gongCtx.createOscillator();
        const gain = gongCtx.createGain();
        osc.type = 'sine';
        osc.frequency.setValueAtTime(440, gongCtx.currentTime);
        osc.frequency.exponentialRampToValueAtTime(110, gongCtx.currentTime + 1.2);
        gain.gain.setValueAtTime(0.8, gongCtx.currentTime);
        gain.gain.exponentialRampToValueAtTime(0.001, gongCtx.currentTime + 1.2);
        osc.connect(gain);
        gain.connect(gongCtx.destination);
        osc.start();
        osc.stop(gongCtx.currentTime + 1.2);
      }} catch(e) {{}}
    }}

    // Quick Jump Native <dialog> Palette
    (function initQuickJump() {{
      const dlg = document.getElementById('quick-jump-dialog');
      const btn = document.getElementById('quick-jump-btn');
      const closeBtn = document.getElementById('qj-close-btn');
      const input = document.getElementById('qj-search-input');
      const list = document.getElementById('qj-results-list');
      if (!dlg || !btn || !input || !list) return;

      if (!('closedBy' in HTMLDialogElement.prototype)) {{
        dlg.addEventListener('click', (e) => {{
          if (e.target !== dlg) return;
          const r = dlg.getBoundingClientRect();
          if (r.top <= e.clientY && e.clientY <= r.top + r.height && r.left <= e.clientX && e.clientX <= r.left + r.width) return;
          dlg.close();
        }});
      }}

      const items = [
        {{ label: '☀️ สลับเป็นโหมดสว่าง (Apple Daylight)', tag: 'Theme', action: () => setTheme('light') }},
        {{ label: '📖 สลับเป็นโหมดถนอมสายตา (Claude Sepia)', tag: 'Theme', action: () => setTheme('sepia') }},
        {{ label: '🌙 สลับเป็นโหมดมืด (Linear Dark)', tag: 'Theme', action: () => setTheme('dark') }},
        {{ label: '🥊 โหมดศึกดวล Quick-Scan (Top 5)', tag: 'Mode', action: () => switchMode('fun') }},
        {{ label: '📑 โหมดเอกสารทางการ (Formal Dossier)', tag: 'Mode', action: () => switchMode('formal') }},
      ];

      boutsData.forEach((b, idx) => {{
        items.push({{
          label: `⚔️ ${{b.tab_label}} — ${{b.red_name}} vs ${{b.blue_name}}`,
          tag: 'Bout',
          action: () => {{
            switchMode('fun');
            renderBout(idx);
            document.getElementById('main-showdown').scrollIntoView({{ behavior: 'smooth', block: 'start' }});
          }}
        }});
      }});

      document.querySelectorAll('#formal-track-cards .paper-card').forEach((card) => {{
        const titleEl = card.querySelector('.paper-title');
        const sec = card.closest('.track-section');
        const tid = sec ? sec.getAttribute('data-track-id') : 'all';
        if (titleEl) {{
          items.push({{
            label: `📄 ${{titleEl.textContent.trim()}}`,
            tag: 'Paper',
            action: () => {{
              switchMode('formal');
              filterTrack(tid, document.querySelector(`.pill-btn[data-pill-track="${{tid}}"]`));
              setTimeout(() => {{
                card.scrollIntoView({{ behavior: 'smooth', block: 'center' }});
                card.classList.add('highlight-flash');
                setTimeout(() => card.classList.remove('highlight-flash'), 1800);
              }}, 120);
            }}
          }});
        }}
      }});

      let filtered = items;
      function renderList(q) {{
        const norm = (q || '').trim().toLowerCase();
        filtered = norm ? items.filter(it => it.label.toLowerCase().includes(norm) || it.tag.toLowerCase().includes(norm)) : items.slice(0, 18);
        list.replaceChildren();
        filtered.forEach((it) => {{
          const b = document.createElement('button');
          b.type = 'button';
          b.className = 'qj-item';
          const spLabel = document.createElement('span');
          spLabel.textContent = it.label;
          const spTag = document.createElement('span');
          spTag.className = 'qj-item-tag';
          spTag.textContent = it.tag;
          b.appendChild(spLabel);
          b.appendChild(spTag);
          b.addEventListener('click', () => {{ dlg.close(); it.action(); }});
          list.appendChild(b);
        }});
      }}

      function openDlg() {{
        input.value = '';
        renderList('');
        dlg.showModal();
        setTimeout(() => input.focus(), 40);
      }}

      btn.addEventListener('click', openDlg);
      if (closeBtn) closeBtn.addEventListener('click', () => dlg.close());
      input.addEventListener('input', () => renderList(input.value));
      input.addEventListener('keydown', (e) => {{
        if (e.key === 'Enter' && filtered.length > 0) {{
          e.preventDefault();
          dlg.close();
          filtered[0].action();
        }}
      }});
      document.addEventListener('keydown', (e) => {{
        if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {{
          const tag = document.activeElement ? document.activeElement.tagName : '';
          if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return;
          e.preventDefault();
          if (dlg.open) dlg.close(); else openDlg();
        }}
      }});
    }})();

    // Initialize default bout
    renderBout(0);
  </script>
</body>
</html>"""
    return html


def load_dotenv_if_exists():
    env_path = os.path.join(BASE_DIR, ".env")
    if os.path.exists(env_path):
        try:
            with open(env_path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        k, v = line.split("=", 1)
                        k = k.strip()
                        v = v.strip().strip('"').strip("'")
                        if k and not os.environ.get(k):
                            os.environ[k] = v
        except Exception as e:
            print(f"[WARN] Failed to load .env: {e}")


def send_telegram_notification(report_date, total_articles, free_pmc_count, showdown_bouts, portal_url="https://nutcodelaw.github.io/pubmed-clinical-sentinel/"):
    """
    Sends a weekly summary of the latest PubMed Sentinel surveillance to Telegram (every Monday 08:00 AM BKK).
    Reads TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID from environment variables (or local .env).
    Supports comma-separated chat IDs (e.g. personal chat and hospital channel).
    Uses standard library urllib (zero external dependencies).
    """
    load_dotenv_if_exists()
    bot_token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id_raw = os.environ.get("TELEGRAM_CHAT_ID", "").strip()

    if not bot_token or not chat_id_raw:
        print("[INFO] Telegram notification skipped: TELEGRAM_BOT_TOKEN or TELEGRAM_CHAT_ID not configured.")
        return False

    targets = [c.strip() for c in chat_id_raw.split(",") if c.strip()]
    if not targets:
        print("[INFO] No valid chat IDs specified.")
        return False

    # Guard: Dispatch ONLY in GitHub Actions CI (weekly Monday 08:00 AM BKK) or when explicitly requested via --telegram flag/FORCE_TELEGRAM
    is_ci = os.environ.get("GITHUB_ACTIONS") == "true"
    force_tg = os.environ.get("FORCE_TELEGRAM", "").lower() in ["true", "1", "yes"] or "--telegram" in sys.argv
    if not is_ci and not force_tg:
        print("[INFO] Local environment detected. Telegram dispatch paused as requested. (Automated GitHub Actions will dispatch weekly on Mondays at 08:00 AM Bangkok Time).")
        return False

    # Concise & punchy format per bout for mobile readability (shrinks dynamically 0..7 real bouts)
    bouts_lines = []
    for idx, b in enumerate(showdown_bouts, 1):
        label = b.get("tab_label", f"คู่ที่ {idx}").strip()
        prefix = "⭐" if b.get("is_main_event") else "•"
        punch = b.get("punchline") or b.get("verdict_text", "")
        if len(punch) > 85:
            punch = punch[:82] + "..."
        bouts_lines.append(f"{prefix} {html_lib.escape(label)}\n  ↳ <b>{html_lib.escape(punch)}</b>")

    bouts_summary = "\n\n".join(bouts_lines) if bouts_lines else "• สัปดาห์นี้ไม่มีเปเปอร์ใหม่ที่ยังไม่เคยอ่าน (Strict Zero-Repeat)"

    text = (
        f"🥊 <b>PubMed Clinical Sentinel v3.1.0-HQ • Weekly Briefing</b>\n"
        f"📅 <b>ประจำสัปดาห์ (วันจันทร์):</b> {report_date} (08:00 น.) | รพ.เสิงสาง (IM Team)\n\n"
        f"📊 <b>Lean Top-5 Zero-Repeat (สแกน 7 หมวด):</b>\n"
        f"• งานวิจัยฮอตใหม่สด 100% (N ≥ 30): <b>{total_articles} เรื่อง</b>\n"
        f"• PMC Full-Text อ่านฟรี: <b>{free_pmc_count} เรื่อง</b>\n\n"
        f"⚔️ <b>ศึกดวลประจำสัปดาห์ ({len(showdown_bouts)} คู่ — คู่เอก 3 คลินิกหลัก + Top 2 หมวดฮอต):</b>\n\n"
        f"{bouts_summary}\n\n"
        f"🌐 <b>เปิดอ่านหน้า Battle Arena & Clinical Dossier:</b>\n"
        f"{portal_url}\n\n"
        f"🤖 <i>Automated Weekly Surveillance Engine v3.1.0-HQ • รพ.เสิงสาง</i>"
    )

    # Hard-safety guard: Telegram limit is 4,096 chars; cap strictly at 3,500 chars
    if len(text) > 3500:
        text = text[:3450] + "...\n\n<i>(คลิกอ่านรายละเอียดทั้งหมดได้ที่ลิงก์ด้านบน)</i>"

    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    success_count = 0

    for target in targets:
        payload = {
            "chat_id": target,
            "text": text,
            "parse_mode": "HTML",
            "disable_web_page_preview": False
        }
        try:
            data = json.dumps(payload).encode("utf-8")
            req = urllib.request.Request(
                url,
                data=data,
                headers={"Content-Type": "application/json"}
            )
            with urllib.request.urlopen(req, timeout=15) as resp:
                res_body = resp.read().decode("utf-8")
                res_json = json.loads(res_body)
                if res_json.get("ok"):
                    print(f"[SUCCESS] Telegram dispatch delivered successfully to chat_id: {target}")
                    success_count += 1
                else:
                    print(f"[WARN] Telegram API error for {target}: {res_json.get('description')}")
        except Exception as e:
            err_msg = str(e)
            if hasattr(e, "read"):
                try:
                    err_msg = e.read().decode("utf-8")
                except Exception:
                    pass
            print(f"[ERROR] Failed to send Telegram notification to {target}: {err_msg}")
            if "chat not found" in err_msg.lower():
                print(f"  💡 คำแนะนำ: สำหรับ Channel/Group {target} กรุณาเชิญ Telegram Bot ที่ตั้งค่าไว้เข้ากลุ่มในฐานะ Administrator")

    return success_count > 0


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    WEEKLY_TOKEN_USAGE.update({"calls": 0, "in": 0, "out": 0, "think": 0})
    report_date = datetime.date.today().strftime("%Y-%m-%d")
    print(f"=== Starting PubMed Clinical Sentinel (Lean Top-5 v3.1.0-HQ): {report_date} ===")

    seen_data = load_json_file(SEEN_FILE, {"last_updated": None, "processed_pmids": []})
    seen_set = set(str(p) for p in seen_data.get("processed_pmids", []) if p)
    print(f"[INFO] Loaded {len(seen_set)} previously seen PMIDs (Strict Zero-Repeat enforced).")

    latest_report_path = os.path.join(REPORTS_DIR, f"{report_date}_clinical_sentinel.md")
    existing_summaries = parse_existing_markdown_summaries(REPORTS_DIR)

    raw_articles_by_track = {}
    candidate_pmids_in_run = set()

    for track in TRACK_CONFIGS:
        tid = track["id"]
        tname = track["name"]
        print(f"\n[SCAN] Searching track: {tname} (Ladder: {track.get('window_ladder', [7, 30, 90])} days)...")

        selected_articles, window_used = collect_unseen_articles_for_track(
            track, seen_set, candidate_pmids_in_run
        )
        track["days"] = window_used
        raw_articles_by_track[tid] = selected_articles

        print(
            f"  Candidate {len(selected_articles)} unseen article(s) for {tname}: "
            f"{[(a['pmid'], a.get('impact_score')) for a in selected_articles]}"
        )

    # Select Lean Top-5 winning articles (3 Core Clinics + Top 2 Broad Tracks by popularity/impact)
    articles_by_track, skipped_by_cap_tracks = select_weekly_top_articles(
        raw_articles_by_track, max_total=MAX_WEEKLY_ARTICLES
    )
    displayed_pmids = [
        a["pmid"]
        for arts in articles_by_track.values()
        for a in arts
    ]
    newly_discovered_pmids = [p for p in displayed_pmids if p not in seen_set]
    print(
        f"\n[TOP-5] Selected {len(displayed_pmids)} winning article(s) "
        f"(skipped_by_cap_tracks={sorted(skipped_by_cap_tracks)}): {displayed_pmids}"
    )

    # Enrich ONLY winning articles with Thai Quick-Scan clinical intelligence
    print("\n[AI/SYNTHESIS] Enriching Top-5 winning articles with Thai Quick-Scan clinical intelligence...")
    enrich_articles_with_gemini(articles_by_track, report_date, existing_summaries)

    # Save active track snapshot cache
    save_json_file(CACHE_FILE, articles_by_track)
    print(f"[CACHE] Saved active Lean Top-5 article snapshot to {CACHE_FILE}")

    # Build Markdown Report
    markdown_report = build_markdown_report(
        articles_by_track, report_date, skipped_by_cap_tracks=skipped_by_cap_tracks
    )

    # 1. Non-Destructive README.md update
    update_readme_non_destructive(markdown_report)
    print("[SAVE] Injected latest report into README.md without overwriting project documentation.")

    # 2. Save Historical Weekly Report
    os.makedirs(REPORTS_DIR, exist_ok=True)
    with open(latest_report_path, "w", encoding="utf-8") as f:
        f.write(markdown_report)
    print(f"[SAVE] Archived report to {latest_report_path}")

    # 3. Generate Dynamic Weekly Showdown Arena (1:1 with Top-5 winning articles, zero filler)
    print("\n[ARENA] Building up to 5 dynamic weekly showdown bouts (3 Core Clinics + Top 2 Broad Tracks)...")
    dynamic_bouts = generate_dynamic_showdown_bouts(articles_by_track, report_date, DEFAULT_SHOWDOWN_BOUTS)
    calculated_bouts = compute_dynamic_evidence_math(dynamic_bouts, articles_by_track)

    # 4. Generate Mobile Battle Arena HTML (Preserving UI v2.3 3-Mode Themes & Ctrl+K)
    os.makedirs(DOCS_DIR, exist_ok=True)
    html_dashboard = generate_html_dashboard(
        markdown_report,
        report_date,
        articles_by_track,
        calculated_bouts,
        skipped_by_cap_tracks=skipped_by_cap_tracks
    )
    html_path = os.path.join(DOCS_DIR, "index.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_dashboard)
    print(f"[SAVE] Generated Mobile Battle Arena v3.1.0-HQ at {html_path}")

    # 5. Export Standardized Multi-HQ Payload
    payload_data = {
        "schema_version": "3.1.0-HQ",
        "project": "pubmed-clinical-sentinel",
        "generated_at": datetime.datetime.now().isoformat(),
        "report_date": report_date,
        "lead_investigator": "ภก.รัฐนนท์ แสงไทยทวีพร (ประธานทีม IM โรงพยาบาลเสิงสาง)",
        "summary_metrics": {
            "total_tracks": len(TRACK_CONFIGS),
            "max_weekly_articles": MAX_WEEKLY_ARTICLES,
            "total_active_articles": len(displayed_pmids),
            "newly_discovered_pmids_count": len(newly_discovered_pmids),
            "skipped_by_cap_tracks": sorted(skipped_by_cap_tracks),
            "free_pmc_fulltext_count": sum(
                1 for arts in articles_by_track.values() for a in arts if a.get("has_free_fulltext")
            ),
            "token_usage": dict(WEEKLY_TOKEN_USAGE)
        },
        "showdown_bouts": calculated_bouts,
        "tracks": articles_by_track,
        "allied_hq_consumers": {
            "rx_sentinel_hq": "<INTERNAL_HQ_ID>",
            "nano_banana_visual_hq": "<INTERNAL_HQ_ID>",
            "game_master_supreme_hq": "<INTERNAL_HQ_ID>",
            "the_economic_bi_hq": "<INTERNAL_HQ_ID>",
            "notebooklm_refinery_hq": "<INTERNAL_HQ_ID>"
        }
    }
    save_json_file(PAYLOAD_FILE, payload_data)
    print(f"[BUS] Exported Multi-HQ standardized payload to {PAYLOAD_FILE}")

    # 6. Persist ONLY final displayed winning PMIDs (<=5) into seen_pmids.json (never burn skipped Broad tracks)
    added_seen = 0
    for p in displayed_pmids:
        if p not in seen_set:
            seen_data.setdefault("processed_pmids", []).append(p)
            seen_set.add(p)
            added_seen += 1
    if added_seen > 0:
        seen_data["last_updated"] = report_date
        save_json_file(SEEN_FILE, seen_data)
        print(f"[DATA] Updated seen_pmids.json with {added_seen} newly displayed PMIDs (Total seen: {len(seen_set)}).")

    # 7. Telegram Weekly Surveillance Dispatch (Mondays 08:00 AM BKK)
    print("\n[TELEGRAM] Checking Telegram dispatch configuration (Mondays 08:00 AM BKK)...")
    send_telegram_notification(
        report_date=report_date,
        total_articles=len(displayed_pmids),
        free_pmc_count=sum(
            1 for arts in articles_by_track.values() for a in arts if a.get("has_free_fulltext")
        ),
        showdown_bouts=calculated_bouts,
        portal_url="https://nutcodelaw.github.io/pubmed-clinical-sentinel/"
    )

    total_tok = WEEKLY_TOKEN_USAGE["in"] + WEEKLY_TOKEN_USAGE["out"] + WEEKLY_TOKEN_USAGE["think"]
    print(
        f"[TOKENS] Weekly Total -> calls={WEEKLY_TOKEN_USAGE['calls']} "
        f"in={WEEKLY_TOKEN_USAGE['in']} out={WEEKLY_TOKEN_USAGE['out']} "
        f"think={WEEKLY_TOKEN_USAGE['think']} total={total_tok}"
    )
    print("\n=== PubMed Clinical Sentinel v3.1.0-HQ completed successfully! ===")


if __name__ == "__main__":
    main()
