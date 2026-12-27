# Week 8 - Task 4: Upsert Data Synchronization

## 1. Overview

This project implements a reliable customer data synchronization
pipeline using Python and PostgreSQL.

It supports:
- Insert new customer records.
- Update changed customer records.
- Skip unchanged customer records.
- SHA-256 hash-based change detection.
- Dead-letter storage for invalid records.
- Retry and recovery of failed records.
- Database synchronization reporting.

## 2. Technology Stack

- Python 3.12
- PostgreSQL 18
- SQLAlchemy
- psycopg2
- pandas
- python-dotenv
- pytest

## 3. Project Structure

```text
Task4_Upsert_Data_Sync/
|
+-- app/
|   +-- database.py
|   +-- models.py
|   +-- init_db.py
|   +-- generate_data.py
|   +-- upsert_service.py
|   +-- dead_letter_service.py
|   +-- sync_report.py
|   +-- run_sync.py
|
+-- data/
|   +-- customers.json
|
+-- logs/
+-- sql/
+-- tests/
|   +-- test_upsert.py
|   +-- test_dead_letter.py
|
+-- .env
+-- README.md
