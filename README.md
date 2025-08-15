# Royal Enclave Hotel Booking System 🏨

## About

This is a Python command-line application to book rooms at the Royal Enclave hotel.  
It features:

- Displaying hotel info and room options
- Taking user booking details with input validation
- Storing bookings in a MySQL database
- Generating room details CSV files dynamically

---

## Requirements

- Python 3
- MySQL server installed and running
- Python package: `mysql-connector-python` (install with `pip install mysql-connector-python`)

---

## Setup Instructions

1. Run the `setup.sql` file in your MySQL client to create the required database tables.
2. Create a file named `config.py` in the project folder with your MySQL credentials:
```python
db_config = {
    "host": "localhost",
    "user": "your_mysql_username",
    "password": "your_mysql_password",
    "database": "your_database_name"
}
```
3. Install the required Python package (if you haven’t already):
```
pip install mysql-connector-python
```
4. Run the program:
```
python hotel_dbconnect.py
```

---

## Notes
- This project demonstrates key Python programming concepts, including file handling, user input validation, and database connectivity.
- The `config.py` file and generated CSV files are excluded from the repository for security and practicality.

---

Thank you for reading!