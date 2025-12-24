CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_daily_session_metrics` AS
SELECT 
  date,
  COUNT(DISTINCT fullVisitorId) AS unique_visitors,
  COUNT(visitId) AS total_sessions,
  SUM(totals.pageviews) AS total_pageviews,
  ROUND(AVG(totals.pageviews), 2) AS avg_pageviews_per_session,
  ROUND(AVG(totals.timeOnSite), 2) AS avg_session_duration_seconds,
  ROUND(AVG(totals.timeOnSite)/60, 2) AS avg_session_duration_minutes
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
GROUP BY 
  date;


CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_daily_bounce_rate` AS
SELECT 
  date,
  COUNT(visitId) AS total_sessions,
  SUM(IF(totals.bounces = 1, 1, 0)) AS bounced_sessions,
  ROUND(SUM(IF(totals.bounces = 1, 1, 0)) / COUNT(visitId) * 100, 2) AS bounce_rate_percent
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
GROUP BY 
  date;



CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_visitor_type_daily` AS
SELECT 
  date,
  SUM(IF(totals.newVisits = 1, 1, 0)) AS new_visitors,
  SUM(IF(totals.newVisits IS NULL, 1, 0)) AS returning_visitors,
  COUNT(visitId) AS total_sessions,
  ROUND(SUM(IF(totals.newVisits = 1, 1, 0)) / COUNT(visitId) * 100, 2) AS new_visitor_percent
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
GROUP BY 
  date;



CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_top_pages` AS
SELECT 
  h.page.pagePath,
  h.page.pageTitle,
  COUNT(*) AS pageviews,
  COUNT(DISTINCT CONCAT(fullVisitorId, CAST(visitId AS STRING))) AS unique_sessions,
  ROUND(AVG(h.time/1000), 2) AS avg_time_on_page_seconds
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`,
  UNNEST(hits) AS h
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
  AND h.type = 'PAGE'
GROUP BY 
  h.page.pagePath,
  h.page.pageTitle;



CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_landing_pages` AS
SELECT 
  h.page.pagePath AS landing_page,
  h.page.pageTitle,
  COUNT(DISTINCT CONCAT(fullVisitorId, CAST(visitId AS STRING))) AS sessions,
  SUM(totals.bounces) AS bounces,
  ROUND(SUM(totals.bounces) / COUNT(DISTINCT CONCAT(fullVisitorId, CAST(visitId AS STRING))) * 100, 2) AS bounce_rate,
  ROUND(AVG(totals.pageviews), 2) AS avg_pages_per_session
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`,
  UNNEST(hits) AS h
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
  AND h.isEntrance = TRUE
GROUP BY 
  landing_page,
  h.page.pageTitle;



CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_exit_pages` AS
SELECT 
  h.page.pagePath AS exit_page,
  h.page.pageTitle,
  COUNT(*) AS exits,
  COUNT(DISTINCT CONCAT(fullVisitorId, CAST(visitId AS STRING))) AS sessions_with_exit
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`,
  UNNEST(hits) AS h
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
  AND h.isExit = TRUE
GROUP BY 
  exit_page,
  h.page.pageTitle;






CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_content_category_performance` AS
SELECT 
  h.contentGroup.contentGroup2 AS content_category,
  COUNT(*) AS total_pageviews,
  COUNT(DISTINCT CONCAT(fullVisitorId, CAST(visitId AS STRING))) AS unique_sessions,
  ROUND(AVG(h.time/1000), 2) AS avg_time_seconds,
  SUM(IF(h.isEntrance = TRUE, 1, 0)) AS entrances,
  SUM(IF(h.isExit = TRUE, 1, 0)) AS exits
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`,
  UNNEST(hits) AS h
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
  AND h.type = 'PAGE'
  AND h.contentGroup.contentGroup2 IS NOT NULL
  AND h.contentGroup.contentGroup2 != '(not set)'
GROUP BY 
  content_category;



CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_content_subcategory` AS
SELECT 
  h.contentGroup.contentGroup2 AS main_category,
  h.contentGroup.contentGroup3 AS sub_category,
  COUNT(*) AS pageviews,
  COUNT(DISTINCT CONCAT(fullVisitorId, CAST(visitId AS STRING))) AS sessions,
  ROUND(AVG(h.time/1000), 2) AS avg_time_seconds
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`,
  UNNEST(hits) AS h
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
  AND h.type = 'PAGE'
  AND h.contentGroup.contentGroup2 IS NOT NULL
  AND h.contentGroup.contentGroup3 IS NOT NULL
GROUP BY 
  main_category,
  sub_category;



CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_product_impressions` AS
SELECT 
  product.v2ProductName AS product_name,
  product.v2ProductCategory AS product_category,
  product.productSKU,
  COUNT(*) AS product_impressions,
  COUNT(DISTINCT CONCAT(fullVisitorId, CAST(visitId AS STRING))) AS sessions_with_impression,
  ROUND(AVG(product.productPrice/1000000), 2) AS avg_price_usd
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`,
  UNNEST(hits) AS h,
  UNNEST(h.product) AS product
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
  AND product.isImpression = TRUE
GROUP BY 
  product_name,
  product_category,
  product.productSKU;




CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_product_ctr` AS
SELECT 
  product.v2ProductName AS product_name,
  product.v2ProductCategory AS product_category,
  SUM(IF(product.isImpression = TRUE, 1, 0)) AS impressions,
  SUM(IF(product.isClick = TRUE, 1, 0)) AS clicks,
  ROUND(SUM(IF(product.isClick = TRUE, 1, 0)) / NULLIF(SUM(IF(product.isImpression = TRUE, 1, 0)), 0) * 100, 2) AS click_through_rate_percent
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`,
  UNNEST(hits) AS h,
  UNNEST(h.product) AS product
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
  AND product.v2ProductName IS NOT NULL
GROUP BY 
  product_name,
  product_category
HAVING 
  impressions > 100;





CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_hourly_activity` AS
SELECT 
  h.hour AS hour_of_day,
  COUNT(*) AS total_hits,
  COUNT(DISTINCT CONCAT(fullVisitorId, CAST(visitId AS STRING))) AS unique_sessions,
  ROUND(AVG(totals.pageviews), 2) AS avg_pageviews
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`,
  UNNEST(hits) AS h
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
GROUP BY 
  hour_of_day;






CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_weekday_weekend_comparison` AS
SELECT 
  CASE 
    WHEN EXTRACT(DAYOFWEEK FROM PARSE_DATE('%Y%m%d', date)) IN (1, 7) THEN 'Weekend'
    ELSE 'Weekday'
  END AS day_type,
  COUNT(DISTINCT fullVisitorId) AS unique_visitors,
  COUNT(visitId) AS total_sessions,
  ROUND(AVG(totals.pageviews), 2) AS avg_pageviews,
  ROUND(AVG(totals.timeOnSite), 2) AS avg_session_duration
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
GROUP BY 
  day_type;








CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_device_performance` AS
SELECT 
  device.deviceCategory,
  device.browser,
  COUNT(visitId) AS sessions,
  ROUND(AVG(totals.pageviews), 2) AS avg_pageviews,
  ROUND(AVG(totals.timeOnSite), 2) AS avg_duration_seconds,
  ROUND(SUM(IF(totals.bounces = 1, 1, 0)) / COUNT(visitId) * 100, 2) AS bounce_rate
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
GROUP BY 
  device.deviceCategory,
  device.browser;




CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_geo_performance` AS
SELECT 
  geoNetwork.country,
  geoNetwork.continent,
  geoNetwork.city,
  COUNT(DISTINCT fullVisitorId) AS unique_visitors,
  COUNT(visitId) AS sessions,
  ROUND(AVG(totals.pageviews), 2) AS avg_pageviews,
  ROUND(AVG(totals.timeOnSite/60), 2) AS avg_duration_minutes
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
  AND geoNetwork.country != '(not set)'
GROUP BY 
  geoNetwork.country,
  geoNetwork.continent,
  geoNetwork.city;






CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_traffic_source_performance` AS
SELECT 
  trafficSource.source,
  trafficSource.medium,
  channelGrouping,
  COUNT(visitId) AS sessions,
  ROUND(AVG(totals.pageviews), 2) AS avg_pageviews,
  ROUND(AVG(totals.timeOnSite), 2) AS avg_duration_seconds,
  ROUND(SUM(IF(totals.bounces = 1, 1, 0)) / COUNT(visitId) * 100, 2) AS bounce_rate
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
GROUP BY 
  trafficSource.source,
  trafficSource.medium,
  channelGrouping;







CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_session_depth_distribution` AS
SELECT 
  CASE 
    WHEN totals.pageviews = 1 THEN '1 page'
    WHEN totals.pageviews BETWEEN 2 AND 3 THEN '2-3 pages'
    WHEN totals.pageviews BETWEEN 4 AND 5 THEN '4-5 pages'
    WHEN totals.pageviews BETWEEN 6 AND 10 THEN '6-10 pages'
    WHEN totals.pageviews > 10 THEN '10+ pages'
    ELSE 'Unknown'
  END AS session_depth,
  COUNT(visitId) AS sessions,
  ROUND(COUNT(visitId) / SUM(COUNT(visitId)) OVER() * 100, 2) AS percentage
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
  AND totals.pageviews IS NOT NULL
GROUP BY 
  session_depth;






CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_hit_distribution` AS
SELECT 
  CASE 
    WHEN totals.hits <= 5 THEN '1-5 hits'
    WHEN totals.hits BETWEEN 6 AND 10 THEN '6-10 hits'
    WHEN totals.hits BETWEEN 11 AND 20 THEN '11-20 hits'
    WHEN totals.hits BETWEEN 21 AND 50 THEN '21-50 hits'
    WHEN totals.hits > 50 THEN '50+ hits'
  END AS hit_range,
  COUNT(visitId) AS sessions,
  ROUND(AVG(totals.timeOnSite/60), 2) AS avg_duration_minutes
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
  AND totals.hits IS NOT NULL
GROUP BY 
  hit_range;






CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_page_flow_first_3` AS
SELECT 
  h.page.pagePath,
  h.hitNumber,
  COUNT(*) AS occurrences,
  COUNT(DISTINCT CONCAT(fullVisitorId, CAST(visitId AS STRING))) AS unique_sessions
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`,
  UNNEST(hits) AS h
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
  AND h.type = 'PAGE'
  AND h.hitNumber <= 3
GROUP BY 
  h.page.pagePath,
  h.hitNumber;





CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_landing_to_second_page` AS
WITH landing_pages AS (
  SELECT 
    CONCAT(fullVisitorId, CAST(visitId AS STRING)) AS session_id,
    h.page.pagePath AS landing_page,
    h.hitNumber AS landing_hit
  FROM 
    `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`,
    UNNEST(hits) AS h
  WHERE 
    _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
    AND h.isEntrance = TRUE
),
second_pages AS (
  SELECT 
    CONCAT(fullVisitorId, CAST(visitId AS STRING)) AS session_id,
    h.page.pagePath AS second_page,
    h.hitNumber
  FROM 
    `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`,
    UNNEST(hits) AS h
  WHERE 
    _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
    AND h.type = 'PAGE'
)
SELECT 
  lp.landing_page,
  sp.second_page,
  COUNT(*) AS transition_count
FROM landing_pages lp
JOIN second_pages sp
  ON lp.session_id = sp.session_id
  AND sp.hitNumber = lp.landing_hit + 1
GROUP BY 
  lp.landing_page,
  sp.second_page;






CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_daily_engaged_sessions` AS
SELECT 
  date,
  COUNT(visitId) AS total_sessions,
  SUM(IF(totals.timeOnSite >= 10 AND totals.pageviews >= 2, 1, 0)) AS engaged_sessions,
  ROUND(SUM(IF(totals.timeOnSite >= 10 AND totals.pageviews >= 2, 1, 0)) / COUNT(visitId) * 100, 2) AS engagement_rate
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
GROUP BY 
  date;





CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_page_engagement_details` AS
SELECT 
  h.page.pagePath,
  COUNT(DISTINCT CONCAT(fullVisitorId, CAST(visitId AS STRING))) AS sessions,
  ROUND(AVG(h.time/1000), 2) AS avg_time_on_page_seconds,
  COUNT(*) AS total_hits,
  ROUND(COUNT(*) / COUNT(DISTINCT CONCAT(fullVisitorId, CAST(visitId AS STRING))), 2) AS hits_per_session
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`,
  UNNEST(hits) AS h
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
  AND h.type = 'PAGE'
GROUP BY 
  h.page.pagePath
HAVING 
  sessions > 100;






CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_dashboard_overview` AS
SELECT 
  'Overview Metrics' AS metric_type,
  COUNT(DISTINCT fullVisitorId) AS unique_visitors,
  COUNT(visitId) AS total_sessions,
  SUM(totals.pageviews) AS total_pageviews,
  ROUND(AVG(totals.pageviews), 2) AS avg_pageviews_per_session,
  ROUND(AVG(totals.timeOnSite/60), 2) AS avg_session_duration_minutes,
  ROUND(SUM(IF(totals.bounces = 1, 1, 0)) / COUNT(visitId) * 100, 2) AS bounce_rate_percent,
  ROUND(SUM(IF(totals.newVisits = 1, 1, 0)) / COUNT(visitId) * 100, 2) AS new_visitor_percent,
  SUM(totals.transactions) AS total_transactions,
  ROUND(SUM(totals.totalTransactionRevenue)/1000000, 2) AS total_revenue_usd
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801';





CREATE OR REPLACE VIEW `ga-sample-project-2025.behavior_metrics.vw_geo_region_performance` AS
SELECT 
  geoNetwork.country,
  geoNetwork.region,
  geoNetwork.city,
  COUNT(DISTINCT fullVisitorId) AS unique_visitors,
  COUNT(visitId) AS sessions,
  ROUND(AVG(totals.pageviews), 2) AS avg_pageviews,
  ROUND(AVG(totals.timeOnSite), 2) AS avg_duration_seconds,
  ROUND(SUM(IF(totals.bounces = 1, 1, 0)) / COUNT(visitId) * 100, 2) AS bounce_rate_percent
FROM 
  `ga-sample-project-2025.Google_Analytics_Sample.ga_sessions_*`
WHERE 
  _TABLE_SUFFIX BETWEEN '20160801' AND '20170801'
  AND geoNetwork.country IS NOT NULL
  AND geoNetwork.region IS NOT NULL
GROUP BY 
  geoNetwork.country,
  geoNetwork.region,
  geoNetwork.city;
