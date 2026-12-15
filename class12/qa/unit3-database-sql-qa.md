# 🗄️ Unit 3: Database and SQL: Questions and Answers

> 🗄️ **Bihar Board Computer Science** &nbsp;·&nbsp; *Class 12 · Unit 3 Q&A*  
> [🏠 Home](../../README.md)  ·  [📘 Class 11](../../class11/class11-notes.md)



## ⚡ Part A: Short Questions (2 marks)

**🔹 Q1. What is a database?**

> ✅ **Answer:** A database is an organised collection of related data stored so it can be easily used and managed.

**🔹 Q2. What is a DBMS?**

> ✅ **Answer:** A DBMS (Database Management System) is software used to create, store, change and manage a database. Examples: MySQL, Oracle.

**🔹 Q3. What is a table (relation)?**

> ✅ **Answer:** A table stores data in rows and columns.

**🔹 Q4. What is a tuple? What is an attribute?**

> ✅ **Answer:** A tuple is one row (record) of a table. An attribute is one column (field).

**🔹 Q5. What are degree and cardinality?**

> ✅ **Answer:** Degree is the number of columns. Cardinality is the number of rows.

**🔹 Q6. What is a domain?**

> ✅ **Answer:** The set of all values an attribute can take.

**🔹 Q7. What is a primary key?**

> ✅ **Answer:** An attribute (or set of attributes) that uniquely identifies each row. It cannot be NULL or repeated.

**🔹 Q8. What is a candidate key?**

> ✅ **Answer:** Any attribute that can work as a primary key.

**🔹 Q9. What is an alternate key?**

> ✅ **Answer:** A candidate key that is not chosen as the primary key.

**🔹 Q10. What is a foreign key?**

> ✅ **Answer:** An attribute in one table that refers to the primary key of another table.

**🔹 Q11. What is DDL?**

> ✅ **Answer:** Data Definition Language. It defines the structure of tables: CREATE, ALTER, DROP.

**🔹 Q12. What is DML?**

> ✅ **Answer:** Data Manipulation Language. It works on the data: SELECT, INSERT, UPDATE, DELETE.

**🔹 Q13. What is DCL and TCL?**

> ✅ **Answer:** DCL (Data Control Language): GRANT, REVOKE. TCL (Transaction Control Language): COMMIT, ROLLBACK.

**🔹 Q14. What is the difference between DELETE and DROP?**

> ✅ **Answer:** DELETE removes rows from a table. DROP removes the whole table.

**🔹 Q15. What is the difference between WHERE and HAVING?**

> ✅ **Answer:** WHERE filters rows before grouping. HAVING filters groups after GROUP BY.

**🔹 Q16. What does the LIKE operator do?**

> ✅ **Answer:** It matches a pattern. `%` means any number of characters. `_` means one character.

**🔹 Q17. Name the SQL aggregate functions.**

> ✅ **Answer:** SUM, AVG, COUNT, MAX, MIN.

**🔹 Q18. What are data anomalies?**

> ✅ **Answer:** Problems caused by repeated data: insertion, deletion and update anomalies.

**🔹 Q19. What is normalisation?**

> ✅ **Answer:** Organising tables to reduce repeated data and remove anomalies.

**🔹 Q20. What is an E-R diagram?**

> ✅ **Answer:** A diagram showing entities (rectangles), attributes (ellipses) and relationships (diamonds).

**🔹 Q21. Name the relational algebra operations.**

> ✅ **Answer:** Selection, Projection, Union, Cartesian product.

---


## 📝 Part B: Long Questions (5 marks)

### 📝 Q1. Write the differences between DBMS and RDBMS.
| DBMS | RDBMS |
|---|---|
| Data stored as files | Data stored in tables |
| No relationship between data | Relationships through keys |
| No normalisation | Normalisation supported |
| Usually one user | Many users |
| Less secure | More secure |
| Small data | Large data |

### 📝 Q2. Write the different languages in a DBMS.
1. **DDL:** defines structure. CREATE, ALTER, DROP, RENAME, TRUNCATE.
2. **DML:** handles data. SELECT, INSERT, UPDATE, DELETE.
3. **DCL:** controls access. GRANT, REVOKE.
4. **TCL:** controls transactions. COMMIT, ROLLBACK, SAVEPOINT.

### 📝 Q3. Explain the types of keys with examples.
Take table STUDENT(Roll, AdmNo, Name, ClassID).
- **Candidate keys:** Roll, AdmNo (each is unique).
- **Primary key:** Roll (chosen from the candidates).
- **Alternate key:** AdmNo (the candidate not chosen).
- **Foreign key:** ClassID, if it points to the CLASS table.

### 📝 Q4. Explain normal forms.
- **1NF:** every cell holds one value (atomic). No repeating groups.
- **2NF:** in 1NF, and every non-key column depends on the whole key (no partial dependency).
- **3NF:** in 2NF, and no non-key column depends on another non-key column (no transitive dependency).
- **BCNF:** a stronger form of 3NF.

### 📝 Q5. Write SQL commands for the table STUDENT(Roll, Name, Class, Marks, City).
```sql
-- 1. Create the table
CREATE TABLE STUDENT (
    Roll INT PRIMARY KEY, Name VARCHAR(30), Class INT, Marks INT, City VARCHAR(20)
);
-- 2. Add a record
INSERT INTO STUDENT VALUES (1, 'Amit', 12, 85, 'Patna');
-- 3. Show all records
SELECT * FROM STUDENT;
-- 4. Students with marks above 80
SELECT Name, Marks FROM STUDENT WHERE Marks > 80;
-- 5. Names starting with A
SELECT * FROM STUDENT WHERE Name LIKE 'A%';
-- 6. Marks between 60 and 90
SELECT * FROM STUDENT WHERE Marks BETWEEN 60 AND 90;
-- 7. Unique cities
SELECT DISTINCT City FROM STUDENT;
-- 8. Sort by marks, highest first
SELECT * FROM STUDENT ORDER BY Marks DESC;
-- 9. Average marks by city
SELECT City, AVG(Marks) FROM STUDENT GROUP BY City;
-- 10. Cities with average marks above 70
SELECT City, AVG(Marks) FROM STUDENT GROUP BY City HAVING AVG(Marks) > 70;
-- 11. Update marks
UPDATE STUDENT SET Marks = 90 WHERE Roll = 1;
-- 12. Delete a record
DELETE FROM STUDENT WHERE Roll = 1;
-- 13. Add a new column
ALTER TABLE STUDENT ADD Phone VARCHAR(10);
-- 14. Count students
SELECT COUNT(*) FROM STUDENT;
-- 15. Delete the table
DROP TABLE STUDENT;
```

### 📝 Q6. Explain relational algebra operations.
- **Selection (σ):** chooses rows that match a condition.
- **Projection (π):** chooses certain columns.
- **Union (∪):** all rows from two tables (the tables must have the same columns), without duplicates.
- **Cartesian product (×):** pairs each row of one table with every row of the other.
  If table A has 3 rows and 2 columns, and B has 4 rows and 3 columns, then A × B has 3 × 4 = 12 rows and 2 + 3 = 5 columns.

---


## 🧠 Part C: Objective Questions (MCQ)

**🧠 Q1.** A column of a table is called:  
&emsp;**(A)** tuple  │  **(B)** attribute  │  **(C)** row  │  **(D)** record

**🧠 Q2.** A row of a table is called:  
&emsp;**(A)** attribute  │  **(B)** field  │  **(C)** tuple  │  **(D)** domain

**🧠 Q3.** The number of columns in a table is its:  
&emsp;**(A)** cardinality  │  **(B)** degree  │  **(C)** domain  │  **(D)** key

**🧠 Q4.** The number of rows in a table is its:  
&emsp;**(A)** cardinality  │  **(B)** degree  │  **(C)** domain  │  **(D)** schema

**🧠 Q5.** A primary key can contain:  
&emsp;**(A)** NULL values  │  **(B)** duplicate values  │  **(C)** unique non-null values  │  **(D)** only text

**🧠 Q6.** A key that refers to another table's primary key is a:  
&emsp;**(A)** candidate key  │  **(B)** alternate key  │  **(C)** foreign key  │  **(D)** super key

**🧠 Q7.** SELECT belongs to:  
&emsp;**(A)** DDL  │  **(B)** DML  │  **(C)** DCL  │  **(D)** TCL

**🧠 Q8.** CREATE belongs to:  
&emsp;**(A)** DDL  │  **(B)** DML  │  **(C)** DCL  │  **(D)** TCL

**🧠 Q9.** GRANT belongs to:  
&emsp;**(A)** DDL  │  **(B)** DML  │  **(C)** DCL  │  **(D)** TCL

**🧠 Q10.** COMMIT belongs to:  
&emsp;**(A)** DDL  │  **(B)** DML  │  **(C)** DCL  │  **(D)** TCL

**🧠 Q11.** The command to remove a whole table is:  
&emsp;**(A)** DELETE  │  **(B)** REMOVE  │  **(C)** DROP  │  **(D)** CLEAR

**🧠 Q12.** The command to remove rows from a table is:  
&emsp;**(A)** DELETE  │  **(B)** DROP  │  **(C)** ALTER  │  **(D)** UPDATE

**🧠 Q13.** The command to change the structure of a table:  
&emsp;**(A)** UPDATE  │  **(B)** ALTER  │  **(C)** INSERT  │  **(D)** SELECT

**🧠 Q14.** The command to change existing data:  
&emsp;**(A)** ALTER  │  **(B)** UPDATE  │  **(C)** CREATE  │  **(D)** SET

**🧠 Q15.** The command to add a new row:  
&emsp;**(A)** INSERT  │  **(B)** ADD  │  **(C)** APPEND  │  **(D)** PUT

**🧠 Q16.** The operator used for pattern matching:  
&emsp;**(A)** BETWEEN  │  **(B)** IN  │  **(C)** LIKE  │  **(D)** EXISTS

**🧠 Q17.** `%` in LIKE matches:  
&emsp;**(A)** one character  │  **(B)** any number of characters  │  **(C)** a number  │  **(D)** nothing

**🧠 Q18.** HAVING is used with:  
&emsp;**(A)** ORDER BY  │  **(B)** GROUP BY  │  **(C)** FROM  │  **(D)** INSERT

**🧠 Q19.** The default order of ORDER BY is:  
&emsp;**(A)** descending  │  **(B)** ascending  │  **(C)** random  │  **(D)** none

**🧠 Q20.** Which clause removes duplicate rows from output?  
&emsp;**(A)** UNIQUE  │  **(B)** DISTINCT  │  **(C)** ONLY  │  **(D)** SINGLE

**🧠 Q21.** BETWEEN 10 AND 20 includes:  
&emsp;**(A)** only 11 to 19  │  **(B)** 10 to 20  │  **(C)** only 10  │  **(D)** only 20

**🧠 Q22.** Which function counts rows?  
&emsp;**(A)** SUM  │  **(B)** COUNT  │  **(C)** AVG  │  **(D)** MAX

**🧠 Q23.** Which function finds the largest value?  
&emsp;**(A)** MIN  │  **(B)** AVG  │  **(C)** MAX  │  **(D)** SUM

**🧠 Q24.** A table has 3 rows and 4 rows in another. Rows in the Cartesian product:  
&emsp;**(A)** 7  │  **(B)** 12  │  **(C)** 1  │  **(D)** 4

**🧠 Q25.** The symbol for selection in relational algebra is:  
&emsp;**(A)** π  │  **(B)** σ  │  **(C)** ∪  │  **(D)** ×

**🧠 Q26.** The symbol for projection is:  
&emsp;**(A)** π  │  **(B)** σ  │  **(C)** ∪  │  **(D)** ×

**🧠 Q27.** In 1NF every value must be:  
&emsp;**(A)** repeated  │  **(B)** atomic  │  **(C)** NULL  │  **(D)** a key

**🧠 Q28.** 3NF removes:  
&emsp;**(A)** partial dependency  │  **(B)** transitive dependency  │  **(C)** all keys  │  **(D)** tables

**🧠 Q29.** In an E-R diagram, a diamond shows:  
&emsp;**(A)** entity  │  **(B)** attribute  │  **(C)** relationship  │  **(D)** key

**🧠 Q30.** SQL stands for:  
&emsp;**(A)** Simple Query Language  │  **(B)** Structured Query Language  │  **(C)** Standard Question Language  │  **(D)** System Query Logic

### 🔑 Answer Key

| **Q** | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Ans** | **B** | **C** | **B** | **A** | **C** | **C** | **B** | **A** | **C** | **D** |

| **Q** | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Ans** | **C** | **A** | **B** | **B** | **A** | **C** | **B** | **B** | **B** | **B** |

| **Q** | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Ans** | **B** | **B** | **C** | **B** | **B** | **A** | **B** | **B** | **C** | **B** |

---

<p align="center">⭐ <b>Study smart, practise daily, and score well!</b> ⭐</p>
