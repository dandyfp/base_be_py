-- Initial MySQL setup script
-- This file is automatically executed when MySQL container starts

-- Create database if not exists
CREATE DATABASE IF NOT EXISTS fastapi_db 
CHARACTER SET utf8mb4 
COLLATE utf8mb4_unicode_ci;

USE fastapi_db;

-- Set timezone
SET time_zone = '+00:00';

-- Grant privileges (if using non-root user)
-- GRANT ALL PRIVILEGES ON fastapi_db.* TO 'user'@'%';
-- FLUSH PRIVILEGES;