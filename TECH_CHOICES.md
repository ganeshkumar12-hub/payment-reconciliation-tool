# TECH_CHOICES.md

## Daily Payment Matching & Refund Alert Tool

### 1. Why I Chose These Technologies

**Python – Backend Logic**

I selected Python because it provides simple syntax, built-in CSV handling and SQLite integration. It is suitable for implementing transaction matching, data validation, duplicate detection and discrepancy categorization.

**SQLite – Database**

I selected SQLite because it is lightweight, requires no separate database server and provides persistent storage. It supports SQL queries, primary keys and unique constraints, which are useful for preventing duplicate transaction records.

**Streamlit – Frontend**

I selected Streamlit because it allows me to build an interactive dashboard using Python without requiring a separate frontend framework. It supports CSV uploads, data tables and summary metrics.

### 2. Alternative Technology Considered

I considered MySQL as an alternative to SQLite.

I selected SQLite for Version 1.0 because the application is a prototype with a manageable initial workload. SQLite requires minimal configuration and is easy to deploy.

MySQL would be a better option if the application required multiple concurrent users, frequent simultaneous writes and a larger production environment.

### 3. What Happens If Daily Data Grows 10x?

The current client handles approximately 15,000 transactions daily. If the volume increases to 150,000 transactions per day, the application may experience slower processing and database write contention.

To address this, I would:

- Introduce batch processing for large CSV files.
- Add database indexes on frequently searched columns such as Transaction ID and Merchant ID.
- Optimize SQL queries.
- Use pagination for displaying large reports.
- Consider migrating from SQLite to MySQL or PostgreSQL when concurrent access and scalability requirements increase.

### 4. Conclusion

Python, SQLite and Streamlit provide a simple and practical technology stack for developing Version 1.0 of the payment reconciliation application. The architecture can be extended as transaction volume and business requirements grow.