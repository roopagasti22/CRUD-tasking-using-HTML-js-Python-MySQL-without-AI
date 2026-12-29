CREATE DATABASE IF NOT EXISTS `CRUD python`
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

USE `CRUD python`;

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    firstname VARCHAR(100) NOT NULL,
    lastname VARCHAR(100) NOT NULL,
    emailid VARCHAR(255) NOT NULL,
    password VARCHAR(255) NOT NULL,
    UNIQUE KEY unique_email (emailid)
);
