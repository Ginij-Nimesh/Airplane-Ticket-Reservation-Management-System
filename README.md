# ✈️ Airplane Ticket Reservation Management System

A Class XII Computer Science project (2025): A console-based **Python** and **MySQL** application for managing airline ticket bookings, food orders, luggage charges, and customer records.

---

## 📋 Table of Contents
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Database Setup (MySQL)](#-database-setup-mysql)
- [Installation & Usage](#-installation--usage)
- [Pricing Structure](#-pricing-structure)
- [Project Files](#-project-files)

---

## ✨ Features
1. **Customer Registration (`register_cust`)**: Store passenger details (Name, Address, Journey Date, Destination, and Unique ID) directly into the MySQL database.
2. **Update Passenger Details (`update_data`)**: Search and update existing customer records using their Unique ID (`uid`).
3. **Class Selection & Ticket Billing (`view_classtype` & `t_price`)**: View available flight classes from the database and calculate total ticket fare based on passenger count.
4. **In-Flight Food Ordering (`food_menu`)**: Browse an 11-item Veg and Non-Veg menu from MySQL, choose quantities, and automatically calculate the food bill.
5. **Luggage Rate & Billing (`bill_luggage`)**: Check luggage pricing tiers or calculate charges based on luggage weight (Rs. 1,000 per kg).
6. **Complete Receipt Generation (`details`)**: Fetch customer details via Unique ID and print an itemized final bill combining ticket, food, and luggage costs.

---

## 🛠️ Tech Stack
* **Language**: Python 3.x
* **Database**: MySQL
* **Connector Library**: `mysql-connector-python`

---

## 🗄️ Database Setup (MySQL)

Before running the Python script, open your MySQL client and run the following commands to create the `project` database and its required tables:

```sql
CREATE DATABASE project;
USE project;

-- 1. Customer Data Table
CREATE TABLE data (
    custname VARCHAR(50),
    addr VARCHAR(100),
    journeydate VARCHAR(20),
    destination VARCHAR(50),
    uid INT PRIMARY KEY
);

-- 2. Flight Class Types Table
CREATE TABLE classtype (
    s_no INT PRIMARY KEY,
    type VARCHAR(30),
    price INT
);

INSERT INTO classtype VALUES
(1, 'First', 6000),
(2, 'Business', 4000),
(3, 'Economy', 2000);

-- 3. Food Menu Table
CREATE TABLE food (
    s_no INT PRIMARY KEY,
    type VARCHAR(20),
    itemname VARCHAR(50),
    price INT
);

INSERT INTO food VALUES
(1, 'Veg', 'Tea', 30),
(2, 'Veg', 'Coffee', 40),
(3, 'Veg', 'Coldrink', 40),
(4, 'Veg', 'Milk', 20),
(5, 'Veg', 'Samosa', 20),
(6, 'Veg', 'Noodles', 50),
(7, 'Veg', 'Sandwich', 20),
(8, 'Veg', 'Kachori', 20),
(9, 'Veg', 'Veg Thali', 250),
(10, 'Non Veg', 'Non Veg Thali', 250),
(11, 'Non Veg', 'Mix Thali', 300);

-- 4. Luggage Rates Table
CREATE TABLE luggage (
    weight INT,
    rate INT
);

INSERT INTO luggage VALUES
(1, 1000),
(5, 5000),
(10, 10000);
```

---

## 🚀 Installation & Usage

1. **Clone the repository**
   ```bash
   git clone https://github.com/Ginij-Nimesh/Airplane-Ticket-Reservation-Management-System
   cd Airplane-Ticket-Reservation-Management-System
   ```

2. **Install the MySQL connector**
   ```bash
   pip install mysql-connector-python
   ```

3. **Configure Database Credentials**
   Update the connection credentials in your `.py` file if your local MySQL password differs from the default:
   ```python
   mydb = m.connect(
       host="localhost",
       user="root",
       password="your_mysql_password",
       database="project"
   )
   ```

4. **Run the Application**
   ```bash
   python main.py
   ```

---

## 💰 Pricing Structure

| Category | Options / Details | Rate (INR) |
| :--- | :--- | :--- |
| **Flight Class** | First Class / Business Class / Economy Class | Rs. 6,000 / Rs. 4,000 / Rs. 2,000 per passenger |
| **Food Menu** | Beverages & Snacks (Items 1–8) | Rs. 20 – Rs. 50 |
| **Food Menu** | Thalis (Veg, Non-Veg, Mix) | Rs. 250 – Rs. 300 |
| **Luggage** | Weight-based calculation | Rs. 1,000 per kg |

---

## 📂 Project Files
* `main.py` — Complete Python source code.
* `Code.pdf` — PDF copy of the Python source code.
* `Table.png` — MySQL database tables and sample data output.
