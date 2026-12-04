# 🎓 St. Philomena College — College Enquiry Chatbot

A web-based AI chatbot for St. Philomena College (Autonomous), Puttur.
Built as per project documents: Synopsis, SRS, SDD, and Detailed Design Document.

---

## 📁 Project Structure

```
chatbot/
├── app.py               # Flask backend + NLP logic
├── intents.json         # All chatbot intents (35+ intents)
├── requirements.txt     # Python dependencies
├── README.md            # This file
└── templates/
    └── index.html       # Frontend (HTML + CSS + JS)
```

---

## 🛠️ Technology Stack

| Layer       | Technology                         |
|-------------|-------------------------------------|
| Frontend    | HTML5, CSS3, JavaScript             |
| Backend     | Python 3.x, Flask                  |
| NLP         | NLTK (tokenization, lemmatization)  |
| ML          | scikit-learn (TF-IDF + Cosine Similarity) |
| Database    | JSON (intents.json)                 |
| Server      | Flask Local Server                  |

---

## ⚙️ Setup & Installation

### Step 1 – Clone / Download the project

### Step 2 – Install Python dependencies
```bash
pip install -r requirements.txt
```

### Step 3 – Run the chatbot
```bash
python app.py
```

### Step 4 – Open in browser
Visit: **http://127.0.0.1:5000**

---

## 💬 Intents Covered (35+ intents)

| # | Intent Tag           | Topic                              |
|---|----------------------|------------------------------------|
| 1 | greeting             | Hello / Hi                         |
| 2 | goodbye              | Bye / Exit                         |
| 3 | thanks               | Thank you                          |
| 4 | college_about        | About SPC, History, Founder        |
| 5 | college_location     | Address, Campus Location           |
| 6 | contact_info         | Phone, Email, Contact Details      |
| 7 | ug_courses           | All UG Programme List              |
| 8 | pg_courses           | All PG Programme List              |
| 9 | bca_course           | BCA, BCA AI&ML, BCA Data Analytics |
|10 | bba_course           | BBA, BBA Analytics, BBA Accounting |
|11 | bsc_course           | B.Sc., B.Sc. Data Science          |
|12 | bcom_course          | B.Com Details                      |
|13 | ba_course            | B.A. Details                       |
|14 | bsw_course           | B.S.W. Details                     |
|15 | msc_course           | M.Sc. Physics, Maths, CS           |
|16 | mcom_course          | M.Com Details                      |
|17 | msw_course           | M.S.W. Details                     |
|18 | ma_course            | M.A. Economics, Hindi              |
|19 | admission_process    | How to apply, Steps for admission  |
|20 | admission_eligibility| Marks required, Criteria           |
|21 | fees_general         | Fee structure, Annual fees         |
|22 | scholarship          | Types of scholarships available    |
|23 | hostel               | Boys/Girls hostel, Facilities      |
|24 | library              | Library, Books, Resources          |
|25 | labs_infrastructure  | Labs, Smart class, Facilities      |
|26 | sports               | Grounds, NSS, NCC, Activities      |
|27 | placements           | Placement cell, Salary, Companies  |
|28 | departments          | All departments list               |
|29 | faculty              | Faculty qualifications, Staff      |
|30 | principal            | Principal name                     |
|31 | accreditation        | NAAC, UGC, AICTE, ISO, 3-Star      |
|32 | management           | CBE, Diocese of Mangalore          |
|33 | affiliation          | Mangalore University affiliation   |
|34 | academic_calendar    | Semester dates, Exam schedule      |
|35 | nss_ncc              | NSS, NCC, Scout & Guide            |
|36 | admission_documents  | Required documents list            |
|37 | entrance_exam        | No entrance exam policy            |
|38 | cafeteria            | Canteen / Mess                     |
|39 | transport            | Bus, Route, Distance from Puttur   |
|40 | wifi_internet        | Campus Wi-Fi                       |
|41 | research             | Research centre, PhD               |
|42 | exam_results         | How to check results               |
|43 | vision_mission       | Vision, Mission, Objectives        |
|44 | chatbot_help         | What can you help with             |
|45 | nain_project         | Govt. Innovation project           |
|46 | historical_museum    | Founder's museum                   |
|47 | disabled_facilities  | Ramps, Special facilities          |
|48 | alumni               | Alumni association                 |
|49 | cap_process          | CAP / Online admission portal      |
|50 | college_website      | Website, Online resources          |
|51 | fallback             | Unknown / unrecognized queries     |

---

## 🎨 Design

- **Color Scheme**: Navy Blue (#1a3a6e) + Gold (#c8972a) — matching spcputtur.ac.in
- **Font**: Playfair Display (headings) + Inter (body)
- **Architecture**: Rule-based NLP using TF-IDF vectorization and cosine similarity

---

## 👨‍💻 Developed By

- Bharath B K (U05PH23C0181)
- Dhanush Kashyap P S (U05PH23C0166)
- Theekshan A V (U05PH23C0170)

**Guide**: Mrs. Suraksha S | **HOD**: Dr. Vinayachandra  
Dept. of Computer Science, St. Philomena College (Autonomous), Puttur
