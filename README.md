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
**ประจำวันที่:** 2026-12-14 | **เวอร์ชันเครื่องยนต์:** `v3.0.0-HQ (Zero-Repeat PubMed & Dynamic Arena)`  
*กลุ่มงานเภสัชกรรมและทีมสารสนเทศทางการแพทย์ (IM Team) โรงพยาบาลเสิงสาง*

---

### 1. 🫁 เภสัชบำบัดโรคหอบหืดและปอดอุดกั้นเรื้อรัง (Asthma & COPD Clinic)

#### 1. Duration of maintained response and risk of relapse after discontinuation or dose de-escalation of biologic therapy in adults with severe asthma: a systematic review and meta-analysis.
- **วารสาร & PMID:** The Journal of asthma : official journal of the Association for the Care of Asthma • [PMID: 43147152](https://pubmed.ncbi.nlm.nih.gov/43147152/) • `📚 21 Studies (SR/MA) • 👥 N=6,153` • `🔥 Impact 70/100`
- **สถานะบัญชียา รพ.เสิงสาง:** `🔴 ยานอกบัญชี รพ. / ผู้ท้าชิงเข้า PTC`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** หยุดหรือลดขนาดยาชีววัตถุในหอบหืดรุนแรง ทำให้อาการกำเริบราว 1 ใน 3 ภายในหนึ่งปี แต่ควบคุมกลับมาได้เกือบทั้งหมด
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [ผู้ป่วย 6,153 รายจาก 21 การศึกษา]
  • [อัตราการกำเริบที่ 1 ปีหลังหยุดยา 37.9% และ 42 จาก 45 รายที่เริ่มยาซ้ำสามารถควบคุมอาการได้]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** การหยุดยาชีววัตถุต้องเฝ้าระวังการกำเริบในช่วง 6-12 เดือนแรกอย่างใกล้ชิด แต่ยังสามารถกลับมาเริ่มยาซ้ำได้หากอาการแย่ลง
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ทบทวนเทคนิคการพ่นยา (Inhaler Technique) ทุกครั้งก่อนปรับ Step ยา • ยากลุ่ม Biologics ต้องคัดกรอง Eosinophils/FeNO ตามเกณฑ์
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ยากลุ่ม Biologics มีราคาสูง ควรจำกัดเฉพาะเคส Severe Refractory ที่ลดการแอดมิดหรือลด Oral Steroid ได้ชัดเจน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43147152/)

#### 2. Efficacy of Tiotropium in Mild-To-Moderate COPD Patients with Impaired Ventilatory Efficiency: A Secondary Analysis of the Randomized, Placebo-Controlled Tie-COPD Study.
- **วารสาร & PMID:** International journal of chronic obstructive pulmonary disease • [PMID: 43141900](https://pubmed.ncbi.nlm.nih.gov/43141900/) • `👥 N=122 (RCT)` • `📊 Score 66/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13836314/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ไทโอโทรเปียมช่วยลดอัตราการกำเริบและรักษาการทำงานของปอดในผู้ป่วย COPD ระยะ mild-to-moderate ที่มีประสิทธิภาพการระบายอากาศบกพร่อง
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [กลุ่มตัวอย่าง N=122 ราย]
  • [อัตราการกำเริบรุนแรงลดลง (Risk Ratio 0.35, 95% CI 0.22-0.58) และ FEV1 สูงขึ้น 183 มล. ที่ 24 เดือน]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** พิจารณาใช้ Tiotropium เป็นยาหลักในผู้ป่วย COPD ที่มีสมรรถภาพการออกกำลังกายหรือการระบายอากาศบกพร่องเพื่อลด exacerbation
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ทบทวนเทคนิคการพ่นยา (Inhaler Technique) ทุกครั้งก่อนปรับ Step ยา • ยากลุ่ม Biologics ต้องคัดกรอง Eosinophils/FeNO ตามเกณฑ์
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ยากลุ่ม Biologics มีราคาสูง ควรจำกัดเฉพาะเคส Severe Refractory ที่ลดการแอดมิดหรือลด Oral Steroid ได้ชัดเจน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43141900/)

---

### 2. 🚭 เภสัชบำบัดช่วยเลิกบุหรี่ (Smoking Cessation / คลินิกฟ้าใส)

#### 1. Tobacco Cessation Interventions Delivered in Dental Settings; A Scoping Review.
- **วารสาร & PMID:** Tobacco use insights • [PMID: 43074956](https://pubmed.ncbi.nlm.nih.gov/43074956/) • `📋 Clinical Guideline / Consensus` • `📊 Score 57/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13790337/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🟢 มีในคลังยา รพ.เสิงสาง`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** คลินิกทันตกรรมเป็นจุดบริการเสริมที่ทำได้จริงในการช่วยเลิกบุหรี่ด้วยการให้คำปรึกษาและ NRT
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [คัดกรองจาก 1,203 งานวิจัย พบ 20 งานวิจัยตรงเกณฑ์]
  • [รูปแบบเด่นคือการให้คำปรึกษาแบบ 5As และแรงจูงใจร่วมกับการเข้าถึง NRT แต่ยังพบอุปสรรคด้านเวลาและต้นทุน]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** บูรณาการความร่วมมือกับคลินิกทันตกรรมในการคัดกรองและส่งต่อผู้ป่วยเพื่อเลิกบุหรี่เชิงรุกในชุมชน
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** คัดกรองประวัติโรคลมชัก (Seizure risk) ก่อนจ่าย Bupropion ในคลินิกฟ้าใส • ติดตามอาการนอนไม่หลับและน้ำหนักตัว
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** การช่วยให้ผู้ป่วยเลิกบุหรี่สำเร็จในคลินิกฟ้าใส ให้ผลตอบแทนทางเศรษฐศาสตร์สาธารณสุขสูงสุดในการลดโรคหัวใจและ COPD กำเริบ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43074956/)

#### 2. Efficacy and Safety of Pharmacotherapy for Smoking Cessation During Pregnancy: Systematic Review and Practice Recommendations.
- **วารสาร & PMID:** Healthcare (Basel, Switzerland) • [PMID: 43089249](https://pubmed.ncbi.nlm.nih.gov/43089249/) • `📚 12 Studies (SR/MA)` • `📊 Score 57/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13802886/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🔴 ยานอกบัญชี รพ. / ผู้ท้าชิงเข้า PTC`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ข้อมูลยาเลิกบุหรี่ในหญิงตั้งครรภ์ยังไม่ชัดเจนเรื่องประสิทธิภาพ แต่มั่นใจได้ระดับหนึ่งเรื่องความปลอดภัยของทารก
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [12 การศึกษา รวมผู้ป่วยตั้งครรภ์ 5,083 ราย]
  • [NRT ช่วยเพิ่มระยะตั้งครรภ์และน้ำหนักแรกเกิดเล็กน้อยโดยไม่พบอันตรายร้ายแรงต่อทารก]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** เน้นการให้คำปรึกษาพฤติกรรมบำบัดเป็นอันดับแรก และพิจารณา NRT เป็นทางเลือกเสริมอย่างระมัดระวังในหญิงตั้งครรภ์
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** คัดกรองประวัติโรคลมชัก (Seizure risk) ก่อนจ่าย Bupropion ในคลินิกฟ้าใส • ติดตามอาการนอนไม่หลับและน้ำหนักตัว
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** การช่วยให้ผู้ป่วยเลิกบุหรี่สำเร็จในคลินิกฟ้าใส ให้ผลตอบแทนทางเศรษฐศาสตร์สาธารณสุขสูงสุดในการลดโรคหัวใจและ COPD กำเริบ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43089249/)

---

### 3. 🧠 เภสัชบำบัดโรคจิตเภทและยาจิตเวช (Schizophrenia & Psychopharmacology Clinic)

#### 1. Effects of physical activity on symptoms and cognitive function in patients with schizophrenia: A systematic review and dose-response meta-analysis of randomised clinical trials.
- **วารสาร & PMID:** Psychiatry research • [PMID: 43103119](https://pubmed.ncbi.nlm.nih.gov/43103119/) • `📚 SR/MA • 👥 N=1,492` • `📊 Score 62/100`
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** การออกกำลังกายช่วยพัฒนาอาการทางจิตและฟังก์ชันการรับรู้ในผู้ป่วยโรคจิตเภท โดยเฉพาะโยคะที่ให้ผลดีเด่นชัด
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [29 การศึกษา รวมผู้ป่วย 1,492 ราย]
  • [คะแนน PANSS รวมลดลงอย่างมีนัยสำคัญ (MD -7.06, P < 0.05) และช่วยพัฒนาการทำงานของสมอง (SMD 0.62)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** สนับสนุนโปรแกรมออกกำลังกายและโยคะเสริมการรักษาด้วยยาต้านโรคจิตเพื่อคุณภาพชีวิตที่ดีขึ้นของผู้ป่วย
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** Psych Safety Guard: ติดตาม ANC/WBC ในผู้ใช้ Clozapine (เสี่ยง Agranulocytosis) • เฝ้าระวัง QTc prolongation, EPS/TD และ Metabolic syndrome
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ลดต้นทุน Re-admission จิตเวช: การคุม Adherence หรือใช้ยาฉีด LAI ในกลุ่มขาดยาซ้ำ ช่วยลดค่าใช้จ่ายแอดมิดฉุกเฉินและการส่งต่อ รพ.จิตเวชชัดเจน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43103119/)

#### 2. Cost-utility study of cognitive-behavioural management of auditory hallucinations in schizophrenia: a study protocol.
- **วารสาร & PMID:** BMC psychiatry • [PMID: 43086713](https://pubmed.ncbi.nlm.nih.gov/43086713/) • `👥 N=240 (RCT)` • `📊 Score 61/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13799189/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** การศึกษาความคุ้มค่าและประสิทธิผลของ CBT เฉพาะทางในการจัดการอาการประสาทหลอนทางการได้ยินในผู้ป่วยจิตเภท
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [กลุ่มตัวอย่าง N=240 ราย ในรูปแบบ RCT]
  • [วัดผลลัพธ์หลักด้วยอัตราส่วนต้นทุนต่ออรรถประโยชน์ (ICER) และ QALYs ที่ 12 เดือน]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ผลักดันการใช้จิตบำบัด CBT ควบคู่กับการใช้ยาเพื่อลดภาระอาการหลอนและเพิ่มความคุ้มค่าในการรักษาผู้ป่วยจิตเภท
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** Psych Safety Guard: ติดตาม ANC/WBC ในผู้ใช้ Clozapine (เสี่ยง Agranulocytosis) • เฝ้าระวัง QTc prolongation, EPS/TD และ Metabolic syndrome
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ลดต้นทุน Re-admission จิตเวช: การคุม Adherence หรือใช้ยาฉีด LAI ในกลุ่มขาดยาซ้ำ ช่วยลดค่าใช้จ่ายแอดมิดฉุกเฉินและการส่งต่อ รพ.จิตเวชชัดเจน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43086713/)

---

### 4. 🔥 งานวิจัยยาตัวท็อปหลากหลายโรค (Hot Drug Trials • Top Core Journals)

#### 1. Permissive Blood Pressure Targets in Pediatric Critical Care: The PRESSURE Randomized Clinical Trial.
- **วารสาร & PMID:** JAMA • [PMID: 42806496](https://pubmed.ncbi.nlm.nih.gov/42806496/) • `👥 N=957 (RCT)` • `🔥 Impact 79/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13621311/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** เป้าหมายความดันโลหิตแบบผ่อนปรน (Permissive MAP) ช่วยลดการใช้ยาหลอดเลือดลงได้มากโดยไม่เพิ่มอัตราเสียชีวิตในเด็กวิกฤต
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [ผู้ป่วยเด็กวิกฤต N=957 ราย]
  • [ลดขนาดยานอร์อีพิเนฟรินรวมลงได้ 37.5% และลดระยะเวลาพักรักษาใน PICU ได้อย่างมีนัยสำคัญ]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ใช้เกณฑ์ความดันโลหิตแบบผ่อนปรนในเด็กวิกฤตที่เหมาะสม เพื่อลดการรับยา vasopressor เกินจำเป็นและลดเวลาใน ICU
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ตรวจสอบเกณฑ์การปรับขนาดยาตาม eGFR/ตับ และคัดกรองอันตรกิริยาระหว่างยาก่อนประยุกต์ใช้ในผู้ป่วยนอก/ใน รพ.เสิงสาง
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประเมิน Cost-Effectiveness & 1-Yr Budget Impact เทียบกับยาที่มีในบัญชียาหลักแห่งชาติ รพ.เสิงสาง ก่อนเสนอเข้า PTC
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/42806496/)

#### 2. Giredestrant in the Treatment of ER-Positive, HER2-Negative Early Breast Cancer.
- **วารสาร & PMID:** The New England journal of medicine • [PMID: 43111415](https://pubmed.ncbi.nlm.nih.gov/43111415/) • `👥 N=2,084 (RCT)` • `🔥 Impact 77/100`
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ยา Giredestrant ชนิดกินลดความเสี่ยงการกลับเป็นซ้ำของมะเร็งเต้านมระยะเริ่มต้น ER-positive ได้ดีกว่าฮอร์โมนบำบัดมาตรฐาน
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [ผู้ป่วย N=2,084 ราย ในระยะที่ 3]
  • [ลดความเสี่ยงการกลับเป็นซ้ำหรือเสียชีวิตลง 30% (HR 0.70, 95% CI 0.57-0.87, P=0.001)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ติดตามข้อมูลการใช้ Giredestrant เป็นทางเลือกใหม่ในการรักษาเสริม (Adjuvant) มะเร็งเต้านม ER+ เพื่อประสิทธิภาพที่สูงขึ้น
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ตรวจสอบเกณฑ์การปรับขนาดยาตาม eGFR/ตับ และคัดกรองอันตรกิริยาระหว่างยาก่อนประยุกต์ใช้ในผู้ป่วยนอก/ใน รพ.เสิงสาง
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประเมิน Cost-Effectiveness & 1-Yr Budget Impact เทียบกับยาที่มีในบัญชียาหลักแห่งชาติ รพ.เสิงสาง ก่อนเสนอเข้า PTC
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43111415/)

#### 3. Effects of semaglutide on kidney disease in type 2 diabetes: a randomized placebo-controlled trial.
- **วารสาร & PMID:** Nature medicine • [PMID: 42823485](https://pubmed.ncbi.nlm.nih.gov/42823485/) • `👥 N=106 (RCT)` • `🔥 Impact 76/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13768187/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🔴 ยานอกบัญชี รพ. / ผู้ท้าชิงเข้า PTC`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** เซมากลูไทด์ช่วยป้องกันโรคไตเสื่อมในผู้ป่วยเบาหวานชนิดที่ 2 ผ่านการลดความต้านทานหลอดเลือดและการต้านพังผืดที่ไต
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [กลุ่มทดลอง N=106 ราย ติดตาม 52 สัปดาห์]
  • [ลดดัชนีความต้านทานหลอดเลือดแดงไต (Renal artery resistive index) และยับยั้งการเกิดพังผืดในเนื้อเยื่อไต]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** สนับสนุนการใช้ GLP-1 RA เช่น Semaglutide ในผู้ป่วยเบาหวานที่มีโรคไตเรื้อรังเพื่อชะลอความเสื่อมของไตในระยะยาว
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ตรวจสอบเกณฑ์การปรับขนาดยาตาม eGFR/ตับ และคัดกรองอันตรกิริยาระหว่างยาก่อนประยุกต์ใช้ในผู้ป่วยนอก/ใน รพ.เสิงสาง
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประเมิน Cost-Effectiveness & 1-Yr Budget Impact เทียบกับยาที่มีในบัญชียาหลักแห่งชาติ รพ.เสิงสาง ก่อนเสนอเข้า PTC
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/42823485/)

---

### 5. 💊 งานบริบาลเภสัชกรรมคลินิก & ความร่วมมือในการใช้ยา (Clinical Pharmacy & MTM)

#### 1. Check, Monitor, Control Hypertension in Older African American Adults (#Check, Monitor, Control): Protocol for a Randomized Clinical Trial.
- **วารสาร & PMID:** JMIR research protocols • [PMID: 43153677](https://pubmed.ncbi.nlm.nih.gov/43153677/) • `👥 N=480 (RCT)` • `📊 Score 69/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13847517/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** โครงการร่วมมือระหว่างเภสัชกรและอาสาสมัครสาธารณสุขในการควบคุมความดันโลหิตสูงในผู้สูงอายุผิวสี
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [กลุ่มเป้าหมายรวม N=480 ราย]
  • [ติดตามผลลัพธ์การคุมความดันโลหิตผ่านแอปพลิเคชันมือถือและการจัดการด้านยาตลอด 24 เดือน]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ประยุกต์ใช้โมเดลทีมสหวิชาชีพและ อสม. ร่วมกับเภสัชกรในการติดตามผู้ป่วยความดันโลหิตสูงที่ควบคุมยากในชุมชนเสิงสาง
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** เชื่อมข้อมูล Medication Reconciliation ตั้งแต่แรกรับถึงจำหน่าย (Discharge Counseling) พร้อมตรวจสอบ DRPs และ Adherence ซ้ำทุกนัด
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** บริการ MTM และ Med Rec โดยเภสัชกรช่วยลดมูลค่าค่ายาสูญเปล่าและลด 30-day Readmission สร้าง High ROI ให้ทีมสหวิชาชีพ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43153677/)

#### 2. Telehealth for hypertension: A network meta-analysis of randomised controlled trials.
- **วารสาร & PMID:** Journal of telemedicine and telecare • [PMID: 43096698](https://pubmed.ncbi.nlm.nih.gov/43096698/) • `📚 SR/NMA • 👥 N=11,644` • `📊 Score 65/100`
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** เทเลเฮลธ์ที่มีฟีเจอร์ครบเครื่องทั้งติดตาม แจ้งเตือน ระยะไกล และให้ความรู้ ช่วยคุมความดันโลหิตได้ดีที่สุด
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [40 งานวิจัย รวมผู้ป่วย N=11,644 ราย]
  • [โมเดลครบ 4 ฟีเจอร์ (TNRE) เพิ่มโอกาสคุมความดันได้สูงสุด (OR 2.97) และลด SBP ได้ 3.69 mmHg]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** พัฒนาระบบติดตามความดันโลหิตทางไกล (Telehealth) ของโรงพยาบาลให้มีระบบแจ้งเตือนและให้ความรู้ออนไลน์ครบวงจร
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** เชื่อมข้อมูล Medication Reconciliation ตั้งแต่แรกรับถึงจำหน่าย (Discharge Counseling) พร้อมตรวจสอบ DRPs และ Adherence ซ้ำทุกนัด
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** บริการ MTM และ Med Rec โดยเภสัชกรช่วยลดมูลค่าค่ายาสูญเปล่าและลด 30-day Readmission สร้าง High ROI ให้ทีมสหวิชาชีพ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43096698/)

---

### 6. ⚠️ ความปลอดภัยด้านยา, ADR, Drug Interactions & High-Alert Drugs

#### 1. Network Meta-Analysis of the Efficacy and Safety of Antithrombotic Therapy Following Bioprosthetic Aortic Valve Replacement.
- **วารสาร & PMID:** Journal of clinical medicine research • [PMID: 43178646](https://pubmed.ncbi.nlm.nih.gov/43178646/) • `📚 14 Studies (SR/NMA) • 👥 N=40,410` • `🔥 Impact 80/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13861053/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🔴 ยานอกบัญชี รพ. / ผู้ท้าชิงเข้า PTC`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** แอสไพรินแสดงความปลอดภัยและอัตราเสียชีวิตที่ดีกว่ายาวار์ฟารินในช่วง 90 วันแรกหลังผ่าตัดเปลี่ยนลิ้นหัวใจเอออร์ติกชีวภาพ
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [14 การศึกษา รวมผู้ป่วย N=40,410 ราย]
  • [Aspirin ลดอัตราเสียชีวิตทุกสาเหตุเมื่อเทียบกับ Warfarin (RR 0.53) และลดภาวะเลือดออก (RR 0.63)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** พิจารณาใช้ Aspirin เป็นยาต้านเกล็ดเลือดช่วง 90 วันแรกหลังผ่าตัด bAVR เพื่อลดความเสี่ยงเลือดออกและอัตราตายเทียบกับยาวาร์ฟาริน
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ประเมินค่าไต CrCl ก่อนจ่าย DOACs • กรณีใช้ Warfarin ให้คุม Target INR 2.0–3.0 และตรวจสอบ DDI กับยาฆ่าเชื้อ/สมุนไพร/จิตเวช
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** การคัดกรอง ADE/Bleeding ล่วงหน้าและเลือกยาปลอดภัยในกลุ่มเสี่ยงสูง ช่วยลดค่านอน รพ. จากภาวะแทรกซ้อนรุนแรงได้มหาศาล
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43178646/)

#### 2. Ibogaine and noribogaine in addiction medicine: a quantitative appraisal of human clinical evidence, safety and proposed minimum design standards for future ibogaine and noribogaine trials.
- **วารสาร & PMID:** European journal of clinical pharmacology • [PMID: 43142405](https://pubmed.ncbi.nlm.nih.gov/43142405/) • `📚 Meta-Analysis • 👥 N=30` • `🔥 Impact 78/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13840443/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ไอบูกาอินช่วยลดอาการถอนยาและโหยยาได้เร็ว แต่มีความเสี่ยงภาวะหัวใจเต้นผิดจังหวะรุนแรงและยังไม่มีข้อมูลความปลอดภัยระยะยาวที่ชัดเจน
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [รวบรวมหลักฐานมนุษย์ N=30 ราย]
  • [ผู้ป่วยครึ่งหนึ่งที่ได้รับการตรวจติดตามมีค่า QTcF เกิน 500 ms (50.0%)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** เฝ้าระวังอันตรายจากสารเสพติดทางเลือกและให้ความรู้ผู้ป่วยถึงความเสี่ยงต่อการเกิดภาวะหัวใจหยุดเต้นจากไอบูกาอิน
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ประเมินค่าไต CrCl ก่อนจ่าย DOACs • กรณีใช้ Warfarin ให้คุม Target INR 2.0–3.0 และตรวจสอบ DDI กับยาฆ่าเชื้อ/สมุนไพร/จิตเวช
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** การคัดกรอง ADE/Bleeding ล่วงหน้าและเลือกยาปลอดภัยในกลุ่มเสี่ยงสูง ช่วยลดค่านอน รพ. จากภาวะแทรกซ้อนรุนแรงได้มหาศาล
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43142405/)

---

### 7. 🛡️ การใช้ยาสมเหตุผล: จัดการยาปฏิชีวนะ & ลดยาไม่เหมาะสม (AMS & Deprescribing)

#### 1. Antimicrobial Stewardship and Adjunctive Antibiotics in Adults With Diabetes and Periodontitis: A Systematic Review and Meta-Analysis With Implications for Older Patients and One Health.
- **วารสาร & PMID:** Journal of clinical medicine research • [PMID: 43178971](https://pubmed.ncbi.nlm.nih.gov/43178971/) • `📚 12 Studies (SR/MA) • 👥 N=714` • `🔥 Impact 74/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13861056/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🟢 มีในคลังยา รพ.เสิงสาง`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** การให้ยาปฏิชีวนะเสริมในการรักษาปริทันต์ในผู้ป่วยเบาหวานไม่ช่วยลดระดับ HbA1c แต่เพิ่มความเสี่ยงผลข้างเคียง
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [12 การศึกษา รวมผู้ป่วย N=714 ราย]
  • [ผลข้างเคียงจาก amoxicillin-metronidazole สูงถึง 48% เทียบกับยาหลอก 22% (RR 2.17)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** หลีกเลี่ยงการจ่ายยาปฏิชีวนะเสริมแบบรูทีนในการรักษาโรคเหงือก/ปริทันต์ของผู้ป่วยเบาหวาน เพื่อคุมการใช้ยาต้านจุลชีพตามหลัก AMS
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ใช้ Short-Course AMS เฉพาะเคส Non-severe ที่อาการดีขึ้นครบ 48 ชม. • การหยุด BZD/PPI ในผู้สูงอายุต้องทำ Stepwise Tapering เสมอ
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประหยัดงบยาปฏิชีวนะ 40–50% ต่อคอร์ส ลดเชื้อดื้อยาแพง และลด Polypharmacy Waste ในคลินิกผู้สูงอายุ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43178971/)

#### 2. Postoperative Antibiotic Strategies Following Surgical Management of Diabetic Foot Osteomyelitis in Older Adults: A Systematic Review with Narrative Synthesis.
- **วารสาร & PMID:** La Clinica terapeutica • [PMID: 43170634](https://pubmed.ncbi.nlm.nih.gov/43170634/) • `📚 11 Studies (SR/MA) • 👥 N=1,290` • `📊 Score 67/100`
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ข้อมูลเบื้องต้นสนับสนุนการให้ยาปฏิชีวนะหลังผ่าตัดกระดูกอักเสบจากเท้าเบาหวานเป็นเวลา 3 สัปดาห์ แทนที่จะเป็น 6 สัปดาห์
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [11 การศึกษา รวมผู้ป่วย N=1,290 ราย]
  • [อัตราการสงบของโรคหลังให้ยา 3 สัปดาห์เทียบกับ 6 สัปดาห์ อยู่ที่ 84% ต่อ 73% (อยู่ในเกณฑ์ non-inferiority)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** พิจารณาลดระยะเวลาการให้ยาปฏิชีวนะหลังผ่าตัด DFO ให้สั้นลงเหลือ 3 สัปดาห์ในกรณีที่เหมาะสม เพื่อลดความเสี่ยงเชื้อดื้อยาและผลข้างเคียง
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ใช้ Short-Course AMS เฉพาะเคส Non-severe ที่อาการดีขึ้นครบ 48 ชม. • การหยุด BZD/PPI ในผู้สูงอายุต้องทำ Stepwise Tapering เสมอ
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประหยัดงบยาปฏิชีวนะ 40–50% ต่อคอร์ส ลดเชื้อดื้อยาแพง และลด Polypharmacy Waste ในคลินิกผู้สูงอายุ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43170634/)

---

**จัดทำโดย:** ภก.รัฐนนท์ แสงไทยทวีพร, เภสัชกรชำนาญการ  
*ประธานทีม Information Management (IM) โรงพยาบาลเสิงสาง*

<!-- SENTINEL_REPORT_END -->
