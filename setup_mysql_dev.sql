-- Prepare the development database and user
-- Create the development database
CREATE DATABASE IF NOT EXISTS hbnb_dev_db;
-- Create the development user
CREATE USER IF NOT EXISTS 'hbnb_dev'@'localhost' IDENTIFIED BY 'hbnb_dev_pwd';
-- Grant development database privileges
GRANT ALL PRIVILEGES ON hbnb_dev_db.* TO 'hbnb_dev'@'localhost';
-- Grant read-only performance schema privileges
GRANT SELECT ON performance_schema.* TO 'hbnb_dev'@'localhost';
-- Reload privilege tables
FLUSH PRIVILEGES;
