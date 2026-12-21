# 🛡️ PubMed Clinical Sentinel & Battle Arena Engine (v2.1.0-HQ)
### ระบบเฝ้าระวังงานวิจัยทางคลินิกอัจฉริยะ 7 สายงาน และสังเวียนดวลยาบนมือถือ (Mobile Battle Arena)
**สำหรับงานบริการบริบาลเภสัชกรรมคลินิก โรงพยาบาลเสิงสาง**

[![GitHub Pages](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-brightgreen?style=for-the-badge&logo=github)](https://nutcodelaw.github.io/pubmed-clinical-sentinel/)
[![Canva Template](https://img.shields.io/badge/Canva-Pro%20Template-00C4CC?style=for-the-badge&logo=canva)](https://canva.link/v9g5tfxdg349vbg)
[![Surveillance Tracks](https://img.shields.io/badge/Active%20Tracks-7%20Clinical%20Tracks-blue?style=for-the-badge)](https://github.com/NutCodeLaw/pubmed-clinical-sentinel)
[![Automation](https://img.shields.io/badge/Automation-GitHub%20Actions%2024%2F7-purple?style=for-the-badge&logo=githubactions)](https://github.com/NutCodeLaw/pubmed-clinical-sentinel/actions)

---

## 🌟 จุดเด่นและความสามารถหลัก (Core Capabilities)

1. **7-Track Clinical Surveillance Engine:**
   * สแกน PubMed / NCBI Entrez อัตโนมัติ ครอบคลุม 7 สายคลินิกสำคัญของโรงพยาบาลเสิงสาง
   * ตัวกรองตัด Noise อัจฉริยะ: กรองเฉพาะงานวิจัยคุณภาพสูง, ตรวจจับกลุ่มตัวอย่าง ($N \ge 30$), และไฮไลต์เปเปอร์อ่านฟรี (Free PMC Full-Text Badge)
2. **⚔️ Clinical Battle Arena UI (สังเวียนดวลยาบนมือถือ):**
   * เปลี่ยนบทความวิชาการทื่อๆ เป็น **"ศึกมวยคู่เอก (3-Round Showdown)"** เปรียบเทียบยาคู่แข่งขันชัดเจนใน 10 วินาที
   * **Interactive Web Audio Gong:** เคาะระฆังเปิดศึกเวทีมวยด้วยพลัง Web Audio API ไม่ต้องโหลดไฟล์ MP3 ภายนอก
   * **Chibi Pharmacist Mascot:** มาสคอตเภสัชกรจิ๋วสรุปประเด็นฟันธงหน้างานสไตล์มังงะ
   * **1-Click Mode Toggle:** สลับระหว่าง `[🎮 โหมดศึกดวล (Battle Mode)]` และ `[📄 โหมดทางการ (Formal)]` ได้อย่างอิสระ
3. **🤝 เครือข่าย 5 ศูนย์บัญชาการพันธมิตร (5-Allied HQ Grid):**
   * เชื่อมต่อท่อส่งต่อความรู้ (Knowledge Pipes) กับ 5 ศูนย์แม่บท: `Rx-Sentinel HQ`, `Nano Banana Visual HQ`, `Game Master Supreme HQ`, `The Economic / BI-HQ`, และ `NotebookLM Refinery HQ`
4. **⏰ 24/7 Cloud Automation:**
   * รันสแกนอัตโนมัติบน GitHub Actions ทุกเช้าวันจันทร์ เวลา 07:00 น. (00:00 UTC)
   * ระบบจดจำ PMID (`seen_pmids.json`) ป้องกันการดึงและสรุปงานวิจัยซ้ำซ้อน 100%

---

## 🎯 7 สายคลินิกเฝ้าระวัง (The 7 Surveillance Tracks)

| สายงาน | ไอคอน | ชื่อสายคลินิก | กรอบเวลาสแกน | จุดเน้นเชิงเภสัชกรรม รพ.เสิงสาง |
| :---: | :---: | :--- | :---: | :--- |
| **Track 1** | 🫁 | **Asthma & COPD Pharmacotherapy** | 14 วัน | Triple Therapy, Biologics (TSLP/IL-5), Inhaler Devices |
| **Track 2** | 🚭 | **Smoking Cessation** | 60 วัน | Varenicline, Bupropion, Cytisine, คลินิกฟ้าใส รพ.เสิงสาง |
| **Track 3** | 🌿 | **Thai Herbal Medicine in Respiratory** | 180 วัน | ฟ้าทะลายโจร (Andrographolide mg), มะขามป้อม, ขมิ้นชัน, หญ้าดอกขาว |
| **Track 4** | 🫀 | **Cardio-Renal-Metabolic (CRM)** | 14 วัน | SGLT2i, GLP-1 RA, Finerenone, ชะลอไตเสื่อมใน DM/CKD/HF |
| **Track 5** | 🩸 | **Anticoagulation & High Alert Drugs** | 30 วัน | Warfarin vs DOACs, INR Stability, Bleeding vs Thrombosis |
| **Track 6** | 🦠 | **Antimicrobial Stewardship (AMS)** | 45 วัน | Short-course Antibiotics, RDU, IV-to-Oral Switch |
| **Track 7** | 👴 | **Deprescribing & Polypharmacy** | 60 วัน | การตัดยาล้นเกินในผู้สูงอายุ, Beers / STOPP Criteria |

---

## 📁 โครงสร้างโปรเจกต์ (Repository Architecture)

```
pubmed-clinical-sentinel/
├── .github/
│   └── workflows/
│       └── weekly_sentinel.yml       # GitHub Actions 24/7 Automated Cron
├── data/
│   └── seen_pmids.json              # ฐานข้อมูลจดจำ PMID ป้องกันการสแกนซ้ำ
├── docs/
│   └── index.html                   # หน้าเว็บ Mobile Battle Arena (GitHub Pages)
├── reports/
│   └── 2026-11-12_respiratory_sentinel.md  # รายงานสรุปคลินิกรอบสัปดาห์
├── scripts/
│   └── sentinel.py                  # เครื่องยนต์หลักดึง PubMed, ประมวลผล & สร้างเว็บ
├── ALLIED_HQ_HANDSHAKE_REGISTRY.md   # ทะเบียนและสเปกท่อส่งต่อความรู้ 5 ศูนย์แม่บท
├── ALLIED_HQ_HANDSHAKE_REGISTRY.json # สเปกเชื่อมต่อระดับ Machine-Readable
├── KNOWLEDGE_BASE_MASTER.md          # ฐานข้อมูลองค์ความรู้แม่บทจากการพัฒนา
├── project_manifest.json             # Manifest ประจำโปรเจกต์ (v2.1.0-HQ)
├── requirements.txt                  # Python Dependencies
└── README.md                         # คู่มือภาพรวมโครงการ
```

---

## 🚀 วิธีการติดตั้งและรันงาน (Quickstart Guide)

### 1. รันบนเครื่องคอมพิวเตอร์ (Local Execution)
```bash
# Clone โปรเจกต์
git clone https://github.com/NutCodeLaw/pubmed-clinical-sentinel.git
cd pubmed-clinical-sentinel

# ติดตั้ง Dependencies
pip install -r requirements.txt

# สั่งรันเครื่องยนต์สแกน 7 สายคลินิกทันที
python scripts/sentinel.py
```
*เมื่อสคริปต์รันเสร็จ จะอัปเดตไฟล์ `data/seen_pmids.json`, บันทึกรายงานใน `reports/`, และอัปเดตหน้าเว็บ `docs/index.html` โดยอัตโนมัติ*

### 2. ดูผลลัพธ์ผ่านหน้าเว็บมือถือทันที
เปิดไฟล์ `docs/index.html` บน Browser ใดๆ หรือเข้าชมผ่าน [Live GitHub Pages](https://nutcodelaw.github.io/pubmed-clinical-sentinel/)

---

## 🌐 ลิงก์เชื่อมโยงสำคัญ (Ecosystem Links)
* 📱 **Mobile Battle Arena Portal:** [https://nutcodelaw.github.io/pubmed-clinical-sentinel/](https://nutcodelaw.github.io/pubmed-clinical-sentinel/)
* 🎨 **Canva Pro Editable Presentation:** [https://canva.link/v9g5tfxdg349vbg](https://canva.link/v9g5tfxdg349vbg) (Design ID: `DAHarQlAFX8`)
* 📦 **GitHub Repository:** [https://github.com/NutCodeLaw/pubmed-clinical-sentinel](https://github.com/NutCodeLaw/pubmed-clinical-sentinel)

---

**จัดทำและดูแลโดย:**  
**ภก.รัฐนนท์ แสงไทยทวีพร**  
*เภสัชกรชำนาญการ (ประธานทีม Information Management โรงพยาบาลเสิงสาง)*

---

## 📋 รายงานสรุปงานวิจัยทางคลินิกล่าสุด (Latest Weekly Digest)

<!-- SENTINEL_REPORT_START -->

# 🩺 สรุปรายงานวิจัยทางคลินิก 7 หมวดสำคัญ (Clinical Pharmacy Research Update)
**ประจำวันที่:** 2026-12-21 | **เวอร์ชันเครื่องยนต์:** `v3.0.0-HQ (Zero-Repeat PubMed & Dynamic Arena)`  
*กลุ่มงานเภสัชกรรมและทีมสารสนเทศทางการแพทย์ (IM Team) โรงพยาบาลเสิงสาง*

---

### 1. 🫁 เภสัชบำบัดโรคหอบหืดและปอดอุดกั้นเรื้อรัง (Asthma & COPD Clinic)

#### 1. Inhaled corticosteroid/long-acting β₂-agonist (ICS/LABA) versus long-acting β₂-agonist/long-acting muscarinic antagonist (LABA/LAMA) and monotherapies for chronic obstructive pulmonary disease (COPD): a systematic review and network meta-analysis.
- **วารสาร & PMID:** The Cochrane database of systematic reviews • [PMID: 43203273](https://pubmed.ncbi.nlm.nih.gov/43203273/) • `📚 2 Studies (SR/NMA) • 👥 N=110,395` • `🔥 Impact 80/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13879729/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🟢 มีในคลังยา รพ.เสิงสาง`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ยาทาสูดคู่ (ICS/LABA หรือ LABA/LAMA) ลดการกำเริบของ COPD ได้ดีกว่ายาเดี่ยว แต่ ICS/LABA เสี่ยงปอดบวมเพิ่มขึ้น
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 110,395]
  • [ICS/LABA เพิ่มความเสี่ยง pneumonia เทียบกับ LABA/LAMA (RR 1.61, 95% CrI 1.33-1.97)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** เลือกใช้ LABA/LAMA เป็นตัวเลือกแรกใน COPD เพื่อลดความเสี่ยงปอดอักเสบ ยกเว้นผู้ป่วยที่มีความเสี่ยงหอบกำเริบเด่นชัดค่อยพิจารณา ICS/LABA
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ทบทวนเทคนิคการพ่นยา (Inhaler Technique) ทุกครั้งก่อนปรับ Step ยา • ยากลุ่ม Biologics ต้องคัดกรอง Eosinophils/FeNO ตามเกณฑ์
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ยากลุ่ม Biologics มีราคาสูง ควรจำกัดเฉพาะเคส Severe Refractory ที่ลดการแอดมิดหรือลด Oral Steroid ได้ชัดเจน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43203273/)

#### 2. Maintenance systemic corticosteroids for the management of asthma: systematic review and meta-analysis of benefits and harms.
- **วารสาร & PMID:** Annals of allergy, asthma & immunology : official publication of the American College of Allergy, Asthma, & Immunology • [PMID: 43211879](https://pubmed.ncbi.nlm.nih.gov/43211879/) • `📚 8 Studies (SR/MA) • 👥 N=1,792` • `📊 Score 67/100`
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** สเตียรอยด์ชนิดกินระยะยาวในหอบหืด ให้ประโยชน์น้อยมากแถมผลข้างเคียงพียบ สู้ใช้ high-dose ICS พ่นไม่ได้
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 1,792]
  • [High-dose ICS คุมอาการได้ดีกว่า (MD -0.45) และลด severe exacerbations (OR 0.22)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** หลีกเลี่ยงการใช้ systemic corticosteroid ระยะยาวในหอบหืด พยายามปรับยาพ่นให้อยู่ในระดับ high-dose ICS เสมอเพื่อความปลอดภัย
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ทบทวนเทคนิคการพ่นยา (Inhaler Technique) ทุกครั้งก่อนปรับ Step ยา • ยากลุ่ม Biologics ต้องคัดกรอง Eosinophils/FeNO ตามเกณฑ์
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ยากลุ่ม Biologics มีราคาสูง ควรจำกัดเฉพาะเคส Severe Refractory ที่ลดการแอดมิดหรือลด Oral Steroid ได้ชัดเจน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43211879/)

---

### 2. 🚭 เภสัชบำบัดช่วยเลิกบุหรี่ (Smoking Cessation / คลินิกฟ้าใส)

#### 1. Predictors of day-to-day smoking abstinence in low-income adults participating in a trial of an incentive-based smoking cessation intervention.
- **วารสาร & PMID:** Drug and alcohol dependence • [PMID: 43118586](https://pubmed.ncbi.nlm.nih.gov/43118586/) • `👥 N=269 (RCT)` • `📊 Score 51/100`
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** แรงจูงใจทางการเงินและการใช้ยาต่อเนื่องช่วยเพิ่มวันงดสูบบุหรี่ได้จริงในกลุ่มผู้มีรายได้น้อย
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 269]
  • [Financial incentives เพิ่มโอกาสเลิกบุหรี่ (OR 6.33)]
  • [การใช้ยาทุกวันพยากรณ์การงดสูบบุหรี่วันต่อวันได้ (OR 2.12)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** เน้นย้ำผู้ป่วยเลิกบุหรี่ให้ใช้ Cessation medication ต่อเนื่องทุกวันเพื่อความสำเร็จ และติดตามกลุ่มผู้หญิงใกล้ชิดเป็นพิเศษ
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** คัดกรองประวัติโรคลมชัก (Seizure risk) ก่อนจ่าย Bupropion ในคลินิกฟ้าใส • ติดตามอาการนอนไม่หลับและน้ำหนักตัว
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** การช่วยให้ผู้ป่วยเลิกบุหรี่สำเร็จในคลินิกฟ้าใส ให้ผลตอบแทนทางเศรษฐศาสตร์สาธารณสุขสูงสุดในการลดโรคหัวใจและ COPD กำเริบ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43118586/)

#### 2. Dosage regimen of cytisine for smoking cessation: a systematic review and network meta-analysis.
- **วารสาร & PMID:** Tobacco control • [PMID: 43078600](https://pubmed.ncbi.nlm.nih.gov/43078600/) • `📚 Network Meta-Analysis (NMA)` • `📊 Score 50/100`
- **สถานะบัญชียา รพ.เสิงสาง:** `🔴 ยานอกบัญชี รพ. / ผู้ท้าชิงเข้า PTC`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ข้อมูล Systematic review และ Network meta-analysis เกี่ยวกับขนาดการใช้ Cytisine ในการเลิกบุหรี่
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = ไม่ระบุ (NMA)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ติดตามข้อมูลขนาดโดส Cytisine ที่เหมาะสมเพิ่มเติมเพื่อประยุกต์ใช้เป็นทางเลือกเสริมในการเลิกบุหรี่ในอนาคต
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** คัดกรองประวัติโรคลมชัก (Seizure risk) ก่อนจ่าย Bupropion ในคลินิกฟ้าใส • ติดตามอาการนอนไม่หลับและน้ำหนักตัว
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** การช่วยให้ผู้ป่วยเลิกบุหรี่สำเร็จในคลินิกฟ้าใส ให้ผลตอบแทนทางเศรษฐศาสตร์สาธารณสุขสูงสุดในการลดโรคหัวใจและ COPD กำเริบ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43078600/)

---

### 3. 🧠 เภสัชบำบัดโรคจิตเภทและยาจิตเวช (Schizophrenia & Psychopharmacology Clinic)

#### 1. Novel Antipsychotic Medications and Cognitive Changes in Schizophrenia and Psychiatric Disorders: A Systematic Review and Meta-Analysis of Pre-Post Studies.
- **วารสาร & PMID:** Saudi medical journal • [PMID: 43208620](https://pubmed.ncbi.nlm.nih.gov/43208620/) • `📚 SR/MA • 👥 N=2,495` • `🔥 Impact 77/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13879832/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🟢 มีในคลังยา รพ.เสิงสาง`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ยาต้านทางจิตเภทกลุ่ม Olanzapine และ Risperidone สัมพันธ์กับการเปลี่ยนแปลงด้านการเรียนรู้และ executive function
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 2,495]
  • [Olanzapine และ Risperidone ให้ผล Pre-post ด้าน executive function ชัดเจน (SMD -0.32 ถึง -1.02)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ตระหนักว่าการเปลี่ยนแปลงทางปัญญาอาจมาจากหลายปัจจัยร่วม (เช่น อาการที่ดีขึ้นหรือ practice effect) ควรประเมินผู้ป่วยแบบองค์รวม
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** Psych Safety Guard: ติดตาม ANC/WBC ในผู้ใช้ Clozapine (เสี่ยง Agranulocytosis) • เฝ้าระวัง QTc prolongation, EPS/TD และ Metabolic syndrome
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ลดต้นทุน Re-admission จิตเวช: การคุม Adherence หรือใช้ยาฉีด LAI ในกลุ่มขาดยาซ้ำ ช่วยลดค่าใช้จ่ายแอดมิดฉุกเฉินและการส่งต่อ รพ.จิตเวชชัดเจน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43208620/)

#### 2. Blood-Based Prognostic Biomarkers and Their Associations With Outcomes Following Antipsychotic Treatment in First-Episode Psychosis: a Systematic Review.
- **วารสาร & PMID:** Schizophrenia bulletin • [PMID: 43185942](https://pubmed.ncbi.nlm.nih.gov/43185942/) • `📚 4 Studies (SR/MA)` • `🔥 Impact 72/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13867838/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ระดับสารบ่งชี้การอักเสบในเลือดช่วงเริ่มต้นอาจช่วยพยากรณ์การตอบสนองต่อยาต้านจิตเภทในภาวะจิตเภทเฉียบพลันครั้งแรก
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 44 การศึกษาที่รวบรวม]
  • [High baseline CRP และ cytokines สัมพันธ์กับการตอบสนองต่อยาที่แย่ลง]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ยังไม่แนะนำให้ใช้ Biomarker ในทางปฏิบัติทั่วไปเนื่องจากความหลากหลายสูง ให้ยึดการประเมินอาการทางคลินิกเป็นหลัก
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** Psych Safety Guard: ติดตาม ANC/WBC ในผู้ใช้ Clozapine (เสี่ยง Agranulocytosis) • เฝ้าระวัง QTc prolongation, EPS/TD และ Metabolic syndrome
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ลดต้นทุน Re-admission จิตเวช: การคุม Adherence หรือใช้ยาฉีด LAI ในกลุ่มขาดยาซ้ำ ช่วยลดค่าใช้จ่ายแอดมิดฉุกเฉินและการส่งต่อ รพ.จิตเวชชัดเจน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43185942/)

---

### 4. 🔥 งานวิจัยยาตัวท็อปหลากหลายโรค (Hot Drug Trials • Top Core Journals)

#### 1. 5-year outcomes of chemotherapy de-escalation in HER2-positive early breast cancer and exploratory circulating tumor DNA analyses from the randomized phase 2 PHERGain trial.
- **วารสาร & PMID:** Nature medicine • [PMID: 42957778](https://pubmed.ncbi.nlm.nih.gov/42957778/) • `👥 N=267 (RCT)` • `🔥 Impact 76/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13863476/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** การลดความเข้มข้นของเคมีบำบัดในมะเร็งเต้านม HER2-positive ที่ตอบสนองดี ให้ผลรอดชีวิตระยะยาวที่น่าพอใจ
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 267]
  • [5-year iDFS ในกลุ่มปรับลดเคมีบำบัดเท่ากับ 89.5%]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ติดตามแนวทางการรักษาแบบ de-escalation ในมะเร็งเต้านมเพื่อลดพิษจากยาเคมีบำบัดเมื่อผู้ป่วยตอบสนองต่อการรักษาเป้าหมาย
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ตรวจสอบเกณฑ์การปรับขนาดยาตาม eGFR/ตับ และคัดกรองอันตรกิริยาระหว่างยาก่อนประยุกต์ใช้ในผู้ป่วยนอก/ใน รพ.เสิงสาง
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประเมิน Cost-Effectiveness & 1-Yr Budget Impact เทียบกับยาที่มีในบัญชียาหลักแห่งชาติ รพ.เสิงสาง ก่อนเสนอเข้า PTC
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/42957778/)

#### 2. Efficacy and safety of amlitelimab, a non-depleting anti-OX40 ligand antibody, as monotherapy in moderate-to-severe atopic dermatitis: results from the COAST-1 and COAST-2 randomised phase 3 trials.
- **วารสาร & PMID:** Lancet (London, England) • [PMID: 43112881](https://pubmed.ncbi.nlm.nih.gov/43112881/) • `👥 N=589 (RCT)` • `🔥 Impact 76/100`
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** Amlitelimab ฉีดทุก 4 หรือ 12 สัปดาห์ ปลอดภัยและช่วย改善อาการผื่นภูมิแพ้ผิวหนังอักเสบปานกลางถึงรุนแรงได้
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 589]
  • [EASI-75 สูงกว่ายาหลอกอย่างมีนัยสำคัญในกลุ่ม COAST-1]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** จับตาดูยาฉีดชีววัตถุกลุ่มใหม่นี้เป็นทางเลือกเสริม เมื่อเข้าสู่บัญชีเวชภัณฑ์สำหรับผู้ป่วย Atopic dermatitis ที่รักษายาก
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ตรวจสอบเกณฑ์การปรับขนาดยาตาม eGFR/ตับ และคัดกรองอันตรกิริยาระหว่างยาก่อนประยุกต์ใช้ในผู้ป่วยนอก/ใน รพ.เสิงสาง
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประเมิน Cost-Effectiveness & 1-Yr Budget Impact เทียบกับยาที่มีในบัญชียาหลักแห่งชาติ รพ.เสิงสาง ก่อนเสนอเข้า PTC
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43112881/)

#### 3. Cardiovascular safety of orforglipron versus insulin glargine in adults with type 2 diabetes at increased cardiovascular risk (ACHIEVE-4): a phase 3, event-driven, randomised, open-label, non-inferiority, active comparator trial.
- **วารสาร & PMID:** Lancet (London, England) • [PMID: 42815506](https://pubmed.ncbi.nlm.nih.gov/42815506/) • `👥 N=2,749 (RCT)` • `🔥 Impact 72/100`
- **สถานะบัญชียา รพ.เสิงสาง:** `🟢 มีในคลังยา รพ.เสิงสาง`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ยาฉีดอินซูลิน glargine เทียบกับ Orforglipron (ยากิน GLP-1 RA) ยืนยันความปลอดภัยด้านCV ไม่ด้อยกว่ากันในเบาหวาน T2
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 2,749]
  • [MACE-4 Non-inferiority สำเร็จ (HR 0.84, p < 0.0001)]
  • [GI adverse events พบ 62.1% ใน orforglipron]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ระวังผลข้างเคียงทางเดินอาหารเมื่อเริ่มยากิน GLP-1 RA และใช้เป็นทางเลือกเพื่อความปลอดภัยทางหัวใจในผู้ป่วย T2DM
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ตรวจสอบเกณฑ์การปรับขนาดยาตาม eGFR/ตับ และคัดกรองอันตรกิริยาระหว่างยาก่อนประยุกต์ใช้ในผู้ป่วยนอก/ใน รพ.เสิงสาง
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประเมิน Cost-Effectiveness & 1-Yr Budget Impact เทียบกับยาที่มีในบัญชียาหลักแห่งชาติ รพ.เสิงสาง ก่อนเสนอเข้า PTC
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/42815506/)

---

### 5. 💊 งานบริบาลเภสัชกรรมคลินิก & ความร่วมมือในการใช้ยา (Clinical Pharmacy & MTM)

#### 1. Cost-effectiveness of community-based interventions for prevention and management of hypertension: a systematic review.
- **วารสาร & PMID:** BMJ public health • [PMID: 43195756](https://pubmed.ncbi.nlm.nih.gov/43195756/) • `📚 44 Studies (SR/MA)` • `🔥 Impact 85/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13872093/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** การดำเนินโครงการดูแลสุขภาพชุมชนและเภสัชกรดูแลเรื่องความดันโลหิตมีความคุ้มค่าทางเศรษฐศาสตร์สูง
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 44 การศึกษาที่รวบรวม]
  • [84% ของงานวิจัยระบุว่า CBI คุ้มค่าหรือประหยัดต้นทุน โดยเฉพาะบทบาทเภสัชกรและ Non-physician]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** สนับสนุนบทบาทเภสัชกรโรงพยาบาลในการร่วมคัดกรองและติดตามผู้ป่วยความดันโลหิตสูงในชุมชนเพื่อเพิ่มความคุ้มค่าด้านสาธารณสุข
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** เชื่อมข้อมูล Medication Reconciliation ตั้งแต่แรกรับถึงจำหน่าย (Discharge Counseling) พร้อมตรวจสอบ DRPs และ Adherence ซ้ำทุกนัด
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** บริการ MTM และ Med Rec โดยเภสัชกรช่วยลดมูลค่าค่ายาสูญเปล่าและลด 30-day Readmission สร้าง High ROI ให้ทีมสหวิชาชีพ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43195756/)

#### 2. Effectiveness of eHealth Strategies on Pain, Disease Activity, Fatigue, and Quality of Life in Patients With Rheumatoid Arthritis: Systematic Review and Meta-Analysis.
- **วารสาร & PMID:** JMIR mHealth and uHealth • [PMID: 43197411](https://pubmed.ncbi.nlm.nih.gov/43197411/) • `📚 18 Studies (SR/MA) • 👥 N=4,458` • `🔥 Impact 77/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13876303/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** eHealth strategies ช่วยสนับสนุนการดูแลโรคข้ออักเสบรูมาตอยด์ แต่หลักฐานเรื่องการลดปวดและโรคสงบยังมีน้อย
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 4,458 (18 RCTs)]
  • [หลักฐานด้านความมีประสิทธิผลระยะยาวต่อ pain และ disease activity ยังมีความแน่นอนต่ำ]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ใช้ eHealth เป็นเครื่องมือเสริม (เช่น เตือนกินยา ติดตามอาการ) ควบคู่กับการรักษามาตรฐาน ไม่ควรใช้ทดแทนการพบแพทย์
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** เชื่อมข้อมูล Medication Reconciliation ตั้งแต่แรกรับถึงจำหน่าย (Discharge Counseling) พร้อมตรวจสอบ DRPs และ Adherence ซ้ำทุกนัด
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** บริการ MTM และ Med Rec โดยเภสัชกรช่วยลดมูลค่าค่ายาสูญเปล่าและลด 30-day Readmission สร้าง High ROI ให้ทีมสหวิชาชีพ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43197411/)

---

### 6. ⚠️ ความปลอดภัยด้านยา, ADR, Drug Interactions & High-Alert Drugs

#### 1. Venous thromboembolism and mortality following total knee and hip arthroplasty: a systematic review and meta-analysis of randomized controlled trials comparing enoxaparin versus rivaroxaban.
- **วารสาร & PMID:** Patient safety in surgery • [PMID: 43206987](https://pubmed.ncbi.nlm.nih.gov/43206987/) • `📚 15 Studies (SR/MA) • 👥 N=15,105` • `🔥 Impact 80/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13883728/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🟡 ยาบัญชี จ(2) / เงื่อนไขเฉพาะ รพ.`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** Rivaroxaban อาจป้องกัน Major VTE หลังผ่าตัดเปลี่ยนข้อเข่าเทียมได้ดีกว่า Enoxaparin โดยมีความปลอดภัยเรื่องเลือดออกใกล้เคียงกัน
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 15,105]
  • [Major VTE ในเข่าเทียมต่ำกว่าเมื่อใช้ rivaroxaban (RR 1.86 ในฝั่ง enoxaparin)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** พิจารณาใช้ Rivaroxaban เป็นทางเลือกสำหรับป้องกัน VTE หลังผ่าตัดเปลี่ยนข้อเข่าเทียมเพื่อความสะดวกและความปลอดภัยที่ยอมรับได้
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ประเมินค่าไต CrCl ก่อนจ่าย DOACs • กรณีใช้ Warfarin ให้คุม Target INR 2.0–3.0 และตรวจสอบ DDI กับยาฆ่าเชื้อ/สมุนไพร/จิตเวช
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** การคัดกรอง ADE/Bleeding ล่วงหน้าและเลือกยาปลอดภัยในกลุ่มเสี่ยงสูง ช่วยลดค่านอน รพ. จากภาวะแทรกซ้อนรุนแรงได้มหาศาล
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43206987/)

#### 2. Direct oral anticoagulant in cerebral venous sinus thrombosis: efficacy and safety evaluation.
- **วารสาร & PMID:** Thrombosis journal • [PMID: 43200086](https://pubmed.ncbi.nlm.nih.gov/43200086/) • `📚 12 Studies (SR/MA) • 👥 N=2,422` • `🔥 Impact 77/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13879286/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🟡 ยาบัญชี จ(2) / เงื่อนไขเฉพาะ รพ.`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** DOACs (โดยเฉพาะ rivaroxaban และ apixaban) เป็นทางเลือกที่ปลอดภัยและมีประสิทธิภาพไม่ต่างจากยาต้านการแข็งตัวเดิมในโรค CVST
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 2,422]
  • [Major bleeding ต่ำมาก (0 - 8.3%)]
  • [Recanalization สำเร็จค่อนข้างดี (36 - 68%)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** สามารถพิจารณาใช้ DOACs ในภาวะหลอดเลือดดำสมองอุดตัน (CVST) ตามความเหมาะสมของผู้ป่วยเพื่อความสะดวกในการบริหารยา
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ประเมินค่าไต CrCl ก่อนจ่าย DOACs • กรณีใช้ Warfarin ให้คุม Target INR 2.0–3.0 และตรวจสอบ DDI กับยาฆ่าเชื้อ/สมุนไพร/จิตเวช
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** การคัดกรอง ADE/Bleeding ล่วงหน้าและเลือกยาปลอดภัยในกลุ่มเสี่ยงสูง ช่วยลดค่านอน รพ. จากภาวะแทรกซ้อนรุนแรงได้มหาศาล
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43200086/)

---

### 7. 🛡️ การใช้ยาสมเหตุผล: จัดการยาปฏิชีวนะ & ลดยาไม่เหมาะสม (AMS & Deprescribing)

#### 1. Prevalence of antibiotic use and its appropriate prescribing in hospitals across Ghana: a systematic review and meta-analysis and the implications.
- **วารสาร & PMID:** Frontiers in pharmacology • [PMID: 43194907](https://pubmed.ncbi.nlm.nih.gov/43194907/) • `📚 26 Studies (SR/MA) • 👥 N=118,408` • `🔥 Impact 80/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13869621/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** อัตราการใช้ยาปฏิชีวนะในโรงพยาบาลที่กานาสูงถึง 64% แต่ความเหมาะสมในการสั่งใช้ยังต่ำ ชี้ความจำเป็นของ Antimicrobial Stewardship
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 118,408]
  • [Pooled prevalence การใช้ยาปฏิชีวนะ 64%]
  • [ความเหมาะสมในการสั่งใช้เพียง 57%]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** เข้มงวดกับนโยบาย AMS ใน รพ.เสิงสาง ตรวจสอบการใช้ยาตามเกณฑ์ AWaRe และส่งเสริมความเหมาะสมในการจ่ายยาปฏิชีวนะทั้งในผู้ป่วยนอกและใน
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ใช้ Short-Course AMS เฉพาะเคส Non-severe ที่อาการดีขึ้นครบ 48 ชม. • การหยุด BZD/PPI ในผู้สูงอายุต้องทำ Stepwise Tapering เสมอ
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประหยัดงบยาปฏิชีวนะ 40–50% ต่อคอร์ส ลดเชื้อดื้อยาแพง และลด Polypharmacy Waste ในคลินิกผู้สูงอายุ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43194907/)

#### 2. Prevalence of carbapenem-resistant Klebsiella pneumoniae and associated carbapenemase genes among clinical isolates in Iran: a systematic review and meta-analysis.
- **วารสาร & PMID:** BMC infectious diseases • [PMID: 43181691](https://pubmed.ncbi.nlm.nih.gov/43181691/) • `📚 6 Studies (SR/MA) • 👥 N=6,708` • `🔥 Impact 80/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13866305/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** เชื้อ Klebsiella pneumoniae ดื้อยา Carbapenem (CRKP) ในอิหร่านสูงถึง 51% โดยพบยีนดื้อยา OX40-like สูงสุด
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 6,708 ไอโซเลท]
  • [Pooled CRKP prevalence 51%]
  • [blaOXA-48-like พบบ่อยที่สุด (66%)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** เฝ้าระวังเชื้อดื้อยา Gram-negative อย่างเข้มงวดในโรงพยาบาล และปฏิบัติตามหลัก Infection Control เพื่อป้องกันการแพร่กระจาย
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ใช้ Short-Course AMS เฉพาะเคส Non-severe ที่อาการดีขึ้นครบ 48 ชม. • การหยุด BZD/PPI ในผู้สูงอายุต้องทำ Stepwise Tapering เสมอ
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประหยัดงบยาปฏิชีวนะ 40–50% ต่อคอร์ส ลดเชื้อดื้อยาแพง และลด Polypharmacy Waste ในคลินิกผู้สูงอายุ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43181691/)

---

**จัดทำโดย:** ภก.รัฐนนท์ แสงไทยทวีพร, เภสัชกรชำนาญการ  
*ประธานทีม Information Management (IM) โรงพยาบาลเสิงสาง*

<!-- SENTINEL_REPORT_END -->
