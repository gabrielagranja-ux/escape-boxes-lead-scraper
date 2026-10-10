# 🚀 Escape Boxes Lead Scraper

> Automated corporate lead generation with Selenium, Google Maps and Python, to identify companies that may be interested in team building, corporate gamification and Escape Boxes activities.

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Selenium](https://img.shields.io/badge/Selenium-Automation-green)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-orange)
![Status](https://img.shields.io/badge/Status-Academic%20Prototype-yellow)

---

# 📖 Description

This project was built as a hands-on exercise in automation with Python and Selenium.

Its goal is to reduce the manual work of sales prospecting by automatically identifying companies that may be interested in team building solutions and gamified corporate experiences.

The system searches Google Maps, collects public information about the companies it finds, visits their corporate websites and tries to locate publicly available email addresses to build a structured database.

---

# 💡 Use case

Picture a company that sells gamified corporate experiences, such as Escape Boxes.

Traditionally, sales prospecting involves:

- Searching for companies by hand.
- Opening Google Maps listings.
- Visiting websites one by one.
- Looking for contact emails.
- Copying the data into a spreadsheet.

This can take several hours.

With this project:

- The search is automated.
- Data is consolidated automatically.
- Results are exported to Excel and CSV.
- The sales team can spend more time reaching out and less time searching.

---

# ⚙️ Tech stack

| Technology | Use |
|------------|-----|
| Python | Main language |
| Selenium | Browser automation |
| Google Maps | Initial source of companies |
| Pandas | Data processing |
| OpenPyXL | Excel export |
| Git | Version control |
| GitHub | Repository hosting |

---

# 🏗 Architecture

```text
Google Maps
     │
     ▼
 Selenium
     │
     ▼
 Companies found
     │
     ▼
 Corporate website
     │
     ▼
 Public email extraction
     │
     ▼
 Processing and classification
     │
     ▼
 CSV + Excel
```

---

# 🔍 How it works

## 1. Company search

The system searches Google Maps using predefined categories.

Examples:

- HR consultancies
- Talent consultancies
- People & Culture
- Coworking spaces
- Team building companies

---

## 2. Automated navigation

With Selenium, the script:

- Opens Google Maps.
- Runs the search.
- Scrolls through the results.
- Detects the available listings.

---

## 3. Data extraction

For each company, it tries to get:

- Name
- Corporate website
- Phone number
- Address
- City

---

## 4. Website visit

If the company has a website:

- It is opened automatically.
- Its public content is analyzed.
- Visible email addresses are searched for.

---

## 5. Email classification

The emails found are classified automatically:

### Generic

```text
info@
contacto@
hola@
comercial@
marketing@
rrhh@
```

### Personal

```text
firstname.lastname@
f.lastname@
```

---

## 6. Export

Results are exported automatically to:

```text
leads_escape_boxes_madrid.csv
leads_escape_boxes_madrid.xlsx
```

These files are not uploaded to the repository (they are listed in `.gitignore`) because they may contain real contact data. A fictional sample of the output format is available in `examples/leads_ejemplo.csv`.

---

# 📂 Project structure

```text
escape-boxes-lead-scraper/
│
├── scraper_maps.py
├── README.md
├── requirements.txt
├── .gitignore
│
└── examples/
    └── leads_ejemplo.csv
```

---

# 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/gabrielagranja/escape-boxes-lead-scraper.git
```

Enter the folder:

```bash
cd escape-boxes-lead-scraper
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

### Windows

```bash
.venv\Scripts\activate
```

### Linux / Mac

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# ▶️ Usage

```bash
python scraper_maps.py
```

---

# 📊 Test results

In the tests carried out, the scraper achieved:

| Metric | Result |
|--------|--------|
| Companies detected | 100+ |
| Categories analyzed | 4 |
| Technologies integrated | 5 |
| Export formats | CSV + XLSX |
| Automated navigation | Yes |

*Results may vary depending on changes to Google Maps and on the public information available on each website.*

---

# 🧠 Lessons learned

The project involved working with:

- Selenium WebDriver
- XPath
- Web navigation automation
- Data processing with Pandas
- Exporting structured data
- Git
- GitHub
- Debugging automated processes
- Exception handling
- Responsible web scraping

---

# 🎯 Retrospective

## What worked

- Google Maps automation.
- Corporate data extraction.
- Automatic export.
- Email classification.

## Main challenges

- Dynamic changes in Google Maps.
- Elements loaded with JavaScript.
- Reliable detection of unique listings.
- Limited availability of visible emails.

## Future improvements (V2)

- Lead scoring system.
- CRM integration.
- Automatic detection of contact forms.
- Mailchimp export.
- Segmentation by sector.
- Metrics dashboard.

---

# ⚖️ Ethical and legal considerations

This project was built for educational purposes and technical learning.

The application:

✅ Uses only publicly accessible information.

✅ Does not access private or authenticated areas.

✅ Does not bypass security mechanisms.

✅ Does not perform attacks or exploit vulnerabilities.

Any later use of the data obtained must nevertheless comply with:

- General Data Protection Regulation (GDPR)
- Spanish Organic Law on Data Protection (LOPDGDD)
- Spanish Information Society Services Law (LSSI-CE)
- The terms of use of the platforms consulted

The results should be treated as an aid to commercial research and always require human review before any commercial action.

---

# 📌 Project status

Current version:

```text
v1.0 - Working prototype
```

Implemented features:

- Automatic search on Google Maps.
- Corporate information extraction.
- Data processing.
- CSV export.
- Excel export.

---

# 👩‍💻 Author

Gabriela Granja

Academic project built for the web automation practice with Python and Selenium.
