/*
	Project: Cologne Housing Market Analysis
	Step: Data Engineering & ETL
	Description: Loading raw scraped data, cleaning outliers, and extracting location features.
*/

-- 1. Database Setup
-- Creating a dedicated schema for the project
CREATE SCHEMA IF NOT EXISTS cologne_housing;
USE cologne_housing;


-- 2. Table Structure
-- Defining the table with precise data types (DECIMAL for calculations)
CREATE TABLE property_listings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    price_eur DECIMAL(10, 2),    -- Price in Euro
    area_m2 DECIMAL(10, 2),      -- Living area in square meters
    rooms DECIMAL(10, 1),        -- Number of rooms (supports half-rooms like 2.5)
    location VARCHAR(255),       -- Full raw address string
    link TEXT,                   -- URL to the listing
    district_name VARCHAR(100)   -- To be extracted later
);


-- 3. Bulk Data Import
-- Enabling local file loading to import the CSV dataset
SET GLOBAL local_infile = 1;

-- Loading raw data from the scraped CSV file
-- Note: Replace the file path with your actual local path
LOAD DATA LOCAL INFILE 'path/to/your/directory/cologne_housing.csv'
INTO TABLE property_listings
CHARACTER SET utf8mb4        -- Supporting German characters (e.g., ü, ö)
FIELDS TERMINATED BY ','     
ENCLOSED BY '"'              -- Handling addresses that contain commas
LINES TERMINATED BY '\n'    
IGNORE 1 ROWS                -- Skipping the CSV header row
(price_eur, area_m2, rooms, location, link);

SET GLOBAL local_infile = 0;

-- Verification: Quick check to ensure data loaded correctly
SELECT * FROM property_listings LIMIT 10;


-- 4. Data Cleaning (Outlier Removal)
-- Removing unrealistic data points to avoid skewing the analysis
SET SQL_SAFE_UPDATES = 0;

-- Logic: Prices under 200€ or Area under 10m² are likely errors or parking spaces
DELETE FROM property_listings 
WHERE price_eur < 200 OR area_m2 < 10;


-- 5. Feature Engineering: District Extraction
-- The raw 'location' column contains full addresses (e.g., "Street, District, City").
-- We need to extract just the 'District' name for grouping.

UPDATE property_listings
SET district_name = TRIM(
    REPLACE(
        -- Logic: Take the text between the last two commas
        SUBSTRING_INDEX(SUBSTRING_INDEX(location, ',', -2), ',', 1), 
        '(Ortsteil)', '' -- Clean up administrative suffixes
    )
);

-- Handling edge cases where extraction failed or format was non-standard
UPDATE property_listings
SET district_name = 'Other'
WHERE district_name LIKE '%Köln%' OR district_name = '' OR district_name IS NULL;


-- 6. Final Analysis & Aggregation
-- Grouping by district to find the most expensive areas
-- Filtering out districts with low data points (>5) for better statistical accuracy
SELECT 
    district_name, 
    COUNT(*) AS count, 
    ROUND(AVG(price_eur), 0) AS avg_price,
    ROUND(AVG(area_m2), 0) AS avg_area
FROM property_listings
GROUP BY district_name
HAVING count > 5
ORDER BY avg_price DESC;