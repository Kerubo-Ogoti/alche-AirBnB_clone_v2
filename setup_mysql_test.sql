-- Prepare the test database and user
-- Create the test database
CREATE DATABASE IF NOT EXISTS hbnb_test_db;
-- Create the test user
CREATE USER IF NOT EXISTS 'hbnb_test'@'localhost' IDENTIFIED BY 'hbnb_test_pwd';
-- Grant test database privileges
GRANT ALL PRIVILEGES ON hbnb_test_db.* TO 'hbnb_test'@'localhost';
-- Grant read-only performance schema privileges
GRANT SELECT ON performance_schema.* TO 'hbnb_test'@'localhost';
-- Reload privilege tables
FLUSH PRIVILEGES;
