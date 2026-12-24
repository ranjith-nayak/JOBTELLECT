import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

STEPS = [
    ("Validating data", "validate.py"),
    ("Loading jobs", "load_jobs.py"),
    ("Loading job skills", "load_job_skills.py"),
]

print("JOBTELLECT ETL PIPELINE STARTED")

for number, (label, script) in enumerate(STEPS, start=1):
    print(f"\nStep {number}: {label}...")
    # check=True stops the pipeline as soon as a step fails.
    subprocess.run([sys.executable, str(HERE / script)], check=True)

print("\nETL PIPELINE COMPLETED SUCCESSFULLY")
