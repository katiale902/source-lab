-- Fictional training data. Run only in a disposable SQLite database.
PRAGMA foreign_keys = OFF;
CREATE TABLE books (
  id INTEGER PRIMARY KEY,
  title TEXT NOT NULL
);
CREATE TABLE members (
  id INTEGER PRIMARY KEY,
  alias TEXT NOT NULL
);
CREATE TABLE reservations (
  id INTEGER PRIMARY KEY,
  book_id INTEGER NOT NULL,
  member_id INTEGER NOT NULL,
  status TEXT NOT NULL,
  FOREIGN KEY (book_id) REFERENCES books(id),
  FOREIGN KEY (member_id) REFERENCES members(id)
);
INSERT INTO books VALUES (1,'The Quiet Hours'),(2,'Paper Moons'),(3,'Winter Letters');
INSERT INTO members VALUES (1,'Reader A'),(2,'Reader B');
INSERT INTO reservations VALUES
 (101,1,1,'active'),
 (102,2,2,'cancelled'),
 (103,99,1,'active'),
 (104,1,1,'active'),
 (105,3,2,'unknown');
