# Hints

<details><summary>Missing reference</summary>Compare an INNER JOIN with a LEFT JOIN. Look for null values on the referenced table side; inspect PRAGMA foreign_key_check.</details>
<details><summary>Duplicate active reservation</summary>Filter active rows, group by book_id and member_id, then use HAVING COUNT(*) greater than one.</details>
<details><summary>Unknown status</summary>Group by status and compare the result with the fictional business rule.</details>
<details><summary>Repair</summary>Preserve questionable rows in a review table. Rebuild with foreign keys and a CHECK constraint; a partial unique index can enforce uniqueness only for active rows.</details>
