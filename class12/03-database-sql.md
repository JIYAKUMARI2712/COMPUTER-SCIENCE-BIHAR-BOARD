# 🗄️ Unit 3: Database and SQL (8 marks, plus 10 practical marks)

> 🗄️ **Bihar Board Computer Science** &nbsp;·&nbsp; *Class 12 · Unit 3*  
> [🏠 Home](../README.md)  ·  [📘 Class 11](../class11/class11-notes.md)


## 📌 1. Basic terms

| Term | Meaning |
|---|---|
| **Data** | Raw facts and figures |
| **Database** | An organised collection of related data |
| **DBMS** | Software to create, store, retrieve and manage a database (MySQL, Oracle, MS Access) |
| **Table / Relation** | Data arranged in rows and columns |
| **Tuple (Record/Row)** | One row of a table |
| **Attribute (Field/Column)** | One column of a table |
| **Domain** | The set of permitted values for an attribute |
| **Degree** | Number of attributes (columns) |
| **Cardinality** | Number of tuples (rows) |
| **Entity** | A real-world object about which data is stored (student, teacher). Not an entity: a property such as `hobby` or `fee` is an attribute |

**Components of a DBMS:** data, hardware, software, users, data language, data manager.

**Advantages of DBMS:** less redundancy, data consistency, data sharing, security, integrity, backup and recovery.

**Languages in DBMS (5-mark question):**
- **DDL** (Data Definition Language): CREATE, ALTER, DROP, RENAME, TRUNCATE.
- **DML** (Data Manipulation Language): SELECT, INSERT, UPDATE, DELETE.
- **DCL** (Data Control Language): GRANT, REVOKE.
- **TCL** (Transaction Control Language): COMMIT, ROLLBACK, SAVEPOINT.
- (Not a SQL component: "ADL".)

## 📌 2. DBMS vs RDBMS (5-mark question)

| DBMS | RDBMS |
|---|---|
| Stores data as files | Stores data in tables (relations) |
| No relationship between tables | Relationships through keys |
| Normalisation not supported | Supports normalisation |
| Usually single user | Multiple users |
| Less secure | More secure |
| Example: file-based systems | Example: MySQL, Oracle, SQL Server |
| Supports few of Codd's rules | Follows Codd's rules |

## 🔑 3. Keys

| Key | Meaning |
|---|---|
| **Primary key** | Uniquely identifies each record. No NULL, no duplicates |
| **Candidate key** | Any attribute set that could be primary key |
| **Alternate key** | A candidate key not chosen as primary key |
| **Foreign key** | An attribute that refers to the primary key of another table |
| **Composite key** | Primary key formed from two or more attributes |

## 🧮 4. Relational algebra

- **Selection (σ):** picks rows that satisfy a condition.
- **Projection (π):** picks specified columns.
- **Union (∪):** all tuples in either relation (relations must be union-compatible).
- **Cartesian product (×):** every row of one table paired with every row of the other. Degree = d1 + d2, cardinality = c1 × c2.

## 📐 5. Normalisation and anomalies

**Data anomalies:** problems from redundancy, namely insertion, deletion and update anomalies.

**Normalisation:** organising data to reduce redundancy.
- 1NF: all attribute values are atomic.
- 2NF: 1NF and no partial dependency.
- 3NF: 2NF and no transitive dependency.
- BCNF: a stricter version of 3NF (the form most similar to 3NF).

## 📌 6. E-R diagram

A diagram that shows entities, attributes and relationships.
- Rectangle: entity. Ellipse: attribute. Diamond: relationship. Lines connect them.
- Relationship types: one-to-one, one-to-many, many-to-many.

## 🗄️ 7. SQL

**Data types:** NUMBER (INT), CHARACTER (CHAR, VARCHAR), DATE. (Boolean is not in this syllabus's list.)

### 🔹 Commands with examples
Assume a table `STUDENT(Roll, Name, Class, Marks, City)`.

```sql
-- CREATE TABLE
CREATE TABLE STUDENT (
    Roll INT PRIMARY KEY,
    Name VARCHAR(30),
    Class INT,
    Marks INT,
    City VARCHAR(20)
);

-- INSERT
INSERT INTO STUDENT VALUES (1, 'Amit', 12, 85, 'Patna');

-- SELECT
SELECT * FROM STUDENT;
SELECT Name, Marks FROM STUDENT WHERE Marks > 80;
SELECT DISTINCT City FROM STUDENT;

-- WHERE with IN, BETWEEN, LIKE
SELECT * FROM STUDENT WHERE City IN ('Patna', 'Gaya');
SELECT * FROM STUDENT WHERE Marks BETWEEN 60 AND 90;
SELECT * FROM STUDENT WHERE Name LIKE 'A%';     -- pattern matching

-- ORDER BY
SELECT * FROM STUDENT ORDER BY Marks DESC;

-- Aggregate functions
SELECT SUM(Marks), AVG(Marks), COUNT(*), MAX(Marks), MIN(Marks) FROM STUDENT;

-- GROUP BY and HAVING
SELECT City, AVG(Marks) FROM STUDENT GROUP BY City HAVING AVG(Marks) > 70;

-- UPDATE
UPDATE STUDENT SET Marks = 90 WHERE Roll = 1;

-- DELETE (removes rows; table stays)
DELETE FROM STUDENT WHERE Roll = 1;

-- ALTER TABLE
ALTER TABLE STUDENT ADD Phone VARCHAR(10);
ALTER TABLE STUDENT MODIFY Name VARCHAR(50);

-- DROP TABLE (removes the table itself)
DROP TABLE STUDENT;
```

**Quick differences**
- `DELETE` removes rows (DML). `DROP` removes the whole table (DDL).
- `WHERE` filters rows before grouping. `HAVING` filters groups after `GROUP BY`.
- `LIKE`: `%` matches any number of characters, `_` matches one character.

**Advantages of SQL:** simple English-like syntax, works on all major RDBMS, fast, standard language.

## 🎯 Most likely exam questions (Unit 3)
>
> - DBMS vs RDBMS (5 marks).
> - Languages in DBMS: DDL, DML, DCL, TCL (5 marks).
> - Define a key; types of keys.
> - Define database, table, DML, data anomalies, E-R diagram (2 marks each).
> - Write SQL queries on a given table (practical).
>

---

<p align="center">⭐ <b>Study smart, practise daily, and score well!</b> ⭐</p>
