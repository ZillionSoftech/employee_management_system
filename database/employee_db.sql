-- ============================================================
-- employee_db.sql
-- Creates the database and the employees table used by the
-- Employee Management System.
-- ============================================================

CREATE DATABASE IF NOT EXISTS employee_management
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE employee_management;

CREATE TABLE IF NOT EXISTS employees (
    emp_id          INT AUTO_INCREMENT PRIMARY KEY,
    first_name      VARCHAR(50)  NOT NULL,
    last_name       VARCHAR(50)  NOT NULL,
    email           VARCHAR(100) NOT NULL UNIQUE,
    phone           VARCHAR(20)  NOT NULL,
    department      VARCHAR(50)  NOT NULL,
    designation     VARCHAR(50)  NOT NULL,
    gender          ENUM('Male', 'Female', 'Other') DEFAULT 'Other',
    date_of_joining DATE         NOT NULL,
    salary          DECIMAL(10, 2) NOT NULL DEFAULT 0.00,
    address         VARCHAR(255),
    status          ENUM('Active', 'Inactive') DEFAULT 'Active',
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                     ON UPDATE CURRENT_TIMESTAMP
);

-- Helpful index for searching by name / department
CREATE INDEX idx_employee_name ON employees (first_name, last_name);
CREATE INDEX idx_employee_department ON employees (department);

-- ------------------------------------------------------------
-- Sample seed data (optional) - comment out if not needed
-- ------------------------------------------------------------
INSERT INTO employees
    (first_name, last_name, email, phone, department, designation,
     gender, date_of_joining, salary, address, status)
VALUES
    ('Aarav', 'Sharma', '[email protected]', '9876543210', 'IT', 'Software Engineer',
     'Male', '2023-01-15', 55000.00, 'Panipat, Haryana', 'Active'),
    ('Isha', 'Verma', '[email protected]', '9876543211', 'HR', 'HR Manager',
     'Female', '2021-06-01', 65000.00, 'Delhi', 'Active'),
    ('Rohan', 'Gupta', '[email protected]', '9876543212', 'Finance', 'Accountant',
     'Male', '2022-03-20', 48000.00, 'Chandigarh', 'Active')
ON DUPLICATE KEY UPDATE email = VALUES(email);
