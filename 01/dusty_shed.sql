/*
DuckDB SQL
--- Day 1: Dusty Shed ---
https://adventofcode.com/2026/day/1
*/

DROP TABLE IF EXISTS equipment;
CREATE TABLE equipment AS SELECT * FROM read_csv('01/input.txt', header = false, columns={
    'equipment_id': 'VARCHAR',
});
WITH top_three_ids AS (
    SELECT equipment_id, count(*) as count FROM equipment GROUP BY equipment_id ORDER BY count DESC LIMIT 3
),
 bottom_three_ids AS (
    SELECT equipment_id, count(*) as count FROM equipment GROUP BY equipment_id ORDER BY count LIMIT 3
)
SELECT
    '1' as part,
    cast(product(cast(equipment_id AS INTEGER)) as INTEGER) AS result
FROM top_three_ids
UNION ALL
SELECT
    '2' as part,
    cast(product(cast(equipment_id AS INTEGER)) as INTEGER) AS result
FROM bottom_three_ids;
