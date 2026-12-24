<div align="center">

# JOBTELLECT

### What 123,000 job posts say about skills, pay and hiring.

A job market analysis built with Python, MySQL and Power BI.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge)

</div>

---

<img src="Assets/Screenshots/Screenshot%202026-06-14%20131846.png" alt="JOBTELLECT overview dashboard with job, company and skill totals" width="100%">

**Watch:** [full walkthrough](https://youtu.be/E0gP2z-rtiQ)

## The question

Which skills are companies asking for, and do the most wanted ones pay the most?

## What the data says

| Finding | Detail |
|---|---|
| **Most in demand** | Information Technology, in 26,137 job posts |
| **Best paid** | Product Management, at a $149,000 median a year |
| **The surprise** | Product Management ranks only 27th of 35 skill groups for demand |
| **Strong on both** | Engineering and Information Technology |

Pay figures use the midpoint of yearly salaries in US dollars, for skill groups with at least 100 listed salaries.

## The data

| | Rows |
|---|---:|
| Job posts | 123,849 |
| Job and skill pairs | 213,768 |
| Companies | 24,473 |
| Salary records | 40,785 |

The records date from April 2024. The main `postings.csv` file is too large for this repository, so the scripts that need it expect it at `Data/postings.csv`. The other files are included.

## How it works

```mermaid
flowchart LR
    A["CSV files"] --> B["Python checks the data"]
    B --> C[("MySQL")]
    C --> D["SQL analysis"]
    D --> E["Power BI dashboards"]
```

## The dashboards

| Skills | Location |
|:---:|:---:|
| <img src="Assets/Screenshots/Screenshot%202026-06-14%20131859.png" alt="Skills dashboard"> | <img src="Assets/Screenshots/Screenshot%202026-06-14%20131932.png" alt="Location dashboard"> |

## Run it yourself

You need Python 3.10 or newer and a running MySQL server with an empty `jobtellect` database.

```bash
git clone https://github.com/ranjith-nayak/JOBTELLECT.git
cd JOBTELLECT
pip install -r requirements.txt
```

Copy `.env.example` to `.env`, add your MySQL password, put `postings.csv` in `Data/`, then run:

```bash
python Python/etl_pipeline.py
```

The analysis queries are in `SQL/`.

## Project structure

```text
JOBTELLECT/
├── Python/    Validation and loading scripts
├── SQL/       Exploration, analytics and insight queries
├── Data/      Companies, jobs and mapping files
├── Docs/      Schema design, ER diagram and notes
├── Reports/   Full project documentation
└── Assets/    Screenshots and icons
```

## Limitations

- Salaries are listed by the hour, month and year. The dashboard's salary page does not yet convert them to one unit, so use the figures above for pay.
- Only some posts list a salary, so pay figures describe those posts and not the whole market.
- The data covers one period, so it shows a snapshot and not a trend.

## Author

**Ranjith A R** · [GitHub](https://github.com/ranjith-nayak) · [LinkedIn](https://www.linkedin.com/in/ranjith-a-r) · [Portfolio](https://ranjith-a-r.vercel.app)

Licensed under [Apache 2.0](LICENSE).
