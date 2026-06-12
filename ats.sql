CREATE DATABASE ats_db;

USE ats_db;

CREATE TABLE candidates(
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(20),
    skills TEXT,
    resume_file VARCHAR(255),
    ats_score FLOAT DEFAULT 0
);

CREATE TABLE jobs(
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255),
    description TEXT
);

USE ats_db;
SHOW TABLES;


-- ADD COLUMN ats_score INT DEFAULT 0,


DESC candidates;

DESCRIBE candidates;

ALTER TABLE candidates
ADD status VARCHAR(50) DEFAULT 'Applied';

ALTER TABLE candidates
ADD status VARCHAR(50) DEFAULT 'Applied';
