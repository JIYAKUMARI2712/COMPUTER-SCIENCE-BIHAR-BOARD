# 🎯 Practice Questions

> 🎯 **Bihar Board Computer Science** &nbsp;·&nbsp; *Practice*  
> [🏠 Home](README.md)  ·  [📝 2025 Paper](2025-paper-solved.md)


## ⚡ Short answer (2 marks)
**C++ / OOP:** define class; define object; what is data hiding; what is encapsulation; what is a constructor; what is a destructor; define polymorphism; define inheritance; what is a pointer; what is a reference variable; what is `new` and `delete`; what is scope resolution operator; difference between `struct` and `class`; what is a copy constructor; what is function overloading.

**Data structures:** define stack; define queue; what are PUSH and POP; what is overflow and underflow; what is a linked list; what is circular queue; define traversal; what is prefix/postfix notation; what is binary search.

**SQL / DBMS:** define primary key; define foreign key; define relation, tuple, attribute; what is DDL; what is a candidate key; difference between DELETE and DROP; what is normalisation; what is `GROUP BY`.

**Boolean:** state De Morgan's laws; define minterm; define maxterm; what is a K-map; what is a universal gate; state the absorption law.

**Network:** define LAN; define MAN; what is a hub; difference between hub and switch; what is a modem; what is a firewall; what is a cookie; what is a URL; define web hosting; what is HTTP; what is a virus; what is hacking.

## 📝 Long answer (5 marks)
1. Explain types of inheritance with examples.
2. Explain constructors and their types with a programme.
3. Write a programme to create a text file and read it back.
4. Write a programme to write and read student records in a binary file.
5. Write a C++ programme to implement a queue using an array.
6. Write a C++ programme for a circular queue.
7. Convert `A + B * C - D / E` to postfix and evaluate with A=2, B=3, C=4, D=8, E=2.
8. Write a programme for binary search on a sorted array.
9. Write a programme to sort an array using bubble sort.
10. Write a programme to add two 3×3 matrices.
11. Explain different topologies with diagrams.
12. Explain the network devices: modem, hub, switch, router, repeater, gateway.
13. Prove De Morgan's theorems using truth tables.
14. Simplify using a K-map: F(A,B,C) = Σ(0, 1, 2, 3, 6, 7).
15. Explain different types of keys with examples.

## 🗄️ SQL practice
Table `EMP(Eno, Name, Dept, Salary, City)`.
1. Show all employees with salary above 30000.
2. Show names starting with 'R'.
3. Show the average salary of each department.
4. Show departments with more than 3 employees (`HAVING`).
5. Show employees in Patna or Gaya using `IN`.
6. Increase salary by 10% for the HR department.
7. Delete employees from city 'Delhi'.
8. Add a column `Phone` to the table.
9. Show the highest and lowest salary.
10. Show employees sorted by salary in descending order.

## 🗄️ Quick answers for the SQL practice
```sql
SELECT * FROM EMP WHERE Salary > 30000;
SELECT * FROM EMP WHERE Name LIKE 'R%';
SELECT Dept, AVG(Salary) FROM EMP GROUP BY Dept;
SELECT Dept, COUNT(*) FROM EMP GROUP BY Dept HAVING COUNT(*) > 3;
SELECT * FROM EMP WHERE City IN ('Patna', 'Gaya');
UPDATE EMP SET Salary = Salary * 1.10 WHERE Dept = 'HR';
DELETE FROM EMP WHERE City = 'Delhi';
ALTER TABLE EMP ADD Phone VARCHAR(10);
SELECT MAX(Salary), MIN(Salary) FROM EMP;
SELECT * FROM EMP ORDER BY Salary DESC;
```

## 🔢 Number system practice
1. Convert 45 to binary, octal and hex.
2. Convert 101101₂ to decimal.
3. Convert 7F₁₆ to binary.
4. Find the 2's complement of 00110101.

Answers: 1) 101101₂, 55₈, 2D₁₆. 2) 45. 3) 01111111₂. 4) 11001011.

---

<p align="center">⭐ <b>Study smart, practise daily, and score well!</b> ⭐</p>
