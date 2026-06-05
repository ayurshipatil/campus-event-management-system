CREATE DATABASE IF NOT EXISTS campus_portal_db;
USE campus_portal_db;

-- Admin User (Password is 'admin123' hashed)
INSERT INTO users (name, email, password_hash, role) 
VALUES ('System Admin', 'admin@campus.edu', 'pbkdf2:sha256:600000$8y...', 'Admin');

-- Sample Venues
INSERT INTO venues (name, building, capacity, is_available) 
VALUES ('Main Auditorium', 'Block A', 500, 1),
       ('Seminar Hall 1', 'Block C', 50, 1);

-- Sample Equipment
INSERT INTO equipment (name, total_qty, available_qty, status) 
VALUES ('Projector', 10, 10, 'Available'),
       ('Wireless Mic', 20, 20, 'Available');