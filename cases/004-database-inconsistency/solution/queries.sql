SELECT COUNT(*) AS original_count FROM reservations;
SELECT r.id, r.book_id FROM reservations r LEFT JOIN books b ON r.book_id=b.id WHERE b.id IS NULL;
SELECT r.id, r.member_id FROM reservations r LEFT JOIN members m ON r.member_id=m.id WHERE m.id IS NULL;
SELECT book_id,member_id,COUNT(*) AS active_count FROM reservations WHERE status='active' GROUP BY book_id,member_id HAVING COUNT(*)>1;
SELECT status,COUNT(*) FROM reservations GROUP BY status;
PRAGMA foreign_key_check;
