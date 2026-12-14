CREATE DATABASE IF NOT EXISTS bangtea_db
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE bangtea_db;

CREATE TABLE nguoi_dung (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    ho_ten VARCHAR(100) NOT NULL,
    so_dien_thoai VARCHAR(15) NOT NULL UNIQUE,
    mat_khau VARCHAR(255) NOT NULL,
    dia_chi VARCHAR(255),
    vai_tro ENUM('KHACH_HANG', 'NHAN_VIEN', 'QUAN_LY') DEFAULT 'KHACH_HANG',
    ngay_tao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE danh_muc (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    ten_danh_muc VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE san_pham (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    danh_muc_id BIGINT NOT NULL,
    ten_san_pham VARCHAR(150) NOT NULL,
    gia_goc DECIMAL(10, 0) NOT NULL,
    hinh_anh VARCHAR(255),
    trang_thai ENUM('CON_HANG', 'HET_HANG') DEFAULT 'CON_HANG',
    FOREIGN KEY (danh_muc_id) REFERENCES danh_muc(id)
);

CREATE TABLE size (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    ten_size VARCHAR(20) NOT NULL UNIQUE,
    phu_thu DECIMAL(10, 0) NOT NULL DEFAULT 0
);

CREATE TABLE topping (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    ten_topping VARCHAR(100) NOT NULL UNIQUE,
    gia_topping DECIMAL(10, 0) NOT NULL DEFAULT 0,
    con_hang BOOLEAN DEFAULT TRUE
);

CREATE TABLE don_hang (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    nguoi_dung_id BIGINT NOT NULL,
    ten_nguoi_nhan VARCHAR(100) NOT NULL,
    sdt_nguoi_nhan VARCHAR(15) NOT NULL,
    dia_chi_giao VARCHAR(255),
    hinh_thuc_nhan ENUM('GIAO_HANG', 'TU_DEN_LAY') DEFAULT 'GIAO_HANG',
    thanh_toan ENUM('TIEN_MAT', 'CHUYEN_KHOAN') DEFAULT 'TIEN_MAT',
    tong_tien DECIMAL(12, 0) NOT NULL,
    trang_thai ENUM('CHO_XAC_NHAN', 'DANG_PHA_CHE', 'DANG_GIAO', 'HOAN_THANH', 'DA_HUY') DEFAULT 'CHO_XAC_NHAN',
    ghi_chu VARCHAR(255),
    ngay_dat TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (nguoi_dung_id) REFERENCES nguoi_dung(id)
);

CREATE TABLE chi_tiet_don_hang (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    don_hang_id BIGINT NOT NULL,
    san_pham_id BIGINT NOT NULL,
    size_id BIGINT NOT NULL,
    muc_duong VARCHAR(20) NOT NULL,
    muc_da VARCHAR(20) NOT NULL,
    so_luong INT NOT NULL DEFAULT 1,
    don_gia_tai_thoi_diem DECIMAL(10, 0) NOT NULL,
    ghi_chu_ly VARCHAR(255),
    FOREIGN KEY (don_hang_id) REFERENCES don_hang(id) ON DELETE CASCADE,
    FOREIGN KEY (san_pham_id) REFERENCES san_pham(id),
    FOREIGN KEY (size_id) REFERENCES size(id)
);

CREATE TABLE chi_tiet_topping (
    chi_tiet_don_hang_id BIGINT NOT NULL,
    topping_id BIGINT NOT NULL,
    gia_topping_tai_thoi_diem DECIMAL(10, 0) NOT NULL,
    PRIMARY KEY (chi_tiet_don_hang_id, topping_id),
    FOREIGN KEY (chi_tiet_don_hang_id) REFERENCES chi_tiet_don_hang(id) ON DELETE CASCADE,
    FOREIGN KEY (topping_id) REFERENCES topping(id)
);