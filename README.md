# US Career, Trade & Licensing Exam Open Datasets (2026–2027)

Open, source-verified CSV and JSON reference tables for **US career, healthcare licensing, automotive certification, and pre-employment aptitude exams**, compiled and maintained by [TimedMock](https://timedmock.com/).

Every file in [`datasets/`](datasets/) is a **byte-for-byte mirror** of the live public data endpoints at `https://timedmock.com/data/*` and is checksummed in [`datapackage.json`](datapackage.json) (**5 datasets, 10 files, 161 primary benchmark/rule records plus 12 official exam format specifications**).

- **Two datasets (`CC0 1.0`)**: ASE certification fees/specs (15 exams) and US 50-state + DC CNA exam vendors, fees, and 42 CFR 483.154 attempt caps (51 jurisdictions).
- **Three datasets (`CC BY 4.0`)**: Criteria CCAT suggested score ranges (42 roles), US mechanical aptitude formats & WTMA/CMRA trade score ranges (7 formats + 25 trade benchmarks), and Wonderlic Classic/SLE/SLE-Q formats & published college cutoffs (5 formats + 28 benchmarks).

---

## Dataset Catalog

| Dataset | Verified | Primary Rows | License | CSV / JSON | Interactive Tool & Full Guide |
|---|---|---:|---|---|---|
| **ASE Certification Exam Fees & Specs (A1–L4)** | `2026-12-25` | 15 | `CC0-1.0` | [`ase-exam-fees-and-specs.csv`](datasets/ase-exam-fees-and-specs.csv) · [`ase-exam-fees-and-specs.json`](datasets/ase-exam-fees-and-specs.json) | [ASE Certification Cost & Recert Calculator](https://timedmock.com/ase-exam-cost-calculator) |
| **US 50-State + DC CNA Exam Rules & Attempt Caps** | `2026-12-25` | 51 | `CC0-1.0` | [`cna-state-exam-rules.csv`](datasets/cna-state-exam-rules.csv) · [`cna-state-exam-rules.json`](datasets/cna-state-exam-rules.json) | [CNA Exam Cost, Vendors & Rules by State](https://timedmock.com/cna-exam-rules-by-state) |
| **Criteria CCAT Official 42-Position Score Ranges** | `2026-12-30` | 42 | `CC-BY-4.0` | [`ccat-score-ranges-by-position.csv`](datasets/ccat-score-ranges-by-position.csv) · [`ccat-score-ranges-by-position.json`](datasets/ccat-score-ranges-by-position.json) | [Free CCAT Practice Test (5-Min Timed Mock)](https://timedmock.com/ccat-practice-test) |
| **US Mechanical Aptitude Formats & WTMA/CMRA Benchmarks** | `2026-12-31` | 25 (+7 formats) | `CC-BY-4.0` | [`mechanical-aptitude-exam-benchmarks.csv`](datasets/mechanical-aptitude-exam-benchmarks.csv) · [`mechanical-aptitude-exam-benchmarks.json`](datasets/mechanical-aptitude-exam-benchmarks.json) | [Free Mechanical Aptitude Practice Test](https://timedmock.com/mechanical-aptitude-test) |
| **Wonderlic Formats & Verified College SLE Cutoffs** | `2027-01-01` | 28 (+5 formats) | `CC-BY-4.0` | [`wonderlic-score-ranges-by-occupation.csv`](datasets/wonderlic-score-ranges-by-occupation.csv) · [`wonderlic-score-ranges-by-occupation.json`](datasets/wonderlic-score-ranges-by-occupation.json) | [Free Wonderlic Practice Test (Classic & SLE-Q)](https://timedmock.com/wonderlic-practice-test) |

### Companion Free Timed Practice Tools

- [Flashcard-to-Timed-Drill Converter (Quizlet / Anki TSV/CSV to Timed Mock)](https://timedmock.com/tools/flashcard-to-timed-drill)
- [Free CNA Written Practice Test](https://timedmock.com/cna-practice-test) & [Free CRCST Practice Test](https://timedmock.com/crcst-practice-test)
- [IBEW Aptitude Test Practice](https://timedmock.com/ibew-aptitude-test) & [ASE Practice Test](https://timedmock.com/ase-practice-test)
- [Watson-Glaser Critical Thinking Practice Test](https://timedmock.com/watson-glaser-practice-test) & [Civil Service Exam Practice Test](https://timedmock.com/civil-service-exam-practice-test)
- [Editorial & Verification Methodology](https://timedmock.com/methodology)

---

## Dataset Highlights

### 1. ASE Exam Fees & Blueprint Specifications (`ase-exam-fees-and-specs`)

Source files: [`datasets/ase-exam-fees-and-specs.csv`](datasets/ase-exam-fees-and-specs.csv) · [`datasets/ase-exam-fees-and-specs.json`](datasets/ase-exam-fees-and-specs.json)  
Interactive calculator: [https://timedmock.com/ase-exam-cost-calculator](https://timedmock.com/ase-exam-cost-calculator)

- **Official Fee Structure (verified `2026-12-25`)**: `$34` per-order registration fee, `$62` per standard test (A1–A9, G1, C1), `$124` per L-series advanced specialist test (L1–L4), `$186` recertification test-fee cap per order (`$220` max order total including registration), `$52/yr` ASE Renewal App (A-Series) / `$36/yr` (L1), 90-day registration window, 30-day retest wait, 5-year certification validity.
- **Sample Core Exams**:
  - `A1` Engine Repair: 45 scored + 10 unscored research items, 75 min (`$62`)
  - `A2` Automatic Transmission / Transaxle: 45 scored + 10 research items, 75 min (`$62`)
  - `A3` Manual Drive Train & Axles: 40 scored + 10 research items, 60 min (`$62`)
  - `A4` Suspension & Steering: 40 scored + 10 research items, 60 min (`$62`)
  - `A5` Brakes: 45 scored + 10 research items, 75 min (`$62`)

### 2. US 50-State + DC CNA Exam Vendors, Fees & Attempt Caps (`cna-state-exam-rules`)

Source files: [`datasets/cna-state-exam-rules.csv`](datasets/cna-state-exam-rules.csv) · [`datasets/cna-state-exam-rules.json`](datasets/cna-state-exam-rules.json)  
Interactive lookup table: [https://timedmock.com/cna-exam-rules-by-state](https://timedmock.com/cna-exam-rules-by-state)

| Testing Vendor Category | US Jurisdictions (50 States + DC) |
|---|---:|
| Headmaster (D&S Diversified) | 17 |
| Credentia (NNAAP) | 12 |
| State-Run Registry / Board | 11 |
| Prometric | 7 |
| Multi-Vendor | 4 |
| **Total** | **51** |

Each record includes the written question count, written time limit, target seconds-per-question pace, skills task count, initial and single-part retake fees, federal **42 CFR 483.154** maximum attempt cap before retraining, minimum training hours, and direct links to the official state registry and candidate handbook.

### 3. Criteria CCAT Official 42-Position Score Ranges (`ccat-score-ranges-by-position`)

Source files: [`datasets/ccat-score-ranges-by-position.csv`](datasets/ccat-score-ranges-by-position.csv) · [`datasets/ccat-score-ranges-by-position.json`](datasets/ccat-score-ranges-by-position.json)  
Interactive timed diagnostic: [https://timedmock.com/ccat-practice-test](https://timedmock.com/ccat-practice-test)

- **Official Exam Parameters**: 50 questions in 15 minutes (`18.0s/question` average pace), average raw score `24` (50th percentile), `<1%` finish all 50 items, no calculator, no guessing penalty, three subscores (Verbal Ability, Math & Logic, Spatial Reasoning).
- **Highest Suggested Minimums (out of 50)**: Data Analytics and Statistics (`24–50`), Legal (`24–50`), Analyst (`22–50`), Engineering (`22–50`), Finance Manager (`22–50`).
- **Entry / Frontline Ranges**: Retail Sales (`17–50`), Sales Representative (`17–50`), Service Technician (`17–50`).

### 4. US Mechanical Aptitude Formats & Trade Score Ranges (`mechanical-aptitude-exam-benchmarks`)

Source files: [`datasets/mechanical-aptitude-exam-benchmarks.csv`](datasets/mechanical-aptitude-exam-benchmarks.csv) · [`datasets/mechanical-aptitude-exam-benchmarks.json`](datasets/mechanical-aptitude-exam-benchmarks.json)  
Interactive timed test: [https://timedmock.com/mechanical-aptitude-test](https://timedmock.com/mechanical-aptitude-test)

| Exam Format | Publisher | Items | Time Limit | Avg Pace |
|---|---|---:|---:|---:|
| Wiesen Test of Mechanical Aptitude (WTMA) | Criteria Corp / PAR | 60 MCQ | 30 min | 30.0s / Q |
| Criteria Mechanical Reasoning Assessment (CMRA) | Criteria Corp | 30 MCQ | 15 min | 30.0s / Q |
| Ramsay Mechanical Aptitude (MAT-5 · OL110-A) | Ramsay Corporation | 36 MCQ | 20 min | 33.3s / Q |
| Ramsay MultiCraft Aptitude (A7 · OL121-A) | Ramsay Corporation | 40 MCQ | 24 min | 36.0s / Q |
| Bennett Mechanical Comprehension Test II (BMCT-II) | Pearson TalentLens | 55 MCQ | 25 min | 27.3s / Q |
| CAT-ASVAB Mechanical Comprehension (MC) | U.S. DoD Official ASVAB | 15 scored | 22 min | 88.0s / Q |
| P&P-ASVAB Mechanical Comprehension (MC) | U.S. DoD Official ASVAB | 25 MCQ | 19 min | 45.6s / Q |

Includes 25 official WTMA & CMRA trade role score ranges (e.g., Electrician WTMA `47–56`, Mechanic / Maintenance Tech WTMA `46–54`, Service Technician WTMA `46–53`, Utility Worker WTMA `46–53`).

### 5. Wonderlic Exam Formats & Verified College SLE Cutoffs (`wonderlic-score-ranges-by-occupation`)

Source files: [`datasets/wonderlic-score-ranges-by-occupation.csv`](datasets/wonderlic-score-ranges-by-occupation.csv) · [`datasets/wonderlic-score-ranges-by-occupation.json`](datasets/wonderlic-score-ranges-by-occupation.json)  
Interactive Classic & SLE-Q mock: [https://timedmock.com/wonderlic-practice-test](https://timedmock.com/wonderlic-practice-test)

| Exam Format | Primary Use Case | Items | Time Limit | Avg Pace |
|---|---|---|---:|---:|
| Classic Cognitive / WPT-R | Pre-employment cognitive screening | 50 items | 12 min | 14.4s / Q |
| Wonderlic Select (formerly Wonscore) | Multi-measure hiring assessment | 50 Cog + 58 Mot + 150 Pers | 12m cognitive | 14.4s / Q |
| Scholastic Level Exam (SLE) | On-campus nursing & career college admissions | 50 items | 12 min | 14.4s / Q |
| Scholastic Level Exam Quicktest (SLE-Q) | Remote college admissions screening | 30 items | 8 min | 16.0s / Q |
| Wonderlic Basic Skills (WBST / ATB) | Postsecondary math & verbal placement | Math + Verbal sections | 20m + 20m | Under 1 hr |

Includes Wonderlic's official `~20` general adult population baseline plus **27 published college program SLE admission cutoffs** (e.g., BSN `22–50`, Nursing RN `22–50`, Surgical Technology `22–50`, Diagnostic Medical Sonography `21–50`) with direct links to official catalog pages.

---

## Quick Usage & Integrity Verification

```python
import pandas as pd

cna = pd.read_csv("datasets/cna-state-exam-rules.csv")
print(cna["vendor"].value_counts())

wonderlic = pd.read_csv("datasets/wonderlic-score-ranges-by-occupation.csv")
print(wonderlic[["program", "exam_format", "range_label"]].head())
```

Verify local SHA-256 checksums and CSV/JSON structure (or pass `--live` to verify byte-for-byte parity against `timedmock.com/data/*`):

```bash
python3 scripts/verify_datasets.py
python3 scripts/verify_datasets.py --live
```

---

## Licensing & Independence Disclaimer

- **CC0 1.0 Public Domain**: `ase-exam-fees-and-specs.{csv,json}`, `cna-state-exam-rules.{csv,json}`, `scripts/verify_datasets.py`.
- **CC BY 4.0 Attribution**: `ccat-score-ranges-by-position.{csv,json}`, `mechanical-aptitude-exam-benchmarks.{csv,json}`, `wonderlic-score-ranges-by-occupation.{csv,json}`, `README.md`, `datapackage.json`, `CITATION.cff`.

TimedMock is an independent test-preparation publisher and is **not affiliated with, sponsored by, or endorsed by** ASE, Criteria Corp, Wonderlic, Inc., Ramsay Corporation, Pearson TalentLens, PAR, Credentia, Headmaster, Prometric, HSPA, or the U.S. Department of Defense. Always verify current exam fees, policies, and score requirements with the official testing administrator.
