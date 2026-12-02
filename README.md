# Daily Payment Matching & Refund Alert Tool

## Project Overview
An automated payment reconciliation application developed for PayPulse Commerce to match payment gateway transactions with bank settlement records.

## Business Problem
PayPulse Commerce processes approximately 15,000 daily transactions across 250 merchants. Manual reconciliation takes around 6 hours daily because of missing transactions, duplicate entries, delayed refunds and midnight date-cutoff differences.

## Proposed Solution
This application automates payment reconciliation by comparing gateway orders with bank settlement records.

## Technology Stack
- Python – Backend logic and transaction matching.
- SQLite – Persistent data storage.
- Streamlit – Interactive dashboard.

## Version 1.0 Features
1. Upload gateway and bank settlement CSV files.
2. Match transactions using Transaction ID and amount.
3. Categorize unmatched transactions.
4. Identify pending refunds and midnight cutoff differences.
5. Prevent duplicate file processing.
6. Generate merchant-wise reconciliation summaries.
7. Persist reconciliation records across application restarts.

## Project Structure
- app.py – Streamlit application.
- reconciliation.py – Transaction matching engine.
- database.py – Database operations.
- validation.py – Input validation.
- data/ – Sample CSV files.
- database/ – SQLite database storage.
- TECH_CHOICES.md – Technology selection justification.

## Project Status
Version 1.0 – Development in progress.