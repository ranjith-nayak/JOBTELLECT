import pandas as pd
from config import DATA_DIR, engine

df = pd.read_csv(
    DATA_DIR / "postings.csv",
    low_memory=False
)

jobs_df = df[
    [
        "job_id",
        "company_name",
        "title",
        "description",
        "location",
        "min_salary",
        "med_salary",
        "max_salary",
        "currency",
        "pay_period",
        "formatted_work_type",
        "applies",
        "remote_allowed",
        "listed_time",
        "posting_domain",
        "sponsored",
        "formatted_experience_level"
    ]
]

print("Loading jobs into MySQL...")

jobs_df.to_sql(
    "jobs",
    con=engine,
    if_exists="append",
    index=False
)

print("Jobs loaded successfully!")