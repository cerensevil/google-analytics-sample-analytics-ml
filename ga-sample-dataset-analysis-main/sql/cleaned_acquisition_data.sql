CREATE OR REPLACE TABLE
  `ga-sample-project-2025.Google_Analytics_Sample.cleaned_acquisition_data` AS
SELECT
  -- Date & Session Info
  date,
  SAFE_CAST(date AS INT64) AS date_int,
  fullVisitorId,
  visitNumber,
  visitStartTime,

  -- Metrics (numeric clean)
  IFNULL(totals.pageviews, 0) AS pageviews,
  IFNULL(totals.bounces, 0) AS bounces,
  IFNULL(totals.timeOnSite, 0) AS time_on_site,
  IFNULL(totals.sessionQualityDim, 0) AS session_quality,
  IFNULL(totals.transactions, 0) AS transactions,
  IFNULL(totals.totalTransactionRevenue, 0) AS total_revenue_micros,
  IFNULL(totals.newVisits, 0) AS newVisits,
  IFNULL(totals.hits, 0) AS hits
,

  -- Traffic Source Cleaning (NULL + null String)
  IFNULL(NULLIF(trafficSource.source, ''), 'unknown') AS source,
  IFNULL(NULLIF(trafficSource.medium, ''), 'unknown') AS medium,
  IFNULL(NULLIF(trafficSource.campaign, ''), 'unknown') AS campaign,
  IFNULL(NULLIF(trafficSource.keyword, ''), 'unknown') AS keyword,
  IFNULL(NULLIF(trafficSource.adContent, ''), 'unknown') AS adContent,

  -- Device Cleaning
  IFNULL(NULLIF(device.deviceCategory, ''), 'unknown') AS device_category,
  IFNULL(NULLIF(device.operatingSystem, ''), 'unknown') AS operating_system,
  IFNULL(NULLIF(device.mobileDeviceModel, ''), 'unknown') AS mobile_model,
  IFNULL(NULLIF(device.browser, ''), 'unknown') AS browser,
  IFNULL(NULLIF(device.screenResolution, ''), 'unknown') AS screenResolution,

  -- Geo Cleaning
  IFNULL(NULLIF(geoNetwork.country, ''), 'unknown') AS country,
  IFNULL(NULLIF(geoNetwork.city, ''), 'unknown') AS city,
  IFNULL(NULLIF(geoNetwork.region, ''), 'unknown') AS region,
  IFNULL(NULLIF(geoNetwork.continent, ''), 'unknown') AS continent,
  IFNULL(NULLIF(geoNetwork.subContinent, ''), 'unknown') AS subContinent,

  -- Channel Group
  IFNULL(NULLIF(channelGrouping, ''), 'unknown') AS channel_group,

  -- Extra Dimensions for Time-Series Dashboard
  TIMESTAMP_SECONDS(visitStartTime) AS session_timestamp,
  EXTRACT(HOUR FROM TIMESTAMP_SECONDS(visitStartTime)) AS hour,
  FORMAT_TIMESTAMP('%H:00', TIMESTAMP_SECONDS(visitStartTime)) AS hour_label,
  FORMAT_TIMESTAMP('%A', TIMESTAMP_SECONDS(visitStartTime)) AS day_of_week,

  CASE
    WHEN EXTRACT(DAYOFWEEK FROM TIMESTAMP_SECONDS(visitStartTime)) IN (1,7) THEN 'Weekend'
    ELSE 'Weekday'
  END AS is_weekend

FROM
  `bigquery-public-data.google_analytics_sample.ga_sessions_*`
WHERE
  date BETWEEN '20160801' AND '20170801';
