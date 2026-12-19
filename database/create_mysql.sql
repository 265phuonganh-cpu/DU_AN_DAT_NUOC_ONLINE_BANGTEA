-- Chạy script này trong MySQL Workbench khi muốn chuyển từ SQLite sang MySQL 8.
-- Các bảng sẽ được SQLAlchemy tự động tạo khi khởi động server lần đầu.
CREATE DATABASE IF NOT EXISTS bangtea_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

CREATE USER IF NOT EXISTS 'bangtea'@'localhost' IDENTIFIED BY 'doi_mat_khau';
GRANT ALL PRIVILEGES ON bangtea_db.* TO 'bangtea'@'localhost';
FLUSH PRIVILEGES;