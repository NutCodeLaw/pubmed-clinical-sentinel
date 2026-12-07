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
**ประจำวันที่:** 2026-12-07 | **เวอร์ชันเครื่องยนต์:** `v3.0.0-HQ (Zero-Repeat PubMed & Dynamic Arena)`  
*กลุ่มงานเภสัชกรรมและทีมสารสนเทศทางการแพทย์ (IM Team) โรงพยาบาลเสิงสาง*

---

### 1. 🫁 เภสัชบำบัดโรคหอบหืดและปอดอุดกั้นเรื้อรัง (Asthma & COPD Clinic)

#### 1. Effectiveness and clinical characteristics of biologic switching in severe asthma patients with inadequate response to initial biologic therapy: a systematic review.
- **วารสาร & PMID:** BMC pulmonary medicine • [PMID: 43140101](https://pubmed.ncbi.nlm.nih.gov/43140101/) • `📚 1 Studies (SR/MA) • 👥 N=956` • `🔥 Impact 74/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13835972/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** การเปลี่ยนยา Biologic ตัวใหม่ในผู้ป่วยหอบหืดรุนแรงที่ดื้อยาเดิม ช่วยให้ผลลัพธ์ทางคลินิกดีขึ้น แต่ส่วนใหญ่ยังเป็นข้อมูลเชิงสังเกต
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 956 ราย จากการศึกษา 21 งานวิจัย]
  • [พบโรคร่วมทางเดินหายใจส่วนบนสูงถึง 53% สำหรับโรคจมูกอักเสบจากภูมิแพ้และไซนัสอักเสบเรื้อรัง]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ควรคัดกรองและรักษาโรคร่วม เช่น Chronic Rhinosinusitis ให้ดีก่อนตัดสินใจเปลี่ยนยา Biologic ตัวใหม่
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ทบทวนเทคนิคการพ่นยา (Inhaler Technique) ทุกครั้งก่อนปรับ Step ยา • ยากลุ่ม Biologics ต้องคัดกรอง Eosinophils/FeNO ตามเกณฑ์
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ยากลุ่ม Biologics มีราคาสูง ควรจำกัดเฉพาะเคส Severe Refractory ที่ลดการแอดมิดหรือลด Oral Steroid ได้ชัดเจน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43140101/)

#### 2. Biologic Therapies in Chronic Airway Diseases: Safety Evidence, Blind Spots, and Future Priorities.
- **วารสาร & PMID:** Drugs • [PMID: 43123494](https://pubmed.ncbi.nlm.nih.gov/43123494/) • `👥 Clinical Trial (RCT)` • `🔥 Impact 70/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13179240/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ภาพรวมความปลอดภัยของยา Biologic ในโรคทางเดินหายใจเรื้อรังน่าพอใจ แต่ยังขาดข้อมูลระยะยาวในผู้สูงอายุและโรคร่วม
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [รวบรวมหลักฐานจาก RCT, ลองเทอมเอกซ์เทนชัน และฐานข้อมูลความปลอดภัยระดับโลก]
  • [เน้นย้ำว่าการไม่พบสัญญาณอันตรายในระยะสั้น ไม่เท่ากับความปลอดภัยในระยะยาว]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** เฝ้าระวังอาการไม่พึงประสงค์ระยะยาวอย่างใกล้ชิดในผู้ป่วยโรคทางเดินหายใจเรื้อรังที่ได้รับยา Biologic
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ทบทวนเทคนิคการพ่นยา (Inhaler Technique) ทุกครั้งก่อนปรับ Step ยา • ยากลุ่ม Biologics ต้องคัดกรอง Eosinophils/FeNO ตามเกณฑ์
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ยากลุ่ม Biologics มีราคาสูง ควรจำกัดเฉพาะเคส Severe Refractory ที่ลดการแอดมิดหรือลด Oral Steroid ได้ชัดเจน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43123494/)

---

### 2. 🚭 เภสัชบำบัดช่วยเลิกบุหรี่ (Smoking Cessation / คลินิกฟ้าใส)

#### 1. Prospective associations between social cognitive theory constructs and use of evidence-based treatments among people who smoke in a cessation induction text message program.
- **วารสาร & PMID:** Annals of behavioral medicine : a publication of the Society of Behavioral Medicine • [PMID: 43109232](https://pubmed.ncbi.nlm.nih.gov/43109232/) • `👥 N=216 (RCT)` • `📊 Score 66/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13817465/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** โปรแกรมข้อความสั้นกระตุ้นแรงจูงใจและความมั่นใจ ช่วยเพิ่มการเข้าถึงการรักษาเลิกบุหรี่ได้อย่างมีนัยสำคัญ
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 216 ราย (ผู้สูบบุหรี่ที่ยังไม่พร้อมรักษา)]
  • [Outcome Expectations สัมพันธ์กับการใช้ EBTs (OR ≥ 1.37, 95% CI 1.03-1.82)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** นำระบบส่ง SMS เตือนใจและเสริมพลังใจมาประยุกต์ใช้กับคลินิกเลิกบุหรี่ของโรงพยาบาล
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** คัดกรองประวัติโรคลมชัก (Seizure risk) ก่อนจ่าย Bupropion ในคลินิกฟ้าใส • ติดตามอาการนอนไม่หลับและน้ำหนักตัว
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** การช่วยให้ผู้ป่วยเลิกบุหรี่สำเร็จในคลินิกฟ้าใส ให้ผลตอบแทนทางเศรษฐศาสตร์สาธารณสุขสูงสุดในการลดโรคหัวใจและ COPD กำเริบ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43109232/)

#### 2. The NICOTINURSE Trial: Protocol for a stepped-wedge trial to implement nurse-led smoking cessation support in a tertiary care hospital.
- **วารสาร & PMID:** Tobacco induced diseases • [PMID: 42997245](https://pubmed.ncbi.nlm.nih.gov/42997245/) • `👥 N=442 (RCT)` • `📊 Score 64/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13741280/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🟢 มีในคลังยา รพ.เสิงสาง`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** โครงการ NICOTINURSE วางแผนประเมินพยาบาลให้คำปรึกษาและสั่งจ่าย NRT ในผู้ป่วยในเพื่อเพิ่มอัตราการเลิกบุหรี่
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [กลุ่มตัวอย่างเป้าหมาย N = 442 ราย]
  • [ตั้งเป้าอัตราการงดสูบบุหรี่หลังจำหน่าย 1 เดือน เพิ่มจาก 15% เป็น 30%]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** สนับสนุนบทบาทพยาบาลตึกผู้ป่วยในในการคัดกรองและให้คำแนะนำเบื้องต้นเพื่อส่งต่อคลินิกเลิกบุหรี่
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** คัดกรองประวัติโรคลมชัก (Seizure risk) ก่อนจ่าย Bupropion ในคลินิกฟ้าใส • ติดตามอาการนอนไม่หลับและน้ำหนักตัว
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** การช่วยให้ผู้ป่วยเลิกบุหรี่สำเร็จในคลินิกฟ้าใส ให้ผลตอบแทนทางเศรษฐศาสตร์สาธารณสุขสูงสุดในการลดโรคหัวใจและ COPD กำเริบ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/42997245/)

---

### 3. 🧠 เภสัชบำบัดโรคจิตเภทและยาจิตเวช (Schizophrenia & Psychopharmacology Clinic)

#### 1. Mitochondrial Complex I in Schizophrenia.
- **วารสาร & PMID:** JAMA psychiatry • [PMID: 43123580](https://pubmed.ncbi.nlm.nih.gov/43123580/) • `👥 N=66 (RCT)` • `🔥 Impact 83/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13831355/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🟢 มีในคลังยา รพ.เสิงสาง`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ผู้ป่วยโรคจิตเภทพบความผิดปกติของ Mitochondrial complex I ในสมอง และการใช้ Methylene blue อาจช่วยปรับการทำงานของสมองได้
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 66 รายในการศึกษาทางคลินิก (PET scan)]
  • [ค่า VT ของสมองส่วนสีเทาในกลุ่มผู้ป่วยต่ำกว่ากลุ่มควบคุมอย่างมีนัยสำคัญ (P = .006)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ติดตามความก้าวหน้าทางเภสัชบำบัดของเป้าหมายใหม่ในสมองเพื่อการรักษาภาวะการรู้คิดบกพร่องในโรคจิตเภท
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** Psych Safety Guard: ติดตาม ANC/WBC ในผู้ใช้ Clozapine (เสี่ยง Agranulocytosis) • เฝ้าระวัง QTc prolongation, EPS/TD และ Metabolic syndrome
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ลดต้นทุน Re-admission จิตเวช: การคุม Adherence หรือใช้ยาฉีด LAI ในกลุ่มขาดยาซ้ำ ช่วยลดค่าใช้จ่ายแอดมิดฉุกเฉินและการส่งต่อ รพ.จิตเวชชัดเจน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43123580/)

#### 2. Antipsychotic Co-Initiation Versus Monotherapy Initiation for People with Acute/Exacerbated Schizophrenia Spectrum Disorders: A Systematic Review and Meta-analysis of Randomized Controlled Trials.
- **วารสาร & PMID:** CNS drugs • [PMID: 43097378](https://pubmed.ncbi.nlm.nih.gov/43097378/) • `📚 Systematic Review & Meta-Analysis` • `🔥 Impact 70/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9630158/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** การเริ่มยาต้านทางจิตเวชร่วมกัน (Co-initiation) ในผู้ป่วยจิตเภทกำเริบเฉียบพลัน ช่วยเร่งการตอบสนองต่อการรักษาโดยไม่เพิ่มผลข้างเคียง
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [การตอบสนองต่อการรักษาดีขึ้นอย่างมีนัยสำคัญ (RR = 1.28, 95% CI 1.11-1.48)]
  • [ไม่พบความแตกต่างของอาการไม่พึงประสงค์ร้ายแรงหรือการหยุดยา (RR = 0.97)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** พิจารณาใช้สูตรยาผสมในช่วงแรกของภาวะกำเريบเฉียบพลันภายใต้การดูแลของจิตแพทย์อย่างใกล้ชิด
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** Psych Safety Guard: ติดตาม ANC/WBC ในผู้ใช้ Clozapine (เสี่ยง Agranulocytosis) • เฝ้าระวัง QTc prolongation, EPS/TD และ Metabolic syndrome
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ลดต้นทุน Re-admission จิตเวช: การคุม Adherence หรือใช้ยาฉีด LAI ในกลุ่มขาดยาซ้ำ ช่วยลดค่าใช้จ่ายแอดมิดฉุกเฉินและการส่งต่อ รพ.จิตเวชชัดเจน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43097378/)

---

### 4. 🔥 งานวิจัยยาตัวท็อปหลากหลายโรค (Hot Drug Trials • Top Core Journals)

#### 1. Giredestrant plus Everolimus in Advanced Breast Cancer.
- **วารสาร & PMID:** The New England journal of medicine • [PMID: 42814929](https://pubmed.ncbi.nlm.nih.gov/42814929/) • `👥 N=373 (RCT)` • `🔥 Impact 79/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13674676/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** สูตรยากิน Giredestrant ร่วมกับ Everolimus เพิ่มระยะเวลาปลอดโรคในมะเร็งเต้านมขั้นลุกลามที่ดื้อต่อฮอร์โมนเดิม
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 373 ราย]
  • [PFS ในกลุ่มยีน ESR1 กลายพันธุ์ เพิ่มขึ้นเป็น 10.0 เดือนเทียบกับ 5.5 เดือน (HR = 0.38, P<0.001)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** เตรียมความพร้อมในการติดตามผลข้างเคียงจากยากลุ่ม mTOR inhibitor และตระหนักถึงการตรวจหาการกลายพันธุ์ของ ESR1
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ตรวจสอบเกณฑ์การปรับขนาดยาตาม eGFR/ตับ และคัดกรองอันตรกิริยาระหว่างยาก่อนประยุกต์ใช้ในผู้ป่วยนอก/ใน รพ.เสิงสาง
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประเมิน Cost-Effectiveness & 1-Yr Budget Impact เทียบกับยาที่มีในบัญชียาหลักแห่งชาติ รพ.เสิงสาง ก่อนเสนอเข้า PTC
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/42814929/)

#### 2. Efficacy and safety of efinopegdutide in adults with metabolic dysfunction-associated steatohepatitis and stage 2-3 fibrosis: a phase 2b, randomised, placebo-controlled study.
- **วารสาร & PMID:** Lancet (London, England) • [PMID: 43003105](https://pubmed.ncbi.nlm.nih.gov/43003105/) • `👥 N=1,704 (RCT)` • `🔥 Impact 77/100`
- **สถานะบัญชียา รพ.เสิงสาง:** `🔴 ยานอกบัญชี รพ. / ผู้ท้าชิงเข้า PTC`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ยาฉีด Efinopegdutide ขนาด 7 มก. สัปดาห์ละครั้ง ให้ความคุ้มค่าและความปลอดภัยสูงสุดในการรักษาโรคตับคั่งไขมัน MASH
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 1,704 ราย]
  • [การ 7 มก. ช่วยให้อาการตับอักเสบดีขึ้นโดยพังผืดไม่แย่ลง และลดพังผืดได้ดีกว่ายาหลอกอย่างมีนัยสำคัญ (p<0.0001)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ติดตามข้อมูลการใช้ GLP-1/glucagon co-agonist สำหรับแนวทางการรักษาโรคตับอักเสบจากไขมันคั่งในอนาคต
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ตรวจสอบเกณฑ์การปรับขนาดยาตาม eGFR/ตับ และคัดกรองอันตรกิริยาระหว่างยาก่อนประยุกต์ใช้ในผู้ป่วยนอก/ใน รพ.เสิงสาง
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประเมิน Cost-Effectiveness & 1-Yr Budget Impact เทียบกับยาที่มีในบัญชียาหลักแห่งชาติ รพ.เสิงสาง ก่อนเสนอเข้า PTC
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43003105/)

#### 3. Empirical tuberculosis treatment in infants living with HIV hospitalised with severe pneumonia in Africa (EMPIRICAL): a multicentre, randomised, open-label, 2 × 2 factorial, controlled superiority trial.
- **วารสาร & PMID:** Lancet (London, England) • [PMID: 43020097](https://pubmed.ncbi.nlm.nih.gov/43020097/) • `👥 N=563 (RCT)` • `🔥 Impact 76/100`
- **สถานะบัญชียา รพ.เสิงสาง:** `🟢 มีในคลังยา รพ.เสิงสาง`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** การให้ยาวัณโรคแบบ empiric ในทารกติดเชื้อ HIV ที่ป่วยด้วยปอดอักเสบรุนแรง ไม่ได้ช่วยลดอัตราการเสียชีวิตรวม
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 563 ราย]
  • [อัตราการเสียชีวิตที่ 12 เดือนไม่แตกต่างกันระหว่างกลุ่มที่ให้ยาวัณโรค empiric และกลุ่มมาตรฐาน (48% vs 43%, HR = 1.12)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ยึดหลักการวินิจฉัยวัณโรคตามมาตรฐานและส่งตรวจทางห้องปฏิบัติการอย่างรวดเร็วในทารกกลุ่มเสี่ยงสูง
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ตรวจสอบเกณฑ์การปรับขนาดยาตาม eGFR/ตับ และคัดกรองอันตรกิริยาระหว่างยาก่อนประยุกต์ใช้ในผู้ป่วยนอก/ใน รพ.เสิงสาง
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประเมิน Cost-Effectiveness & 1-Yr Budget Impact เทียบกับยาที่มีในบัญชียาหลักแห่งชาติ รพ.เสิงสาง ก่อนเสนอเข้า PTC
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43020097/)

---

### 5. 💊 งานบริบาลเภสัชกรรมคลินิก & ความร่วมมือในการใช้ยา (Clinical Pharmacy & MTM)

#### 1. Clinical Effects of Early Interventions Aimed at Reducing the Risk of Adverse Drug Events Among Hospitalized Older Adults: A Systematic Review and Meta-Analysis of Randomized Clinical Trials.
- **วารสาร & PMID:** Drugs & aging • [PMID: 43142387](https://pubmed.ncbi.nlm.nih.gov/43142387/) • `📚 3 Studies (SR/MA) • 👥 N=25,709` • `🔥 Impact 90/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10600043/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** การทบทวนและปรับยาอย่างรวดเร็วภายใน 72 ชั่วโมงแรกในผู้สูงอายุที่นอนโรงพยาบาล ช่วยลดอันตรายจากยาและลดการกลับมารับซ้ำ
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 25,709 ราย จาก 33 การศึกษา]
  • [ลดอันตรายจากยาขณะนอนโรงพยาบาล (RR 0.76) และลดการกลับมารักษาซ้ำใน 30 วัน (RR 0.91)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** เภสัชกรโรงพยาบาลเสิงสางควรเร่งทำ Medication Reconciliation และ Medication Review ให้เสร็จภายใน 24-72 ชม. แรกรับ
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** เชื่อมข้อมูล Medication Reconciliation ตั้งแต่แรกรับถึงจำหน่าย (Discharge Counseling) พร้อมตรวจสอบ DRPs และ Adherence ซ้ำทุกนัด
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** บริการ MTM และ Med Rec โดยเภสัชกรช่วยลดมูลค่าค่ายาสูญเปล่าและลด 30-day Readmission สร้าง High ROI ให้ทีมสหวิชาชีพ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43142387/)

#### 2. Burden of drug related problems among cancer patients in Ethiopia: A systematic review and meta-analysis study.
- **วารสาร & PMID:** Therapeutic advances in drug safety • [PMID: 43140916](https://pubmed.ncbi.nlm.nih.gov/43140916/) • `📚 8 Studies (SR/MA)` • `🔥 Impact 75/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13834394/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ปัญหาระี่ยวข้องกับยา (DRPs) พบได้สูงมากในผู้ป่วยมะเร็งในประเทศเอธิโอเปีย สะท้อนความท้าทายด้านความปลอดภัยทางยาในระบบสาธารณสุข
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 1,759 ราย จาก 8 การศึกษา]
  • [ความชุกรวมของ DRPs สูงถึง 58.4% (95% CI: 49.1-67.7)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** บูรณาการเภสัชกรคลินิกเข้าสู่ทีมดูแลผู้ป่วยมะเร็งเพื่อเฝ้าระวังและแก้ไขปัญหา DRPs อย่างเป็นระบบ
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** เชื่อมข้อมูล Medication Reconciliation ตั้งแต่แรกรับถึงจำหน่าย (Discharge Counseling) พร้อมตรวจสอบ DRPs และ Adherence ซ้ำทุกนัด
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** บริการ MTM และ Med Rec โดยเภสัชกรช่วยลดมูลค่าค่ายาสูญเปล่าและลด 30-day Readmission สร้าง High ROI ให้ทีมสหวิชาชีพ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43140916/)

---

### 6. ⚠️ ความปลอดภัยด้านยา, ADR, Drug Interactions & High-Alert Drugs

#### 1. Comparative efficacy and safety of direct oral anticoagulants in atrial fibrillation patients with prior cerebrovascular disease: a network meta-analysis.
- **วารสาร & PMID:** International journal of clinical pharmacy • [PMID: 43123258](https://pubmed.ncbi.nlm.nih.gov/43123258/) • `📚 9 Studies (SR/NMA) • 👥 N=19,924` • `🔥 Impact 80/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13830407/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🔴 ยานอกบัญชี รพ. / ผู้ท้าชิงเข้า PTC`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ผลเปรียบเทียบ DOACs ในผู้ป่วยหัวใจพลิ้ว (AF) ที่มีประวัติโรคหลอดเลือดสมอง ไม่พบความแตกต่างชัดเจนเหนือกว่ายาวาร์ฟาริน
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 19,924 ราย จาก 9 การศึกษา]
  • [ช่วงความเชื่อมั่นกว้างและครอบคลุมเลข 1 ทุกกลุ่มผลลัพธ์ (ความแน่นอนของหลักฐานอยู่ในระดับต่ำ)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** การเลือกใช้ DOACs ในผู้ป่วยโรคหลอดเลือดสมองเดิมควรพิจารณาจากปัจจัยเฉพาะตัวของผู้ป่วยและข้อจำกัดด้านค่าใช้จ่าย
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ประเมินค่าไต CrCl ก่อนจ่าย DOACs • กรณีใช้ Warfarin ให้คุม Target INR 2.0–3.0 และตรวจสอบ DDI กับยาฆ่าเชื้อ/สมุนไพร/จิตเวช
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** การคัดกรอง ADE/Bleeding ล่วงหน้าและเลือกยาปลอดภัยในกลุ่มเสี่ยงสูง ช่วยลดค่านอน รพ. จากภาวะแทรกซ้อนรุนแรงได้มหาศาล
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43123258/)

#### 2. Anticoagulation therapy with DOACs in sickle cell disease: a systematic review and meta-analysis.
- **วารสาร & PMID:** Thrombosis journal • [PMID: 43108068](https://pubmed.ncbi.nlm.nih.gov/43108068/) • `📚 5 Studies (SR/MA) • 👥 N=312` • `🔥 Impact 74/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13818189/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🟢 มีในคลังยา รพ.เสิงสาง`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** การใช้ยาต้านการแข็งตัวของเลือดกลุ่ม DOACs ในผู้ป่วยโรคเคียวเซลล์ (SCD) ปลอดภัยกว่าและลดความเสี่ยงเลือดออกรุนแรงกว่าวาร์ฟาริน
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 312 ราย จาก 5 การศึกษา]
  • [ลดความเสี่ยงการเกิด Major bleeding เมื่อเทียบกับวาร์ฟารินอย่างมีนัยสำคัญ (OR = 0.24, p = 0.02)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** พิจารณา DOACs เป็นทางเลือกที่ปลอดภัยกว่าวาร์ฟารินในการจัดการภาวะลิ่มเลือดอุดตันในผู้ป่วย SCD
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ประเมินค่าไต CrCl ก่อนจ่าย DOACs • กรณีใช้ Warfarin ให้คุม Target INR 2.0–3.0 และตรวจสอบ DDI กับยาฆ่าเชื้อ/สมุนไพร/จิตเวช
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** การคัดกรอง ADE/Bleeding ล่วงหน้าและเลือกยาปลอดภัยในกลุ่มเสี่ยงสูง ช่วยลดค่านอน รพ. จากภาวะแทรกซ้อนรุนแรงได้มหาศาล
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43108068/)

---

### 7. 🛡️ การใช้ยาสมเหตุผล: จัดการยาปฏิชีวนะ & ลดยาไม่เหมาะสม (AMS & Deprescribing)

#### 1. Anticholinergic and benzodiazepine use in dementia: a systematic review with meta-analysis of anticholinergic burden and all-cause mortality.
- **วารสาร & PMID:** Frontiers in psychiatry • [PMID: 43122170](https://pubmed.ncbi.nlm.nih.gov/43122170/) • `📚 8 Studies (SR/MA) • 👥 N=86,056` • `🔥 Impact 80/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13822060/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** การใช้ยาต้านโคลิเนอร์จิก (ACMs) และยานอนหลับกลุ่มเบนโซไดอาซีพีนในผู้ป่วยสมองเสื่อม สัมพันธ์กับอัตราการเสียชีวิตที่สูงขึ้น
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 86,056 ราย จาก 4 การศึกษาที่นำมาวิเคราะห์รวม]
  • [pooled HR สำหรับการเสียชีวิตทุกสาเหตุเท่ากับ 1.16 (95% CI 1.07-1.26)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** เน้นย้ำการทบทวนยาและทำ Deprescribing ยาต้านโคลิเนอร์จิกและเบนโซไดอาซีพีนในผู้ป่วยสมองเสื่อมทุกราย
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ใช้ Short-Course AMS เฉพาะเคส Non-severe ที่อาการดีขึ้นครบ 48 ชม. • การหยุด BZD/PPI ในผู้สูงอายุต้องทำ Stepwise Tapering เสมอ
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประหยัดงบยาปฏิชีวนะ 40–50% ต่อคอร์ส ลดเชื้อดื้อยาแพง และลด Polypharmacy Waste ในคลินิกผู้สูงอายุ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43122170/)

#### 2. Single-dose or short-course vs. extended antibiotic prophylaxis for ureteroscopy and retrograde intrarenal surgery: a systematic review and meta-analysis.
- **วารสาร & PMID:** Frontiers in medicine • [PMID: 43115392](https://pubmed.ncbi.nlm.nih.gov/43115392/) • `📚 14 Studies (SR/MA) • 👥 N=2,202` • `🔥 Impact 77/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13817144/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** การให้ยาปฏิชีวนะเชิงป้องกันขนาดเดี่ยวหรือระยะสั้น (<=24 ชม.) ในการผ่าตัดส่องกล้องทางเดินปัสสาวะ ยังไม่พบข้อแตกต่างชัดเจนกับกลุ่มที่ให้นานกว่า 24 ชม.
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 2,202 ราย จาก 14 การศึกษา]
  • [การศึกษาแบบ RCT (420 ราย) ให้ค่า RR 1.01 (95% CI 0.66-1.56) หลักฐานมีความแน่นอนต่ำมาก]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** สนับสนุนการใช้ยาปฏิชีวนะป้องกันระยะสั้นตามแนวทางปฏิบัติ เพื่อป้องกันการดื้อยาโดยไม่จำเป็น
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ใช้ Short-Course AMS เฉพาะเคส Non-severe ที่อาการดีขึ้นครบ 48 ชม. • การหยุด BZD/PPI ในผู้สูงอายุต้องทำ Stepwise Tapering เสมอ
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประหยัดงบยาปฏิชีวนะ 40–50% ต่อคอร์ส ลดเชื้อดื้อยาแพง และลด Polypharmacy Waste ในคลินิกผู้สูงอายุ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43115392/)

---

**จัดทำโดย:** ภก.รัฐนนท์ แสงไทยทวีพร, เภสัชกรชำนาญการ  
*ประธานทีม Information Management (IM) โรงพยาบาลเสิงสาง*

<!-- SENTINEL_REPORT_END -->
