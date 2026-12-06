-- 1. 读取原始数据
CREATE OR REPLACE TABLE marketing AS
SELECT *
FROM read_csv_auto('data/marketing_AB.csv');


-- 2. 查看前五行数据
SELECT *
FROM marketing
LIMIT 5;


-- 3. 统计总用户数量
SELECT COUNT(*) AS total_users
FROM marketing;


-- 4. 检查重复用户
SELECT COUNT(*) - COUNT(DISTINCT "user id") AS duplicates
FROM marketing;


-- 5. 统计实验组和对照组的人数
SELECT "test group",
       COUNT(*) AS users
FROM marketing
GROUP BY "test group";


-- 6. 计算转化人数和转化率
SELECT "test group",
       COUNT(*) AS users,
       SUM(CAST(converted AS INT)) AS conversions,
       AVG(CAST(converted AS INT)) AS cvr
FROM marketing
GROUP BY "test group";


-- 7. 计算绝对提升和相对提升
WITH rates AS (
    SELECT "test group",
           AVG(CAST(converted AS INT)) AS cvr
    FROM marketing
    GROUP BY "test group"
)
SELECT
    ad.cvr - psa.cvr AS absolute_lift,
    (ad.cvr - psa.cvr) / psa.cvr AS relative_lift
FROM rates AS ad
CROSS JOIN rates AS psa
WHERE ad."test group" = 'ad'
  AND psa."test group" = 'psa';


-- 8. 广告曝光次数分析
WITH frequency AS (
    SELECT *,
        CASE
            WHEN "total ads" <= 10 THEN '0-10'
            WHEN "total ads" <= 20 THEN '11-20'
            WHEN "total ads" <= 50 THEN '21-50'
            WHEN "total ads" <= 100 THEN '51-100'
            ELSE '100+'
        END AS ads_group
    FROM marketing
)
SELECT ads_group,
       "test group",
       COUNT(*) AS users,
       SUM(CAST(converted AS INT)) AS conversions,
       AVG(CAST(converted AS INT)) AS cvr
FROM frequency
GROUP BY ads_group, "test group";


-- 9. 不同星期的转化率分析
SELECT "most ads day",
       "test group",
       COUNT(*) AS users,
       SUM(CAST(converted AS INT)) AS conversions,
       AVG(CAST(converted AS INT)) AS cvr
FROM marketing
GROUP BY "most ads day", "test group"
ORDER BY cvr DESC;


-- 10. 不同小时的转化率分析
SELECT "most ads hour",
       "test group",
       COUNT(*) AS users,
       SUM(CAST(converted AS INT)) AS conversions,
       AVG(CAST(converted AS INT)) AS cvr
FROM marketing
GROUP BY "most ads hour", "test group"
ORDER BY "most ads hour", "test group";