-- E-CAR INTEL starter schema for MySQL 8.x. Structure only; no fake rows.
CREATE DATABASE IF NOT EXISTS ecar_intel CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
USE ecar_intel;
CREATE TABLE IF NOT EXISTS sources (
 source_id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
 source_name VARCHAR(120) NOT NULL,
 base_url VARCHAR(500) NOT NULL UNIQUE,
 access_status ENUM('pending_review','approved','rejected','permission_required') NOT NULL DEFAULT 'pending_review',
 terms_checked_at DATETIME NULL, robots_checked_at DATETIME NULL,
 permission_reference VARCHAR(500) NULL, notes TEXT NULL,
 created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS collection_runs (
 run_id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
 source_id BIGINT UNSIGNED NOT NULL,
 collection_method ENUM('static_html','dynamic_browser','api','manual_authorized') NOT NULL,
 started_at DATETIME NOT NULL, finished_at DATETIME NULL,
 records_seen INT UNSIGNED NOT NULL DEFAULT 0,
 records_saved INT UNSIGNED NOT NULL DEFAULT 0,
 records_failed INT UNSIGNED NOT NULL DEFAULT 0,
 status ENUM('started','completed','partial','stopped') NOT NULL DEFAULT 'started',
 stop_reason VARCHAR(500) NULL, log_path VARCHAR(500) NULL,
 KEY idx_runs_source_started(source_id,started_at),
 CONSTRAINT fk_runs_source FOREIGN KEY(source_id) REFERENCES sources(source_id)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS vehicles (
 vehicle_id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
 source_id BIGINT UNSIGNED NOT NULL, run_id BIGINT UNSIGNED NULL,
 source_listing_id VARCHAR(190) NULL, source_name VARCHAR(120) NOT NULL,
 source_url VARCHAR(1000) NOT NULL,
 make VARCHAR(100) NULL, model VARCHAR(150) NULL, year SMALLINT UNSIGNED NULL,
 price_etb DECIMAL(16,2) NULL, mileage_km INT UNSIGNED NULL,
 fuel_type VARCHAR(60) NULL, transmission VARCHAR(60) NULL,
 condition_label VARCHAR(80) NULL, location VARCHAR(160) NULL,
 listing_date DATE NULL, collected_at DATETIME NOT NULL,
 listing_completeness DECIMAL(5,2) NULL,
 vehicle_age_years SMALLINT UNSIGNED NULL, annual_mileage_km DECIMAL(12,2) NULL,
 raw_record_hash CHAR(64) NULL,
 created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
 UNIQUE KEY uq_source_listing(source_id,source_listing_id),
 KEY idx_vehicle_make_model(make,model), KEY idx_vehicle_price_year(price_etb,year),
 KEY idx_vehicle_location(location), KEY idx_vehicle_collected(collected_at),
 CONSTRAINT fk_vehicle_source FOREIGN KEY(source_id) REFERENCES sources(source_id),
 CONSTRAINT fk_vehicle_run FOREIGN KEY(run_id) REFERENCES collection_runs(run_id),
 CONSTRAINT chk_price_nonnegative CHECK(price_etb IS NULL OR price_etb >= 0),
 CONSTRAINT chk_mileage_nonnegative CHECK(mileage_km IS NULL OR mileage_km >= 0),
 CONSTRAINT chk_completeness_range CHECK(listing_completeness IS NULL OR (listing_completeness BETWEEN 0 AND 100))
) ENGINE=InnoDB;
-- Preserve raw source extracts unchanged outside the database.
