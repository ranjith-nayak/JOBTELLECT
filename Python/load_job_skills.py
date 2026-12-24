import pandas as pd
from config import DATA_DIR, engine

df = pd.read_csv(
    DATA_DIR / "jobs" / "job_skills.csv"
)

print("Loading job skills into MySQL...")

df.to_sql(
    "job_skills",
    con=engine,
    if_exists="append",
    index=False
)

print("Job skills loaded successfully!")