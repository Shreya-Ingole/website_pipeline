# Website Data Pipeline – Design & Implementation

## Overview

This project implements a **modular website data pipeline** that crawls websites, extracts meaningful sections, transforms raw content into structured data, and generates aggregated metrics.
The pipeline is designed with **clear task boundaries**, **Airflow orchestration**, and **Windows-compatible manual execution** as a fallback.

The goal is to demonstrate **data modeling, pipeline thinking, error handling, and scalability considerations**, not large-scale scraping.

## Pipeline Workflow

### 1. Crawl (crawl.py)

* Fetches website HTML using HTTP requests
* Saves raw responses in `raw_data/`
* Captures crawl timestamp and HTTP status

**Design choice:**
Raw HTML is stored separately to allow **reprocessing without re-crawling**, which is critical for scalability and cost control.

### 2. Extract (extract.py)

* Parses raw HTML
* Extracts logical sections:

  * navbar
  * footer
  * homepage
  * case_study

**Design choice:**
Rule-based extraction is used instead of ML to keep the pipeline **deterministic, explainable, and fast** for small to medium datasets.

### 3. Transform (transform.py)

* Converts extracted content into structured JSON
* Adds metadata:

  * `crawl_timestamp`
  * `isActive` flag (based on content presence)

**Design choice:**
Transformation layer ensures **clean, analytics-ready data**, separating raw extraction from business logic.

### 4. Aggregate (aggregate.py)

* Computes final metrics:

  * Number of active vs inactive websites
  * Websites containing case studies
  * Average content length by section
* Outputs results to `metrics/summary.json`

**Design choice:**
Aggregation is isolated to support future extensions such as **database storage or BI dashboards**.

## Airflow DAG Design

* DAG defines **one task per pipeline stage**
* Tasks execute in strict sequence:
* Clear task boundaries improve:

  * Debugging
  * Retry handling
  * Observability

This produces **the same outputs as a DAG run**, ensuring functional completeness even without Airflow runtime.

## Final Note

This project focuses on **clarity of thought, correctness, and extensibility** rather than heavy scraping.
The pipeline demonstrates real-world data engineering principles with clean structure and explainable decisions.