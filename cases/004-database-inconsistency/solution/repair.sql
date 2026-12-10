-- Reference repair for this specific fictional fixture.
-- Execute on a fresh disposable copy, with no transaction already active.
PRAGMA foreign_keys = ON;
BEGIN IMMEDIATE;
CREATE TABLE reservation_review (
  id INTEGER PRIMARY KEY,
  book_id INTEGER NOT NULL,
  member_id INTEGER NOT NULL,
  status TEXT NOT NULL,
  reason TEXT NOT NULL
);
-- Preserve uncertain records instead of inventing replacements.
INSERT INTO reservation_review
 SELECT id,book_id,member_id,status,'Missing book reference'
 FROM reservations WHERE id=103;
INSERT INTO reservation_review
 SELECT id,book_id,member_id,status,'Duplicate active reservation; keep 101 per fictional review note'
 FROM reservations WHERE id=104;
INSERT INTO reservation_review
 SELECT id,book_id,member_id,status,'Unrecognized status'
 FROM reservations WHERE id=105;
CREATE TABLE reservations_repaired (
  id INTEGER PRIMARY KEY,
  book_id INTEGER NOT NULL REFERENCES books(id),
  member_id INTEGER NOT NULL REFERENCES members(id),
  status TEXT NOT NULL CHECK (status IN ('active','cancelled'))
);
INSERT INTO reservations_repaired
 SELECT id,book_id,member_id,status FROM reservations WHERE id NOT IN (103,104,105);
DROP TABLE reservations;
ALTER TABLE reservations_repaired RENAME TO reservations;
CREATE UNIQUE INDEX unique_active_reservation
 ON reservations(book_id,member_id) WHERE status='active';
COMMIT;
