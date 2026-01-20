from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime
from crawl import crawl_website
from extract import extract_sections
from transform import transform_to_records
from aggregate import compute_metrics
import glob
import json
import os

websites = ["https://example.com", "https://httpbin.org"]

def crawl_task():
    for site in websites:
        crawl_website(site)

def extract_task():
    os.makedirs("processed_data", exist_ok=True)

    for file in glob.glob("raw_data/*.html"):
        with open(file, "r", encoding="utf-8") as f:
            html = f.read()

        sections = extract_sections(html)

        records = transform_to_records(
            url=file.split("/")[-1].replace(".html", ""),
            sections=sections,
            crawl_time=datetime.utcnow().isoformat()
        )

        out_file = f"processed_data/{os.path.basename(file).replace('.html', '.json')}"
        with open(out_file, "w", encoding="utf-8") as f:
            json.dump(records, f, indent=2)

def aggregate_task():
    os.makedirs("metrics", exist_ok=True)
    all_records = []

    for file in glob.glob("processed_data/*.json"):
        with open(file, "r", encoding="utf-8") as f:
            all_records.extend(json.load(f))

    metrics = compute_metrics(all_records)

    with open("metrics/summary.json", "w") as f:
        json.dump(metrics, f, indent=2)

with DAG(
    dag_id="website_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule="@daily",   # ✅ FIXED
    catchup=False,
    tags=["web", "etl"]
) as dag:

    crawl = PythonOperator(
        task_id="crawl_websites",
        python_callable=crawl_task
    )

    extract_transform = PythonOperator(
        task_id="extract_transform",
        python_callable=extract_task
    )

    aggregate = PythonOperator(
        task_id="aggregate_metrics",
        python_callable=aggregate_task
    )

    crawl >> extract_transform >> aggregate
