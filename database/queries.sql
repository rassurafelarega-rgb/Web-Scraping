-- Bind parameters using cursor.execute(sql, params); never interpolate user input.
-- Search example: bind make twice, model twice, then min/max price and year values.
SELECT vehicle_id,make,model,year,price_etb,mileage_km,location,source_name,source_url
FROM vehicles
WHERE (%s='' OR make LIKE CONCAT('%%',%s,'%%'))
 AND (%s='' OR model LIKE CONCAT('%%',%s,'%%'))
ORDER BY collected_at DESC LIMIT 100;

-- Asking-price summaries; explain sample-size limitations.
SELECT make,COUNT(*) AS listing_count,AVG(price_etb) AS mean_asking_price_etb,
 MIN(price_etb) AS min_asking_price_etb,MAX(price_etb) AS max_asking_price_etb
FROM vehicles WHERE price_etb IS NOT NULL GROUP BY make HAVING COUNT(*)>=3;

-- Source coverage and missingness.
SELECT source_name,COUNT(*) AS records,SUM(price_etb IS NOT NULL) AS with_price,
 SUM(year IS NOT NULL) AS with_year,SUM(mileage_km IS NOT NULL) AS with_mileage
FROM vehicles GROUP BY source_name ORDER BY records DESC;
