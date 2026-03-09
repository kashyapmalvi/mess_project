# Mess Management System

A Mess Management System that helps manage student mess operations such as attendance tracking, billing management, and report generation.

This project includes an **Admin feature that allows downloading billing and attendance reports in CSV or PDF format**, making record management easier and more organized.

---

## Features

### User Features

* View mess attendance
* View billing details
* Track personal mess usage

### Admin Features

* Manage student attendance
* Manage billing records
* Generate reports
* Download reports in **CSV** format
* Download reports in **PDF** format

---

## Report Generation

Admins can download the following reports:

### 1. Attendance Report

Contains:

* Student Name
* Student ID
* Date
* Attendance Status

Formats available:

* CSV
* PDF

### 2. Billing Report

Contains:

* Student Name
* Student ID
* Total Meals
* Total Amount
* Billing Period

Formats available:

* CSV
* PDF

---

## Technologies Used

* **Frontend:** HTML, CSS, JavaScript
* **Backend:** Java
* **Database:** MySQL
* **Libraries:**

  * OpenCSV (for CSV generation)
  * iText / PDFBox (for PDF generation)

---

## Project Structure

```
mess-management-system
│
├── src
│   ├── controllers
│   ├── models
│   ├── services
│   └── utils
│
├── database
│   └── schema.sql
│
├── reports
│   └── generated files
│
└── README.md
```

---

## Installation

1. Clone the repository

```
git clone https://github.com/yourusername/mess-management-system.git
```

2. Navigate to the project folder

```
cd mess-management-system
```

3. Configure database credentials.

4. Run the project using your IDE or terminal.

---

## Usage

1. Login as **Admin**
2. Navigate to the **Reports Section**
3. Select:

   * Attendance Report
   * Billing Report
4. Choose format:

   * CSV
   * PDF
5. Click **Download**

The report will be generated and downloaded automatically.

---

## Future Improvements

* Monthly analytics dashboard
* Automated billing calculations
* Email report delivery
* Role-based authentication
* Mobile responsive UI

---

## Author

Mihir Bhatt

---

