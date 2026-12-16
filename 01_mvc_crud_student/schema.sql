-- Run this once in MySQL before starting the program:
--   mysql -u root -p < schema.sql

CREATE DATABASE IF NOT EXISTS college;

USE college;

CREATE TABLE IF NOT EXISTS students (
    id     INT PRIMARY KEY AUTO_INCREMENT,
    name   VARCHAR(100) NOT NULL,
    email  VARCHAR(100) NOT NULL UNIQUE,
    age    INT,
    course VARCHAR(50)
);
