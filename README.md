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
**ประจำวันที่:** 2026-11-30 | **เวอร์ชันเครื่องยนต์:** `v2.2.0-HQ (5-Allied HQs Synchronized)`  
*ทีมสารสนเทศสมุนไพรและเภสัชบำบัด (IM Team) โรงพยาบาลเสิงสาง*

---

### 1. 🫁 เภสัชบำบัดโรคหอบหืดและปอดอุดกั้นเรื้อรัง (Asthma & COPD Pharmacotherapy)

#### 1. Effects of different interventions on smoking cessation in patients with chronic respiratory diseases: a systematic review and network meta-analysis.
- **วารสาร & PMID:** Frontiers in public health • [PMID: 43105529](https://pubmed.ncbi.nlm.nih.gov/43105529/) • `📚 4 Studies (SR/NMA)` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13812850/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🔴 ยานอกบัญชี รพ. / ผู้ท้าชิงเข้า PTC`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** การทำจิตบำบัด (CBT) และการใช้ร่วมกับ NRT ช่วยเพิ่มอัตราการเลิกบุหรี่ในผู้ป่วยโรคระบบทางเดินหายใจเรื้อรัง (CRDs) ได้อย่างมีนัยสำคัญ
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [CBT vs Usual care: OR = 5.54 (95% CI: 2.07 - 14.86)]
  • [CBT + NRT vs Usual care: OR = 5.43 (95% CI: 1.61 - 18.35)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ภก.รัฐนนท์แนะนำ: ควรจัดบริการคลินิกเลิกบุหรี่ที่บูรณาการ Cognitive Behavioral Therapy (CBT) ร่วมกับ NRT ในผู้ป่วย CRD ของโรงพยาบาลเสิงสาง
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ทบทวนเทคนิคการพ่นยา (Inhaler Technique) ทุกครั้งก่อนปรับ Step ยา • ยากลุ่ม Biologics ต้องคัดกรอง Eosinophils/FeNO ตามเกณฑ์
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ยากลุ่ม Biologics มีราคาสูง ควรจำกัดเฉพาะเคส Severe Refractory ที่ลดการส่งตัวผ่าตัดซ้ำหรือลดการแอดมิด ICU ได้ชัดเจน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43105529/)

#### 2. Comparative effectiveness of biologic therapies for preventing asthma exacerbations in severe asthma: a systematic review and network meta-analysis.
- **วารสาร & PMID:** BMC pulmonary medicine • [PMID: 43104425](https://pubmed.ncbi.nlm.nih.gov/43104425/) • `📚 2 Studies (SR/NMA) • 👥 N=17,384` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13813792/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🔴 ยานอกบัญชี รพ. / ผู้ท้าชิงเข้า PTC`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ยาชีววัตถุ (Biologics) ทั้ง 6 ชนิดลดอัตราการกำเริบของหอบืดรุนแรงได้ดีกว่ายาหลอก โดย Tezepelumab ให้ผลดีที่สุด
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [จำนวนผู้ป่วยรวม N = 17,384 คน (32 การศึกษา)]
  • [Tezepelumab vs Placebo: RR = 0.34 (95% CI: 0.24 - 0.49, P-score 0.934)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ภก.รัฐนนท์แนะนำ: พิจารณาเลือกใช้ยากลุ่ม Biologics ในผู้ป่วยหอบืดรุนแรงแบบจำเพาะรายบุคคล (Tailored therapy) โดยประเมินฟีโนไทป์และภาระค่าใช้จ่ายร่วมด้วย
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ทบทวนเทคนิคการพ่นยา (Inhaler Technique) ทุกครั้งก่อนปรับ Step ยา • ยากลุ่ม Biologics ต้องคัดกรอง Eosinophils/FeNO ตามเกณฑ์
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ยากลุ่ม Biologics มีราคาสูง ควรจำกัดเฉพาะเคส Severe Refractory ที่ลดการส่งตัวผ่าตัดซ้ำหรือลดการแอดมิด ICU ได้ชัดเจน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43104425/)

#### 3. Elarekibep, an inhaled Anticalin protein, targets IL-4Rα locally: first-in-human randomized phase 1 trials of a novel potential therapeutic class in asthma.
- **วารสาร & PMID:** Respiratory research • [PMID: 43035707](https://pubmed.ncbi.nlm.nih.gov/43035707/) • `👥 N=148 (RCT)` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13772527/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ยาพ่นใหม่ Elarekibep จับตัวรับ IL-4Rα ในปอดได้ดี ปลอดภัย ในผู้ป่วยหืด
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 148 คน]
  • [ลดค่า FeNO ได้อย่างรวดเร็วที่ขนาดยา ≥ 2 มก.]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** รอติดตามผลการศึกษา Phase 2a เพิ่มเติมเพื่อประยุกต์ใช้ในอนาคต
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ทบทวนเทคนิคการพ่นยา (Inhaler Technique) ทุกครั้งก่อนปรับ Step ยา • ยากลุ่ม Biologics ต้องคัดกรอง Eosinophils/FeNO ตามเกณฑ์
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ยากลุ่ม Biologics มีราคาสูง ควรจำกัดเฉพาะเคส Severe Refractory ที่ลดการส่งตัวผ่าตัดซ้ำหรือลดการแอดมิด ICU ได้ชัดเจน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43035707/)

---

### 2. 🚭 เภสัชบำบัดช่วยเลิกบุหรี่ (Smoking Cessation Pharmacotherapy)

#### 1. Smoking Cessation Among Underserved Patients Referred for Lung Cancer Screening: A Randomized Clinical Trial.
- **วารสาร & PMID:** JAMA • [PMID: 42832220](https://pubmed.ncbi.nlm.nih.gov/42832220/) • `👥 N=9,963 (RCT)` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13639801/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🔴 ยานอกบัญชี รพ. / ผู้ท้าชิงเข้า PTC`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** การให้สิ่งจูงใจทางการเงิน (Financial incentives) ช่วยเพิ่มอัตราการเลิกบุหรี่ในกลุ่มผู้ป่วยด้อยโอกาสที่คัดกรองมะเร็งปอดได้อย่างมีประสิทธิผลสูงสุด
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [จำนวนผู้ป่วย N = 9,963 คน (วิเคราะห์ 3,220 คน)]
  • [Sustained tobacco abstinence 6 เดือน: กลุ่ม Financial incentives 8.8% vs Usual care 4.3% (P < 0.001)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ภก.รัฐนนท์แนะนำ: นำระบบแรงจูงใจเชิงบวกหรือกิจกรรมเสริมพลังมาประยุกต์ใช้ในคลินิกเลิกบุหรี่สำหรับกลุ่มผู้ป่วยเปราะบางในพื้นที่
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** คัดกรองประวัติโรคลมชัก (Seizure risk) ก่อนจ่าย Bupropion ในคลินิกฟ้าใส • ติดตามอาการนอนไม่หลับและน้ำหนักตัว
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** การช่วยให้ผู้ป่วยเลิกบุหรี่สำเร็จในคลินิกฟ้าใส ให้ผลตอบแทนทางเศรษฐศาสตร์สาธารณสุขสูงสุดในการลดโรคหลอดเลือดหัวใจและ COPD กำเริบ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/42832220/)

#### 2. Effects of different interventions on smoking cessation in patients with chronic respiratory diseases: a systematic review and network meta-analysis.
- **วารสาร & PMID:** Frontiers in public health • [PMID: 43105529](https://pubmed.ncbi.nlm.nih.gov/43105529/) • `📚 4 Studies (SR/NMA)` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13812850/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🔴 ยานอกบัญชี รพ. / ผู้ท้าชิงเข้า PTC`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** การทำจิตบำบัด (CBT) และการใช้ร่วมกับ NRT ช่วยเพิ่มอัตราการเลิกบุหรี่ในผู้ป่วยโรคระบบทางเดินหายใจเรื้อรัง (CRDs) ได้อย่างมีนัยสำคัญ
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [CBT vs Usual care: OR = 5.54 (95% CI: 2.07 - 14.86)]
  • [CBT + NRT vs Usual care: OR = 5.43 (95% CI: 1.61 - 18.35)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ภก.รัฐนนท์แนะนำ: ควรจัดบริการคลินิกเลิกบุหรี่ที่บูรณาการ Cognitive Behavioral Therapy (CBT) ร่วมกับ NRT ในผู้ป่วย CRD ของโรงพยาบาลเสิงสาง
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** คัดกรองประวัติโรคลมชัก (Seizure risk) ก่อนจ่าย Bupropion ในคลินิกฟ้าใส • ติดตามอาการนอนไม่หลับและน้ำหนักตัว
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** การช่วยให้ผู้ป่วยเลิกบุหรี่สำเร็จในคลินิกฟ้าใส ให้ผลตอบแทนทางเศรษฐศาสตร์สาธารณสุขสูงสุดในการลดโรคหลอดเลือดหัวใจและ COPD กำเริบ
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43105529/)

---

### 3. 🌿 สมุนไพรไทยทางคลินิกในระบบทางเดินหายใจ (Thai Herbal Medicine in Respiratory Care)

#### 1. Triple-pathway synergistic senolysis via AKAP1 silencing and calcium overload: An aptamer-functionalized DNAzyme nanoplatform for anti-pulmonary fibrosis research.
- **วารสาร & PMID:** Colloids and surfaces. B, Biointerfaces • [PMID: 42667699](https://pubmed.ncbi.nlm.nih.gov/42667699/) • `🔬 Preclinical / In Vivo Model`
- **สถานะบัญชียา รพ.เสิงสาง:** `🟢 มีในคลังยา รพ.เสิงสาง`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** การใช้เคอร์คูมิน (Curcumin จากขมิ้นชัน) ในรูปแบบนาโนแพลตฟอร์มส่งยาเข้าสู่เซลล์ถุงลมปอดโดยตรง ช่วยทำลายเซลล์เสื่อมสภาพและชะลอภาวะพังผืดในปอด
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [นวัตกรรม CCMD@Lipo-Apt ปลดปล่อย Curcumin + Ca2+ กระตุ้น Calcium overload ในเซลล์ปอดที่เสื่อมสภาพอย่างจำเพาะเจาะจง]
  • [ลดการแสดงออกของยีนพังผืดและยับยั้ง SAEC II senescent cells ช่วยฟื้นฟูเนื้อเยื่อถุงลมปอดในภาวะ Pulmonary Fibrosis]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** สารสกัดขมิ้นชันมีศักยภาพสูงในการต่อยอดสู่นวัตกรรมบำบัดโรคปอดเรื้อรัง ควบคู่กับการเฝ้าระวังอันตรกิริยาต่อตับและยาละลายลิ่มเลือด
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** CYP450 Herb-Drug Alert: ฟ้าทะลายโจรและขมิ้นชันยับยั้ง CYP2C9/CYP3A4 ห้ามจ่ายร่วมกับ Warfarin หรือยากดภูมิคุ้มกัน (เสี่ยงเลือดออกง่าย)
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ส่งเสริมการใช้ยาสมุนไพรในบัญชียาหลักแห่งชาติ ทดแทนยานำเข้าและสร้างความมั่นคงทางยาของ รพ.ชุมชน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/42667699/)

#### 2. Integrated analytical characterization and multiscale modeling of supramolecular interactions in lumefantrine-curcumin coamorphous systems with enhanced biopharmaceutical and anticancer performance.
- **วารสาร & PMID:** Talanta • [PMID: 42398138](https://pubmed.ncbi.nlm.nih.gov/42398138/) • `🔬 Preclinical / In Vivo Model`
- **สถานะบัญชียา รพ.เสิงสาง:** `🟢 มีในคลังยา รพ.เสิงสาง`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** นวัตกรรมพัฒนายาร่วม Lumefantrine และเคอร์คูมิน (ขมิ้นชัน) รูปแบบ Coamorphous ช่วยแก้ปัญหาการละลาย เพิ่มการดูดซึม และคงตัวได้นาน 6 เดือน
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [เพิ่มการละลายน้ำ (Apparent solubility) สูงขึ้น 2-4 เท่า และปลดปล่อยตัวยา >85-90% ภายใน 6 ชั่วโมง]
  • [คงสภาพโครงสร้าง amorphous นาน 6 เดือน ในสภาวะเร่ง และเพิ่มฤทธิ์เร่งการตาย (Apoptosis) ของเซลล์มะเร็งปอด A549]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ใช้เป็นข้อมูลสนับสนุนการพัฒนานวัตกรรมนำส่งยาจากสารสกัดสมุนไพรไทย (ขมิ้นชัน) ร่วมกับยาแผนปัจจุบันเพื่อเพิ่มประสิทธิผลการรักษา
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** CYP450 Herb-Drug Alert: ฟ้าทะลายโจรและขมิ้นชันยับยั้ง CYP2C9/CYP3A4 ห้ามจ่ายร่วมกับ Warfarin หรือยากดภูมิคุ้มกัน (เสี่ยงเลือดออกง่าย)
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ส่งเสริมการใช้ยาสมุนไพรในบัญชียาหลักแห่งชาติ ทดแทนยานำเข้าและสร้างความมั่นคงทางยาของ รพ.ชุมชน
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/42398138/)

---

### 4. 🫀 ชะลอไตเสื่อม & เมตาบอลิกหัวใจ (Cardio-Renal CRM: SGLT2i, GLP-1RA, Finerenone)

#### 1. SGLT2 inhibitors for heart failure outcomes across baseline glycemic status: a systematic review and stratified meta-analysis of independent parent trial populations.
- **วารสาร & PMID:** BMC cardiovascular disorders • [PMID: 43104316](https://pubmed.ncbi.nlm.nih.gov/43104316/) • `📚 Systematic Review & Meta-Analysis` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13813510/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🟡 ยาบัญชี จ(2) / เงื่อนไขเฉพาะ รพ.`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ยากลุ่ม SGLT2i (Dapagliflozin/Empagliflozin) ลดความเสี่ยงโรครวมและนอนโรงพยาบาลจากภาวะหัวใจล้มเหลวได้ดีทุกระดับน้ำตาลในเลือด
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [จำนวนผู้ป่วย N = 20,725 คน (จาก 4 การศึกษาหลัก)]
  • [Primary composite outcome: HR = 0.78 (95% CI: 0.73 - 0.83)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ภก.รัฐนนท์แนะนำ: เภสัชกรควรสนับสนุนการใช้ SGLT2 inhibitors ในผู้ป่วย Heart Failure ทุกรายไม่ว่าจะมีภาวะเบาหวานหรือไม่ก็ตาม
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ตรวจ eGFR ก่อนเริ่มยา (Dapagliflozin ห้ามเริ่มหาก eGFR < 25 mL/min) • เฝ้าระวัง Euglycemic DKA และการติดเชื้อทางเดินปัสสาวะ
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** คุ้มค่าสูง (High ROI): ลดค่าใช้จ่ายการนอน รพ.ซ้ำจากภาวะหัวใจล้มเหลว (HF Readmission) และชะลอการฟอกไตในระยะยาว
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43104316/)

#### 2. Safety and efficacy of ertugliflozin on heart failure outcomes across cardiovascular diseases: a systematic review and meta-analysis.
- **วารสาร & PMID:** BMC cardiovascular disorders • [PMID: 43069059](https://pubmed.ncbi.nlm.nih.gov/43069059/) • `📚 6 Studies (SR/MA) • 👥 N=8,752` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13791769/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** Ertugliflozin ยังไม่พบหลักฐานชัดเจนในการลดอัตราการเสียชีวิตจากCV และการนอนโรงพยาบาลจาก HF ในผู้ป่วยโรคหัวใจและหลอดเลือด
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [จำนวนผู้ป่วย N = 8,752 คน (จาก 6 การศึกษา)]
  • [Cardiovascular mortality: RR = 0.92 (95% CI: 0.77 - 1.10)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ภก.รัฐนนท์แนะนำ: สำหรับผู้ป่วยหัวใจล้มเหลวที่ รพ.เสิงสาง ควรเลือกใช้ SGLT2i ตัวที่มีหลักฐานชัดเจน เช่น Dapagliflozin หรือ Empagliflozin ก่อน
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ตรวจ eGFR ก่อนเริ่มยา (Dapagliflozin ห้ามเริ่มหาก eGFR < 25 mL/min) • เฝ้าระวัง Euglycemic DKA และการติดเชื้อทางเดินปัสสาวะ
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** คุ้มค่าสูง (High ROI): ลดค่าใช้จ่ายการนอน รพ.ซ้ำจากภาวะหัวใจล้มเหลว (HF Readmission) และชะลอการฟอกไตในระยะยาว
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43069059/)

#### 3. SGLT2 inhibitors and cardiorenal outcomes across operationally mapped cardiovascular-kidney-metabolic syndrome stages 2-3 and stage 4: a systematic review and meta-analysis.
- **วารสาร & PMID:** BMC endocrine disorders • [PMID: 43058673](https://pubmed.ncbi.nlm.nih.gov/43058673/) • `📚 SR/MA • 👥 N=73,220` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13786859/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ยา SGLT2i ลดความเสี่ยงโรคหัวใจล้มเหลวและโรคไตในผู้ป่วย CKM syndrome ระยะ 2-4 อย่างชัดเจน
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 73,220 คนจาก 11 การศึกษา]
  • [HR 0.77 (0.73-0.81) สำหรับเหตุการณ์หัวใจล้มเหลวในระยะ 4]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** สนับสนุนการใช้ SGLT2 inhibitors ในผู้ป่วย CKM syndrome ตามข้อบ่งใช้เพื่อป้องกันโรคหัวใจและไต
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ตรวจ eGFR ก่อนเริ่มยา (Dapagliflozin ห้ามเริ่มหาก eGFR < 25 mL/min) • เฝ้าระวัง Euglycemic DKA และการติดเชื้อทางเดินปัสสาวะ
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** คุ้มค่าสูง (High ROI): ลดค่าใช้จ่ายการนอน รพ.ซ้ำจากภาวะหัวใจล้มเหลว (HF Readmission) และชะลอการฟอกไตในระยะยาว
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43058673/)

---

### 5. 🩸 ยาต้านการแข็งตัวของเลือด & HAD (Warfarin vs DOACs)

#### 1. Apixaban reduces hepatic decompensation in patients with cirrhosis (ApiHep): A randomized controlled trial.
- **วารสาร & PMID:** Hepatology communications • [PMID: 43056610](https://pubmed.ncbi.nlm.nih.gov/43056610/) • `👥 Clinical Trial (RCT)` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13787776/)
- **สถานะบัญชียา รพ.เสิงสาง:** `🟡 ยาบัญชี จ(2) / เงื่อนไขเฉพาะ รพ.`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ยา Apixaban ช่วยลดภาวะตับวายระยะ decompensation ในผู้ป่วยโรคตับแข็งโดยไม่เพิ่มความเสี่ยงเลือดออก
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [N = 134 คน (Apixaban 67, SMT 67)]
  • [ลดภาวะตับ decompensation เหลือ 33.1% เทียบกับ 54.3% (p=0.013)]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** พิจารณาความคุ้มค่าและความปลอดภัยร่วมกับแพทย์ผู้เชี่ยวชาญก่อนใช้ในผู้ป่วยตับแข็ง Child-Pugh B-C
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ประเมินค่าไต CrCl ก่อนจ่าย DOACs • กรณีใช้ Warfarin ให้คุม Target INR 2.0–3.0 และระวังอันตรกิริยากับยาฆ่าเชื้อ/สมุนไพร
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ลดต้นทุนแฝง รพ.: การใช้ Aspirin ในกลุ่มเสี่ยงต่ำหลังผ่าตัดข้อ หรือเลือก DOAC ในกลุ่มเสี่ยงเลือดออกทางเดินอาหาร ช่วยลดภาระการเจาะ Lab INR และค่านอน รพ.จาก GI Bleed
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43056610/)

#### 2. Pharmacological strategies for hemodialysis arteriovenous fistula and graft patency: an access-stratified systematic review and network meta-analysis.
- **วารสาร & PMID:** European journal of clinical pharmacology • [PMID: 43043490](https://pubmed.ncbi.nlm.nih.gov/43043490/) • `📚 Network Meta-Analysis (NMA)`
- **สถานะบัญชียา รพ.เสิงสาง:** `🟡 ยาบัญชี จ(2) / เงื่อนไขเฉพาะ รพ.`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ยาต้านเกล็ดเลือด Ticlopidine และ Clopidogrel อาจช่วยลดภาวะเส้นฟิสทูล่าล้มเหลวระยะแรกในผู้ป่วยฟอกไต
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [วิเคราะห์จาก 31 รายงาน (15 AVF และ 8 AVG)]
  • [Ticlopidine (OR 0.37) และ Clopidogrel (OR 0.49) ลดการอุดตันระยะแรกใน AVF]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** ระมัดระวังการใช้ยาต้านเกล็ดเลือดเพื่อป้องกัน AVF/AVG โดยต้องประเมินความเสี่ยงเลือดออกร่วมด้วย
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** ประเมินค่าไต CrCl ก่อนจ่าย DOACs • กรณีใช้ Warfarin ให้คุม Target INR 2.0–3.0 และระวังอันตรกิริยากับยาฆ่าเชื้อ/สมุนไพร
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ลดต้นทุนแฝง รพ.: การใช้ Aspirin ในกลุ่มเสี่ยงต่ำหลังผ่าตัดข้อ หรือเลือก DOAC ในกลุ่มเสี่ยงเลือดออกทางเดินอาหาร ช่วยลดภาระการเจาะ Lab INR และค่านอน รพ.จาก GI Bleed
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43043490/)

---

### 6. 🦠 การจัดการยาปฏิชีวนะ & สูตรยาสั้น (AMS & Short-Course RDU)

#### 1. Nafithromycin in community-acquired bacterial pneumonia: a focused systematic review of the human clinical development program.
- **วารสาร & PMID:** BMC infectious diseases • [PMID: 43009825](https://pubmed.ncbi.nlm.nih.gov/43009825/) • `📚 4 Studies (SR/MA)` • 📖 [อ่านฟรี PMC Full-Text](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6812437/)
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** Nafithromycin ยาปฏิชีวนะชนิดรับประทานสูตรสั้น 3 วัน ให้ผลการรักษาปอดอักเสบชุมชน (CABP) ไม่ด้อยกว่าการทาน Moxifloxacin 7 วัน
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [Phase 3 RCT ยืนยันการทาน Nafithromycin 3 วัน มีอัตราการตอบสนองทางคลินิกไม่ด้อยกว่า (Non-inferior) Moxifloxacin 7 วัน]
  • [ตัวยาสามารถกระจายตัวเข้าสู่เนื้อเยื่อปอดและถุงลมได้ความเข้มข้นสูง ช่วยลดระยะเวลาการใช้ยาปฏิชีวนะลงกว่าครึ่ง]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** สนับสนุนแนวทาง Short-Course RDU (3–5 วัน) ในโรคปอดอักเสบชุมชนชนิดไม่รุนแรงเพื่อเพิ่มความร่วมมือในการกินยาและลดการดื้อยา
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** เกณฑ์ Short-Course RDU ใช้เฉพาะผู้ป่วย Non-severe ที่ภูมิคุ้มกันปกติ • ประเมินอาการไข้ลดลงครบ 48 ชม. ก่อนหยุดยา
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ประหยัดงบค่ายาโดยตรง 40–50% ต่อคอร์ส ลดโอกาสเกิดเชื้อดื้อยาที่ต้องใช้ยาฉีดราคาแพง (Carbapenems/Vancomycin)
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/43009825/)

---

### 7. 👴 การทบทวนและหยุดยาที่ไม่เหมาะสมในผู้สูงอายุ (Deprescribing & Polypharmacy)

#### 1. Barriers and enablers to deprescribing from the perspectives of older adults with polypharmacy and their stakeholders: A systematic review of qualitative studies.
- **วารสาร & PMID:** International journal of nursing studies • [PMID: 42815285](https://pubmed.ncbi.nlm.nih.gov/42815285/) • `📚 52 Studies (Qualitative SR)`
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** ความสำเร็จของการตัดยาล้นเกิน (Deprescribing) ในผู้สูงอายุขึ้นอยู่กับความไว้วางใจในทีมสุขภาพและการสื่อสารแบบตัดสินใจร่วมกัน (Shared Decision-Making) เพื่อลดความกลัวโรคกำเริบ
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [Systematic Review วิเคราะห์ปัจจัยส่งเสริมและอุปสรรคของการหยุดยาในผู้สูงอายุที่ใช้ยาตั้งแต่ 5 รายการขึ้นไป (Polypharmacy)]
  • [การวางแผนลดยาเป็นลำดับขั้น (Stepwise Tapering) ร่วมกับการให้ข้อมูลที่ชัดเจนช่วยเพิ่มการยอมรับของผู้ป่วยและญาติ]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** เภสัชกรประจำคลินิกผู้สูงอายุและ NCDs รพ.เสิงสาง ควรใช้แนวทางค่อยๆ ปรับลดขนาดยาควบคู่กับการสร้างความมั่นใจแก่ผู้ป่วยและผู้ดูแล
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** การหยุดยาในผู้สูงอายุ (Deprescribing) โดยเฉพาะกลุ่ม BZD, Beta-blocker และ PPI ต้องทำ Tapering ค่อยๆ ลดขนาดยาเพื่อป้องกันอาการถอนยา
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ลดมูลค่าค่ายาส่วนเกิน (Polypharmacy Waste) ในคลินิกผู้สูงอายุและป้องกันค่าใช้จ่ายจากการรักษาอาการไม่พึงประสงค์จากการใช้ยา (ADE)
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/42815285/)

#### 2. Planned Antihypertensive Deprescribing in Long-Term Care Residents: A Systematic Review of Randomized Evidence.
- **วารสาร & PMID:** Drugs & aging • [PMID: 42888381](https://pubmed.ncbi.nlm.nih.gov/42888381/) • `📚 SR/MA • 👥 N=1,548`
- **สถานะบัญชียา รพ.เสิงสาง:** `📋 แนวทางบริบาลเภสัชกรรมคลินิก`
- 🎯 **ใจความสำคัญ 1 บรรทัด:** การหยุดยาลดความดันโลหิตในผู้สูงอายุเปราะบางช่วยลดจำนวนยาที่ต้องกินลงได้ แต่ต้องระวังความดันโลหิตซิสโตลิกที่อาจขยับสูงขึ้นประมาณ 11 mmHg
- 📊 **ตัวเลขผลลัพธ์สำคัญ:**
  • [ทบทวน RCTs (DANTON & RETREAT-FRAIL) พบการหยุดยาลดความดันทำให้ SBP เพิ่มขึ้นเฉลี่ย 11.0 mmHg และลดจำนวนยาลงได้ 1.2 รายการ]
  • [ต้องคัดกรองผู้สูงอายุที่มีภาวะความดันต่ำเมื่อเปลี่ยนท่าหรือมีผลข้างเคียงชัดเจนจึงจะได้ประโยชน์สูงสุดจากการหยุดยา]
- 💡 **สิ่งที่ต้องรู้ใน รพ.เสิงสาง:** การทำ Deprescribing ยาลดความดันในผู้สูงอายุเปราะบางที่ รพ.เสิงสาง ต้องทำแบบค่อยเป็นค่อยไป (Tapering) และนัดวัดความดันติดตามอย่างใกล้ชิด
- ⚠️ **คำเตือนเภสัชกร (Rx-Sentinel HQ):** การหยุดยาในผู้สูงอายุ (Deprescribing) โดยเฉพาะกลุ่ม BZD, Beta-blocker และ PPI ต้องทำ Tapering ค่อยๆ ลดขนาดยาเพื่อป้องกันอาการถอนยา
- 💰 **มุมมองความคุ้มค่า & งบประมาณ (BI-HQ):** ลดมูลค่าค่ายาส่วนเกิน (Polypharmacy Waste) ในคลินิกผู้สูงอายุและป้องกันค่าใช้จ่ายจากการรักษาอาการไม่พึงประสงค์จากการใช้ยา (ADE)
- 🔗 **ลิงก์ศึกษาต่อ:** [คลิกเปิดอ่านบทคัดย่อตัวเต็มบน PubMed →](https://pubmed.ncbi.nlm.nih.gov/42888381/)

---

**จัดทำโดย:** ภก.รัฐนนท์ แสงไทยทวีพร, เภสัชกรชำนาญการ  
*ประธานทีม Information Management (IM) โรงพยาบาลเสิงสาง*

<!-- SENTINEL_REPORT_END -->
