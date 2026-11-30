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
**ประจำวันที่:** 2026-11-30 | **เวอร์ชันเครื่องยนต์:** `v3.0.0-HQ (Zero-Repeat PubMed & Dynamic Arena)`  
*กลุ่มงานเภสัชกรรมและทีมสารสนเทศทางการแพทย์ (IM Team) โรงพยาบาลเสิงสาง*

---

### 1. 🫁 เภสัชบำบัดโรคหอบหืดและปอดอุดกั้นเรื้อรัง (Asthma & COPD Clinic)

#### 1. Biologics for moderate-to-severe eosinophilic asthma in children: a network meta-analysis.
- **วารสาร & PMID:** American journal of translational research • [PMID: 43068078](https://pubmed.ncbi.nlm.nih.gov/43068078/) • `📚 13 Studies (SR/NMA) • 👥 N=3,269` • `🔥 Impact 77/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13788454/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🔴 ยานอกบัญชี รพ. / ผู้ท้าชิงเข้า PTC`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ยาชีววัตถุในเด็กหอบหืดรุนแรง: Dupilumab ลดอาการกำเริบได้ดีที่สุด ส่วน Omalizumab เด่นเรื่องสมรรถภาพปอดและความปลอดภัย
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 3,269 (13 RCTs)]
  • [Dupilumab ลด Exacerbation ดีกว่า Placebo (RR 0.34) และ Omalizumab (RR 0.58)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** พิจารณาเลือกใช้ Omalizumab เป็นลำดับต้นๆ ในเด็กหอบหืด eosinophilic ที่ต้องการความปลอดภัยสูงและปรับ FEV1
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ทบทวนเทคนิคการพ่นยา (Inhaler Technique) ทุกครั้งก่อนปรับ Step ยา • ยากลุ่ม Biologics ต้องคัดกรอง Eosinophils/FeNO ตามเกณฑ์
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ยากลุ่ม Biologics มีราคาสูง ควรจำกัดเฉพาะเคส Severe Refractory ที่ลดการแอดมิดหรือลด Oral Steroid ได้ชัดเจน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43068078/)

#### 2. Effectiveness of Single-Inhaler Triple Therapy in Chronic Obstructive Pulmonary Disease: A Systematic Review and Meta-Analysis of Real-World Studies.
- **วารสาร & PMID:** Respirology (Carlton, Vic.) • [PMID: 43078087](https://pubmed.ncbi.nlm.nih.gov/43078087/) • `📚 21 Studies (SR/MA) • 👥 N=13,494` • `🔥 Impact 70/100`
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ยาพ่นเดี่ยว 3 ประสาน (SITT) ในผู้ป่วย COPD ช่วยเพิ่มการทำงานของปอดและลดอัตรากำเริบรุนแรงได้จริงในสถานการณ์จริง
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 13,494 (21 observational studies)]
  • [Severe exacerbations ลดลง 55% (IRR 0.45), FEV1 เพิ่มขึ้น 0.16 ลิตรที่ 12 เดือน]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** สนับสนุนการใช้ยาพ่น SITT ในผู้ป่วย COPD ที่ยังมีอาการหรือหอบกำเริบซ้ำ เพื่อเพิ่มความร่วมมือในการใช้ยา (Adherence)
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ทบทวนเทคนิคการพ่นยา (Inhaler Technique) ทุกครั้งก่อนปรับ Step ยา • ยากลุ่ม Biologics ต้องคัดกรอง Eosinophils/FeNO ตามเกณฑ์
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ยากลุ่ม Biologics มีราคาสูง ควรจำกัดเฉพาะเคส Severe Refractory ที่ลดการแอดมิดหรือลด Oral Steroid ได้ชัดเจน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43078087/)

---

### 2. 🚭 เภสัชบำบัดช่วยเลิกบุหรี่ (Smoking Cessation / คลินิกฟ้าใส)

#### 1. Extended Intervention for Tobacco Use (EXIT) for people experiencing homelessness: study protocol for a randomized controlled trial.
- **วารสาร & PMID:** Addiction science & clinical practice • [PMID: 43104575](https://pubmed.ncbi.nlm.nih.gov/43104575/) • `👥 N=150 (RCT)` • `🔥 Impact 76/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13813658/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🟢 มีในคลังยา รพ.เสิงสาง`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** โครงการ EXIT จับมือเภสัชกรชุมชนให้ NRT ควบคู่โค้ชทางโทรศัพท์ ลุยช่วยผู้ไร้บ้านเลิกบุหรี่
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 150 (Randomized Controlled Trial)]
  • [เปรียบเทียบ EXIT (NRT 6 เดือน + Coaching 14 ครั้ง) กับกลุ่มรับ NRT และ 5As เดี่ยวๆ]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** นำแนวทางให้คำปรึกษาแบบ 5As และการติดตามต่อเนื่องระยะยาวมาปรับใช้กับผู้ป่วยกลุ่มเปราะบางที่ติดบุหรี่ในชุมชน
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** คัดกรองประวัติโรคลมชัก (Seizure risk) ก่อนจ่าย Bupropion ในคลินิกฟ้าใส • ติดตามอาการนอนไม่หลับและน้ำหนักตัว
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** การช่วยให้ผู้ป่วยเลิกบุหรี่สำเร็จในคลินิกฟ้าใส ให้ผลตอบแทนทางเศรษฐศาสตร์สาธารณสุขสูงสุดในการลดโรคหัวใจและ COPD กำเริบ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43104575/)

#### 2. Financial Incentives for Smoking Cessation in a Homeless Health Care Setting: A Randomized Controlled Trial.
- **วารสาร & PMID:** Nicotine & tobacco research : official journal of the Society for Research on Nicotine and Tobacco • [PMID: 43084434](https://pubmed.ncbi.nlm.nih.gov/43084434/) • `👥 N=137 (RCT)` • `📊 Score 66/100`
- **สถานะบัญชียา รพ.เสิงสาง:** `🔴 ยานอกบัญชี รพ. / ผู้ท้าชิงเข้า PTC`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** การให้สิ่งจูงใจทางการเงินแก่คนไร้บ้านเพื่อเลิกบุหรี่ ยังไม่พบความแตกต่างอย่างมีนัยสำคัญในการงดสูบระยะยาว
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 137 (RCT)]
  • [7-day PPA ที่ 12 สัปดาห์ (Control 4.4% vs. Incentive 5.8%, p=0.71)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ตระหนักว่าการเลิกบุหรี่ในกลุ่มเปราะบางมีความท้าทายสูง ต้องผสมผสานการสนับสนุนด้านพฤติกรรมอย่างใกล้ชิดควบคู่ Pharmacotherapy
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** คัดกรองประวัติโรคลมชัก (Seizure risk) ก่อนจ่าย Bupropion ในคลินิกฟ้าใส • ติดตามอาการนอนไม่หลับและน้ำหนักตัว
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** การช่วยให้ผู้ป่วยเลิกบุหรี่สำเร็จในคลินิกฟ้าใส ให้ผลตอบแทนทางเศรษฐศาสตร์สาธารณสุขสูงสุดในการลดโรคหัวใจและ COPD กำเริบ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43084434/)

---

### 3. 🧠 เภสัชบำบัดโรคจิตเภทและยาจิตเวช (Schizophrenia & Psychopharmacology Clinic)

#### 1. Antipsychotic Co-Initiation Versus Monotherapy Initiation for People with Acute/Exacerbated Schizophrenia Spectrum Disorders: A Systematic Review and Meta-analysis of Randomized Controlled Trials.
- **วารสาร & PMID:** CNS drugs • [PMID: 43097378](https://pubmed.ncbi.nlm.nih.gov/43097378/) • `📚 Systematic Review & Meta-Analysis` • `🔥 Impact 75/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9630158/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** การเริ่มยาต้านโรคจิตร่วมกัน 2 ตัว (Co-initiation) ในผู้ป่วยจิตเภทกำเริบ ช่วยเร่งการตอบสนองได้เร็วขึ้นโดยไม่เพิ่มผลข้างเคียงระยะสั้น
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [Moderate certainty evidence]
  • [Treatment response ดีขึ้น (RR = 1.28, 95% CI 1.11-1.48) โดยไม่เพิ่ม ADR หรือการหยุดยา]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** พิจารณาใช้ยาต้านโรคจิตร่วมกันเฉพาะกรณีผู้ป่วยจิตเภทกำเริบรุนแรงที่ต้องการผลเร่งด่วน ภายใต้การติดตามผลข้างเคียงอย่างใกล้ชิด
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** Psych Safety Guard: ติดตาม ANC/WBC ในผู้ใช้ Clozapine (เสี่ยง Agranulocytosis) • เฝ้าระวัง QTc prolongation, EPS/TD และ Metabolic syndrome
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ลดต้นทุน Re-admission จิตเวช: การคุม Adherence หรือใช้ยาฉีด LAI ในกลุ่มขาดยาซ้ำ ช่วยลดค่าใช้จ่ายแอดมิดฉุกเฉินและการส่งต่อ รพ.จิตเวชชัดเจน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43097378/)

#### 2. Clozapine Intoxication: What Can We Learn from Case Reports? A Systematic Review.
- **วารสาร & PMID:** Drugs - real world outcomes • [PMID: 43084151](https://pubmed.ncbi.nlm.nih.gov/43084151/) • `📚 7 Studies (SR/MA)` • `🔥 Impact 72/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5509641/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🟢 มีในคลังยา รพ.เสิงสาง`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** พิษจากยาClozapineอันตรายถึงชีวิต! พบเข้ารับการรักษาใน ICU สูงถึง 34% ส่วนใหญ่เกิดจากจงใจเกินขนาดและการติดเชื้อ
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [100 case reports จาก 87 การศึกษา]
  • [34% ต้องเข้า ICU, เสียชีวิต 2 ราย, สาเหตุหลักจากการตั้งใจเกินขนาด (35%) และการติดเชื้อ/อักเสบ (22%)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** เฝ้าระวัง Drug Interaction และระดับยา Clozapine ในผู้ป่วยที่มีการติดเชื้อ สูบบุหรี่ลดลง หรือได้รับยาอื่นร่วมด้วยเพื่อป้องกันพิษ
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** Psych Safety Guard: ติดตาม ANC/WBC ในผู้ใช้ Clozapine (เสี่ยง Agranulocytosis) • เฝ้าระวัง QTc prolongation, EPS/TD และ Metabolic syndrome
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ลดต้นทุน Re-admission จิตเวช: การคุม Adherence หรือใช้ยาฉีด LAI ในกลุ่มขาดยาซ้ำ ช่วยลดค่าใช้จ่ายแอดมิดฉุกเฉินและการส่งต่อ รพ.จิตเวชชัดเจน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43084151/)

---

### 4. 🔥 งานวิจัยยาตัวท็อปหลากหลายโรค (Hot Drug Trials • Top Core Journals)

#### 1. Blood-Pressure-Lowering Treatment across the Cardiovascular Risk Spectrum.
- **วารสาร & PMID:** The New England journal of medicine • [PMID: 43084787](https://pubmed.ncbi.nlm.nih.gov/43084787/) • `📚 51 Studies (SR) • 👥 N=357,440` • `🔥 Impact 90/100`
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ยาลดความดันโลหิตช่วยลดความเสี่ยงโรคหัวใจและหลอดเลือดได้ทุกระดับความเสี่ยง แม้ความเสี่ยง 5 ปีจะต่ำกว่า 4%
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 357,440 (51 trials)]
  • [Hazard ratio 0.90 ต่อการลด SBP 5 mmHg, ลดเหตุการณ์หัวใจและหลอดเลือดได้สม่ำเสมอทุกกลุ่มเสี่ยง]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ส่งเสริมการควบคุมความดันโลหิตให้ได้ตามเป้าหมายในผู้ป่วยทุกกลุ่มความเสี่ยงเพื่อป้องกัน CV events ระยะยาว
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ตรวจสอบเกณฑ์การปรับขนาดยาตาม eGFR/ตับ และคัดกรองอันตรกิริยาระหว่างยาก่อนประยุกต์ใช้ในผู้ป่วยนอก/ใน รพ.เสิงสาง
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประเมิน Cost-Effectiveness & 1-Yr Budget Impact เทียบกับยาที่มีในบัญชียาหลักแห่งชาติ รพ.เสิงสาง ก่อนเสนอเข้า PTC
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43084787/)

#### 2. Effect of intensive blood pressure control on cognitive outcomes and brain structures in adults with type 2 diabetes: prespecified analysis of secondary outcomes of BPROAD randomised controlled trial.
- **วารสาร & PMID:** BMJ (Clinical research ed.) • [PMID: 43020520](https://pubmed.ncbi.nlm.nih.gov/43020520/) • `👥 N=6,219 (RCT)` • `🔥 Impact 80/100`
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** คุมความดันโลหิตเข้มงวด (SBP <120) ในผู้ป่วยเบาหวานชนิดที่ 2 ไม่ลดอุบัติการณ์ภาวะสมองเสื่อมรวม แต่ช่วยลดการเพิ่มขึ้นของรอยโรคในเนื้อขาวสมอง
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 6,219 (RCT)]
  • [Primary outcome ไม่ต่างกัน (HR 0.96, p=0.38), แต่ white matter lesion volume ลดลงอย่างมีนัยสำคัญ (p=0.01)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** พิจารณาปรับเป้าหมายความดันโลหิตแบบเฉพาะบุคคล โดยคำนึงถึงประโยชน์ต่อโครงสร้างสมองในผู้ป่วยเบาหวาน
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ตรวจสอบเกณฑ์การปรับขนาดยาตาม eGFR/ตับ และคัดกรองอันตรกิริยาระหว่างยาก่อนประยุกต์ใช้ในผู้ป่วยนอก/ใน รพ.เสิงสาง
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประเมิน Cost-Effectiveness & 1-Yr Budget Impact เทียบกับยาที่มีในบัญชียาหลักแห่งชาติ รพ.เสิงสาง ก่อนเสนอเข้า PTC
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43020520/)

#### 3. A live biotherapeutic product for adult allogeneic hematopoietic cell transplantation recipients: a partially randomized, placebo-controlled phase 1b trial.
- **วารสาร & PMID:** Nature medicine • [PMID: 42977758](https://pubmed.ncbi.nlm.nih.gov/42977758/) • `👥 N=45 (RCT)` • `🔥 Impact 78/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13768160/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ผลิตภัณฑ์จุลินทรีย์มีชีวิต (SER-155) ช่วยลดความเสี่ยงภาวะติดเชื้อในกระแสเลือดหลังปลูกถ่ายเซลล์ต้นกำเนิดเม็ดเลือดได้อย่างมีนัยสำคัญ
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 45 (Phase 1b RCT)]
  • [BSI incidence 10.0% vs. 43% ในกลุ่มยาหลอก (RR reduction 77%, p=0.0423)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ติดตามความก้าวหน้าของ Live Biotherapeutic Products ในการป้องกันการติดเชื้อในผู้ป่วยภูมิคุ้มกันบกพร่องรุนแรง
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ตรวจสอบเกณฑ์การปรับขนาดยาตาม eGFR/ตับ และคัดกรองอันตรกิริยาระหว่างยาก่อนประยุกต์ใช้ในผู้ป่วยนอก/ใน รพ.เสิงสาง
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประเมิน Cost-Effectiveness & 1-Yr Budget Impact เทียบกับยาที่มีในบัญชียาหลักแห่งชาติ รพ.เสิงสาง ก่อนเสนอเข้า PTC
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/42977758/)

---

### 5. 💊 งานบริบาลเภสัชกรรมคลินิก & ความร่วมมือในการใช้ยา (Clinical Pharmacy & MTM)

#### 1. Educational Content and Delivery Strategies in Heart Failure Self Care Interventions: A Systematic Review of Randomized Controlled Trials.
- **วารสาร & PMID:** Patient preference and adherence • [PMID: 43105197](https://pubmed.ncbi.nlm.nih.gov/43105197/) • `📚 9 Studies (SR) • 👥 N=5,026` • `🔥 Impact 77/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13812813/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** โปรแกรมดูแลตนเองในผู้ป่วยหัวใจล้มเหลวยังคงเน้นเรื่องอาการ ยา อาหาร และวิถีชีวิต โดยพยาบาลเป็นแกนหลัก
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 5,026 (29 RCTs จาก 15 ประเทศ)]
  • [8 โครงสร้างการศึกษาหลักครอบคลุมการติดตามอาการ การใช้ยา และการปรับเปลี่ยนพฤติกรรม]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** บูรณาการการให้คำปรึกษาเรื่องการใช้ยา อาหารโซเดียมต่ำ และการสังเกตอาการเตือนภัย ให้เป็นมาตรฐานในคลินิก Heart Failure ของโรงพยาบาล
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** เชื่อมข้อมูล Medication Reconciliation ตั้งแต่แรกรับถึงจำหน่าย (Discharge Counseling) พร้อมตรวจสอบ DRPs และ Adherence ซ้ำทุกนัด
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** บริการ MTM และ Med Rec โดยเภสัชกรช่วยลดมูลค่าค่ายาสูญเปล่าและลด 30-day Readmission สร้าง High ROI ให้ทีมสหวิชาชีพ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43105197/)

#### 2. Postdiagnostic support programme for people newly diagnosed with early-stage dementia: a randomised controlled trial.
- **วารสาร & PMID:** Age and ageing • [PMID: 43068457](https://pubmed.ncbi.nlm.nih.gov/43068457/) • `👥 N=240 (RCT)` • `🔥 Impact 76/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13789307/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** โปรแกรมสนับสนุนหลังวินิจฉัยสำหรับผู้ป่วยสมองเสื่อมระยะเริ่มแรก ช่วยเพิ่มกิจกรรมทางกายและความร่วมมือในการใช้ยาอย่างชัดเจน
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 240 (RCT)]
  • [PASE score ดีขึ้น (DiD = 16.4, p=0.039) และ Medication adherence ดีขึ้น (DiD = 0.27, p=0.031) ที่ 12 สัปดาห์]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** สร้างเครือข่ายสหวิชาชีพให้คำแนะนำและติดตามผู้ป่วยสมองเสื่อมระยะแรกอย่างเป็นระบบ เพื่อหนุนเสริมการกินยาและการเคลื่อนไหว
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** เชื่อมข้อมูล Medication Reconciliation ตั้งแต่แรกรับถึงจำหน่าย (Discharge Counseling) พร้อมตรวจสอบ DRPs และ Adherence ซ้ำทุกนัด
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** บริการ MTM และ Med Rec โดยเภสัชกรช่วยลดมูลค่าค่ายาสูญเปล่าและลด 30-day Readmission สร้าง High ROI ให้ทีมสหวิชาชีพ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43068457/)

---

### 6. ⚠️ ความปลอดภัยด้านยา, ADR, Drug Interactions & High-Alert Drugs

#### 1. Comparative Adverse-Event Risk in Placebo-Controlled Phase I Trials: A Systematic Review and Meta-Analysis in Healthy Korean Participants.
- **วารสาร & PMID:** Pharmaceuticals (Basel, Switzerland) • [PMID: 43093374](https://pubmed.ncbi.nlm.nih.gov/43093374/) • `📚 1 Studies (SR/MA)` • `📊 Score 65/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13807166/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** การศึกษาเปรียบเทียบอาการไม่พึงประสงค์ในระยะที่ 1 (Phase I) ของอาสาสมัครสุขภาพดี ชี้ว่าข้อมูลความปลอดภัยยังขึ้นอยู่กับวิธีวิเคราะห์สถิติ
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [41 studies (อาสาสมัครสุขภาพดีชาวเกาหลี)]
  • [Prespecified risk ratio ของ TEAE เท่ากับ 1.108 (95% CI 0.885-1.388) ไม่แตกต่างอย่างมีนัยสำคัญทางสถิติ]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ระมัดระวังในการแปลผลความปลอดภัยจากการทดลองระยะแรก และต้องมีกลุ่มควบคุมที่ชัดเจนในการประเมิน ADR เสมอ
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ประเมินค่าไต CrCl ก่อนจ่าย DOACs • กรณีใช้ Warfarin ให้คุม Target INR 2.0–3.0 และตรวจสอบ DDI กับยาฆ่าเชื้อ/สมุนไพร/จิตเวช
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** การคัดกรอง ADE/Bleeding ล่วงหน้าและเลือกยาปลอดภัยในกลุ่มเสี่ยงสูง ช่วยลดค่านอน รพ. จากภาวะแทรกซ้อนรุนแรงได้มหาศาล
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43093374/)

#### 2. Histology-specific immune toxicity patterns of checkpoint inhibitors in thymic epithelial tumours: A systematic review, meta-analysis, and pharmacovigilance study.
- **วารสาร & PMID:** Lung cancer (Amsterdam, Netherlands) • [PMID: 43103180](https://pubmed.ncbi.nlm.nih.gov/43103180/) • `📚 6 Studies (SR/MA) • 👥 N=797` • `📊 Score 64/100`
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** เนื้องอกต่อมไทม์มัส (TETs) ที่รักษาด้วยภูมิคุ้มกันบำบัด (ICIs) เกิดพิษต่อระบบภูมิคุ้มกันสูงและรุนแรง โดยเฉพาะชนิด Thymoma
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 797 (6 studies/meta-analysis)]
  • [All-grade irAEs 57.7%, ความรุนแรงสูงใน Thymoma (49.1% vs 10.2% ใน Thymic carcinoma) เด่นเรื่องกล้ามเนื้อหัวใจและระบบประสาท]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** เฝ้าระวังและคัดกรองอาการทางหัวใจและระบบประสาท (Myositis, Myocarditis, MG) ตั้งแต่เข็มแรกในผู้ป่วย TETs ที่ได้ ICI
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ประเมินค่าไต CrCl ก่อนจ่าย DOACs • กรณีใช้ Warfarin ให้คุม Target INR 2.0–3.0 และตรวจสอบ DDI กับยาฆ่าเชื้อ/สมุนไพร/จิตเวช
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** การคัดกรอง ADE/Bleeding ล่วงหน้าและเลือกยาปลอดภัยในกลุ่มเสี่ยงสูง ช่วยลดค่านอน รพ. จากภาวะแทรกซ้อนรุนแรงได้มหาศาล
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43103180/)

---

### 7. 🛡️ การใช้ยาสมเหตุผล: จัดการยาปฏิชีวนะ & ลดยาไม่เหมาะสม (AMS & Deprescribing)

#### 1. Short versus prolonged-course antibiotic therapy in adults hospitalised with community-acquired pneumonia, stratified by disease severity: protocol for a systematic review and meta-analysis.
- **วารสาร & PMID:** BMJ open • [PMID: 43072838](https://pubmed.ncbi.nlm.nih.gov/43072838/) • `📚 Systematic Review & Meta-Analysis` • `🔥 Impact 85/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13810040/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** การศึกษาความเหมาะสมของการให้ยาปฏิชีวนะระยะสั้นเทียบกับระยะยาวในผู้ป่วยปอดอักเสบชุมชนตามระดับความรุนแรงของโรค
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [Systematic review and meta-analysis protocol]
  • [ประเมินผลลัพธ์หลักคืออัตราการเสียชีวิต (30 วัน) แยกตามกลุ่มโรครุนแรงและผู้ป่วย ICU]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** รอติดตามผลการศึกษาเพื่อนำมาปรับใช้ในการทำ Antimicrobial Stewardship (AMS) ลดระยะเวลาการให้ยาปฏิชีวนะใน CAP อย่างปลอดภัย
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ใช้ Short-Course AMS เฉพาะเคส Non-severe ที่อาการดีขึ้นครบ 48 ชม. • การหยุด BZD/PPI ในผู้สูงอายุต้องทำ Stepwise Tapering เสมอ
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประหยัดงบยาปฏิชีวนะ 40–50% ต่อคอร์ส ลดเชื้อดื้อยาแพง และลด Polypharmacy Waste ในคลินิกผู้สูงอายุ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43072838/)

#### 2. Antimicrobial prescribing in acute care hospitals in the Middle East: a systematic review and meta-analysis of point-prevalence studies.
- **วารสาร & PMID:** BMC infectious diseases • [PMID: 43086757](https://pubmed.ncbi.nlm.nih.gov/43086757/) • `📚 Systematic Review & Meta-Analysis` • `📊 Score 65/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13810909/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ตะลึง! ผู้ป่วยในตะวันออกกลางได้รับยาต้านจุลชีพสูงถึง 58.6% แถมใช้กลุ่ม Watch/Reserve และให้ Surgical Prophylaxis นานเกินความจำเป็นเพียบ
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [Pooled prevalence การใช้ยาต้านจุลชีพในผู้ป่วยใน = 58.6% (95% CI: 51.89-65.36)]
  • [สัดส่วนการใช้ยากลุ่ม Watch และ Reserve สูงถึง 56.2% และ 6.9% ตามลำดับ โดยมีการให้ Surgical prophylaxis นานเกินไปถึง 79%]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ทีม IM รพ.เสิงสางต้องเข้มงวด Antimicrobial Stewardship (AMS) เน้นยุทธศาสตร์ลดการใช้ยา Watch/Reserve และกำหนด Stop/Review date ให้ชัดเจนในการผ่าตัด
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ใช้ Short-Course AMS เฉพาะเคส Non-severe ที่อาการดีขึ้นครบ 48 ชม. • การหยุด BZD/PPI ในผู้สูงอายุต้องทำ Stepwise Tapering เสมอ
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประหยัดงบยาปฏิชีวนะ 40–50% ต่อคอร์ส ลดเชื้อดื้อยาแพง และลด Polypharmacy Waste ในคลินิกผู้สูงอายุ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43086757/)

---

**จัดทำโดย:** ภก.รัฐนนท์ แสงไทยทวีพร, เภสัชกรชำนาญการ  
*ประธานทีม Information Management (IM) โรงพยาบาลเสิงสาง*

<!-- SENTINEL_REPORT_END -->
