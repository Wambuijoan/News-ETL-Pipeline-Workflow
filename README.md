# News ETL Pipeline

A modular **Extract–Transform–Load (ETL)** pipeline built in Python that pulls news data, transforms it, and loads it into a structured destination for analysis — a hands-on demonstration of core data engineering fundamentals.

## Overview
This project simulates a real-world data engineering workflow: pulling data from a source, applying transformation logic to make it analysis-ready, and loading it into a target destination on a repeatable pipeline. 
It's structured to reflect production-style separation of concerns rather than a single monolithic script.

## Tools used
- **Python**
- **Pandas**
- Modular pipeline design (`extract.py` → `transform.py` → `load.py`, orchestrated by `pipeline.py`)

## Architecture
```
main.py          → entry point, runs the pipeline
pipeline.py       → orchestrates extract → transform → load
extract.py        → pulls raw news data from [source — add API/site name]
transform.py       → cleans and reshapes the data
load.py           → writes the processed data to [destination — add DB/CSV/etc.]
requirements.txt   → project dependencies
```

## What I did
- Designed a modular pipeline architecture (separating extract/transform/load into independent, testable stages)
- Built data extraction logic to pull news data from [https://newsapi.org/]
- Implemented transformation logic to clean, structure, and standardize records
- Loaded processed data into PostgreSQL

## How to Run
```bash
git clone https://github.com/Wambuijoan/News-ETL-Pipeline-Workflow.git
cd News-ETL-Pipeline-Workflow
pip install -r requirements.txt
python main.py
```
