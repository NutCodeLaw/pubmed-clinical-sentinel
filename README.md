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

# 🩺 สรุปรายงานวิจัยทางคลินิก Top 5 ประจำสัปดาห์ (สแกน 7 หมวดสำคัญ)
**ประจำวันที่:** 2026-12-29 | **เวอร์ชันเครื่องยนต์:** `v3.1.0-HQ (Lean Top-5 PubMed & Dynamic Arena)`  
*กลุ่มงานเภสัชกรรมและทีมสารสนเทศทางการแพทย์ (IM Team) โรงพยาบาลเสิงสาง*

---

### 1. 🫁 เภสัชบำบัดโรคหอบหืดและปอดอุดกั้นเรื้อรัง (Asthma & COPD Clinic)

#### 1. Efficacy of Type-2-Targeting Biologics in Eosinophilic COPD Differs by Mechanism of Action: A Systematic Review and Meta-Analysis of Randomized Clinical Trials.
- **วารสาร & PMID:** Respiratory medicine • [PMID: 43240654](https://pubmed.ncbi.nlm.nih.gov/43240654/) • `📚 7 Studies (SR/NMA) • 👥 N=6,479` • `📊 Score 69/100`
- **สถานะบัญชียา รพ.เสิงสาง:** `🔴 ยานอกบัญชี รพ. / ผู้ท้าชิงเข้า PTC`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** Biologics ต้าน Type-2 ลดอาการกำเริบใน Eosinophilic COPD ได้จริง แต่ยังไม่ลดอัตราตาย
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N=6,479: ลดกำเริบปานกลาง-รุนแรง RR 0.82 (p=0.005), รุนแรง RR 0.77]
  • [SGRQ ดีขึ้น -1.66 (p=0.007) แต่สมรรถภาพปอดและอัตราตายไม่ต่างกัน]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** คัดกรอง Eosinophil ใน COPD ที่กำเริบบ่อย เพื่อส่งต่อพิจารณา Biologics
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ทบทวนเทคนิคการพ่นยา (Inhaler Technique) ทุกครั้งก่อนปรับ Step ยา • ยากลุ่ม Biologics ต้องคัดกรอง Eosinophils/FeNO ตามเกณฑ์
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ยากลุ่ม Biologics มีราคาสูง ควรจำกัดเฉพาะเคส Severe Refractory ที่ลดการแอดมิดหรือลด Oral Steroid ได้ชัดเจน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43240654/)

---

### 2. 🚭 เภสัชบำบัดช่วยเลิกบุหรี่ (Smoking Cessation / คลินิกฟ้าใส)

#### 1. E-Cigarette Use During Pregnancy: A Critical Narrative Review of Perinatal Outcomes and Clinical Implications.
- **วารสาร & PMID:** Rambam Maimonides medical journal • [PMID: 43159745](https://pubmed.ncbi.nlm.nih.gov/43159745/) • `📋 Clinical Guideline / Consensus` • `📊 Score 49/100`
- **สถานะบัญชียา รพ.เสิงสาง:** `🟢 มีในคลังยา รพ.เสิงสาง`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** บุหรี่ไฟฟ้าในหญิงตั้งครรภ์ยังไม่ปลอดภัย ไม่แนะนำใช้เลิกบุหรี่ ใช้ NRT เป็นทางเลือกแรก
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [หลักฐานไม่พบความปลอดภัยหรือประโยชน์ต่อทารกจากการใช้ร่วม]
  • [Guideline 2026 แนะนำ Behavioral support และ NRT เป็นอันดับแรก]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ห้ามแนะนำบุหรี่ไฟฟ้าในหญิงตั้งครรภ์ ให้คำปรึกษาเลิกบุหรี่ร่วมกับ NRT เมื่อจำเป็น
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** คัดกรองประวัติโรคลมชัก (Seizure risk) ก่อนจ่าย Bupropion ในคลินิกฟ้าใส • ติดตามอาการนอนไม่หลับและน้ำหนักตัว
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** การช่วยให้ผู้ป่วยเลิกบุหรี่สำเร็จในคลินิกฟ้าใส ให้ผลตอบแทนทางเศรษฐศาสตร์สาธารณสุขสูงสุดในการลดโรคหัวใจและ COPD กำเริบ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43159745/)

---

### 3. 🧠 เภสัชบำบัดโรคจิตเภทและยาจิตเวช (Schizophrenia & Psychopharmacology Clinic)

#### 1. Sexual Dysfunction in Indian Patients with Schizophrenia: A Systematic Review and Meta-analysis.
- **วารสาร & PMID:** Indian journal of psychological medicine • [PMID: 43248913](https://pubmed.ncbi.nlm.nih.gov/43248913/) • `📚 13 Studies (SR/MA)` • `📊 Score 66/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13914589/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ภาวะหย่อนสมรรถภาพทางเพศพบสูงมาก (72.5%) ในผู้ป่วยจิตเภท โดยเฉพาะเพศหญิง
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [13 การศึกษา: ความชุกโดยรวม 72.5% (95% CI 54.3%-85.4%, I2=93%)]
  • [กลุ่มย่อย: หญิง 89%, ชาย 54%, ผสม 55% (ความเชื่อมั่นหลักฐานต่ำมาก)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ซักถามผลข้างเคียงทางเพศในผู้ป่วยจิตเภทที่รับยาต้านโรคจิต โดยเฉพาะเพศหญิง
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** Psych Safety Guard: ติดตาม ANC/WBC ในผู้ใช้ Clozapine (เสี่ยง Agranulocytosis) • เฝ้าระวัง QTc prolongation, EPS/TD และ Metabolic syndrome
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ลดต้นทุน Re-admission จิตเวช: การคุม Adherence หรือใช้ยาฉีด LAI ในกลุ่มขาดยาซ้ำ ช่วยลดค่าใช้จ่ายแอดมิดฉุกเฉินและการส่งต่อ รพ.จิตเวชชัดเจน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43248913/)

---

### 4. 🔥 งานวิจัยยาตัวท็อปหลากหลายโรค (Hot Drug Trials • Top Core Journals)

#### 1. Sacituzumab Tirumotecan plus Pembrolizumab in PD-L1-Negative Advanced NSCLC.
- **วารสาร & PMID:** The New England journal of medicine • [PMID: 42929694](https://pubmed.ncbi.nlm.nih.gov/42929694/) • `👥 N=455 (RCT)` • `📊 Score 69/100`
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** Sacituzumab tirumotecan + Pembro ยืด PFS เหนือกว่า Chemo ใน NSCLC ที่ PD-L1 ลบ
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N=455 (Phase 3): mPFS 15.0 vs 5.7 เดือน (HR 0.49)]
  • [กลุ่มเป้าหมาย: Advanced nonsquamous NSCLC ที่ PD-L1-negative]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ติดตามข้อมูลยากลุ่ม ADC ใหม่สำหรับส่งต่อผู้ป่วยมะเร็งปอด PD-L1 ลบที่ไม่มีกลายพันธุ์
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ตรวจสอบเกณฑ์การปรับขนาดยาตาม eGFR/ตับ และคัดกรองอันตรกิริยาระหว่างยาก่อนประยุกต์ใช้ในผู้ป่วยนอก/ใน รพ.เสิงสาง
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประเมิน Cost-Effectiveness & 1-Yr Budget Impact เทียบกับยาที่มีในบัญชียาหลักแห่งชาติ รพ.เสิงสาง ก่อนเสนอเข้า PTC
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/42929694/)

---

### 5. 💊 งานบริบาลเภสัชกรรมคลินิก & ความร่วมมือในการใช้ยา (Clinical Pharmacy & MTM)

- 🏆 **สถานะประจำสัปดาห์:** คัดเฉพาะ Top 5 ฮอตสุดประจำสัปดาห์ — หมวดนี้มีเปเปอร์ใหม่แต่ไม่ติด Top 2 หมวดเปิดกว้างรอบนี้ (เก็บเปเปอร์ไว้พิจารณาสัปดาห์ถัดไปโดยไม่เผาสิทธิ์ Zero-Repeat)

---

### 6. ⚠️ ความปลอดภัยด้านยา, ADR, Drug Interactions & High-Alert Drugs

#### 1. Guillain-Barré Syndrome After Respiratory Syncytial Virus Vaccination in Adults: A Systematic Review and Meta-Analysis of Randomised Trials and Post-Licensure Studies.
- **วารสาร & PMID:** Vaccines • [PMID: 43239576](https://pubmed.ncbi.nlm.nih.gov/43239576/) • `📚 4 Studies (SR/MA) • 👥 N=618,672` • `🔥 Impact 74/100` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13910423/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** วัคซีน RSVpreF ในผู้สูงอายุอาจเพิ่มความเสี่ยง GBS เล็กน้อย (~17 รายต่อล้านโดส)
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N=618,672 (6 RCTs): พบ GBS 6 รายหลังฉีด RSVpreF (RD 19.8/ล้าน)]
  • [10.1 ล้านโดส: เสี่ยง GBS ใน 42 วัน IRR 2.82 (ส่วนเกิน ~17/ล้านโดส)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** เฝ้าระวังอาการอ่อนแรงคล้าย GBS ภายใน 42 วันหลังฉีดวัคซีน RSVpreF ในผู้สูงอายุ
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ประเมินค่าไต CrCl ก่อนจ่าย DOACs • กรณีใช้ Warfarin ให้คุม Target INR 2.0–3.0 และตรวจสอบ DDI กับยาฆ่าเชื้อ/สมุนไพร/จิตเวช
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** การคัดกรอง ADE/Bleeding ล่วงหน้าและเลือกยาปลอดภัยในกลุ่มเสี่ยงสูง ช่วยลดค่านอน รพ. จากภาวะแทรกซ้อนรุนแรงได้มหาศาล
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43239576/)

---

### 7. 🛡️ การใช้ยาสมเหตุผล: จัดการยาปฏิชีวนะ & ลดยาไม่เหมาะสม (AMS & Deprescribing)

- 🏆 **สถานะประจำสัปดาห์:** คัดเฉพาะ Top 5 ฮอตสุดประจำสัปดาห์ — หมวดนี้มีเปเปอร์ใหม่แต่ไม่ติด Top 2 หมวดเปิดกว้างรอบนี้ (เก็บเปเปอร์ไว้พิจารณาสัปดาห์ถัดไปโดยไม่เผาสิทธิ์ Zero-Repeat)

---

**จัดทำโดย:** ภก.รัฐนนท์ แสงไทยทวีพร, เภสัชกรชำนาญการ  
*ประธานทีม Information Management (IM) โรงพยาบาลเสิงสาง*

<!-- SENTINEL_REPORT_END -->
