# 🔣 Unit 4: Boolean Algebra: Questions and Answers

> 🔣 **Bihar Board Computer Science** &nbsp;·&nbsp; *Class 12 · Unit 4 Q&A*  
> [🏠 Home](../../README.md)  ·  [📘 Class 11](../../class11/class11-notes.md)



## ⚡ Part A: Short Questions (2 marks)

**🔹 Q1. What is Boolean algebra?**

> ✅ **Answer:** It is a branch of algebra where variables have only two values, 0 and 1. It was given by George Boole.

**🔹 Q2. What is a Boolean variable?**

> ✅ **Answer:** A variable that can be only 0 or 1.

**🔹 Q3. What is a Boolean constant?**

> ✅ **Answer:** The fixed values 0 and 1.

**🔹 Q4. Name the basic Boolean operators.**

> ✅ **Answer:** AND (`.`), OR (`+`), NOT (`'`).

**🔹 Q5. What is a truth table?**

> ✅ **Answer:** A table that lists all input combinations and the output for each. For n inputs there are 2ⁿ rows.

**🔹 Q6. State De Morgan's laws.**

> ✅ **Answer:** (A + B)' = A' . B' and (A . B)' = A' + B'

**🔹 Q7. What is the principle of duality?**

> ✅ **Answer:** If you swap AND with OR, and 0 with 1, in a true Boolean statement, the new statement is also true. Example: dual of A + 0 = A is A . 1 = A.

**🔹 Q8. State the absorption law.**

> ✅ **Answer:** A + AB = A and A(A + B) = A.

**🔹 Q9. State the idempotent law.**

> ✅ **Answer:** A + A = A and A . A = A.

**🔹 Q10. State the involution law.**

> ✅ **Answer:** (A')' = A.

**🔹 Q11. What is a minterm?**

> ✅ **Answer:** A product (AND) term containing all variables, in normal or complemented form. It gives output 1 for one input combination.

**🔹 Q12. What is a maxterm?**

> ✅ **Answer:** A sum (OR) term containing all variables. It gives output 0 for one input combination.

**🔹 Q13. What is SOP?**

> ✅ **Answer:** Sum of Products: an OR of AND terms. Example: AB + A'C.

**🔹 Q14. What is POS?**

> ✅ **Answer:** Product of Sums: an AND of OR terms. Example: (A + B)(A' + C).

**🔹 Q15. What is a Karnaugh map?**

> ✅ **Answer:** A grid method to simplify Boolean expressions without long algebra. It works for up to 4 variables.

**🔹 Q16. What is a logic gate?**

> ✅ **Answer:** An electronic circuit with one or more inputs and one output that does a basic logical operation.

**🔹 Q17. What are universal gates?**

> ✅ **Answer:** NAND and NOR. Any circuit can be built using only one of them.

---


## 📝 Part B: Long Questions (5 marks)

### 📝 Q1. Write the truth tables of AND, OR, NOT, NAND and NOR.
| A | B | AND (A.B) | OR (A+B) | NAND | NOR | NOT A |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 |

### 📝 Q2. Prove De Morgan's law (A + B)' = A' . B' using a truth table.
| A | B | A+B | (A+B)' | A' | B' | A'.B' |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 1 | 1 | 1 |
| 0 | 1 | 1 | 0 | 1 | 0 | 0 |
| 1 | 0 | 1 | 0 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 | 0 | 0 |

The columns (A+B)' and A'.B' are the same. So the law is proved.
The second law, (A.B)' = A' + B', is proved the same way.

### 📝 Q3. Prove the absorption law A(A + B) = A.
A(A + B) = A.A + A.B  (distributive law)
= A + AB  (A.A = A)
= A(1 + B)  (take A common)
= A . 1  (1 + B = 1)
= **A**

### 📝 Q4. Simplify: F = A'B + AB + AB'.
F = A'B + AB + AB'
= B(A' + A) + AB'
= B . 1 + AB'
= B + AB'

Now use the rule X + X'Y = X + Y with X = B and Y = A:
B + B'A = B + A. So B + AB' = B + A.

**F = A + B**

(Check with A=0, B=1: A'B = 1, so F = 1. A + B = 1. Matches.)

### 📝 Q5. Simplify using a K-map: F(A, B, C) = Σ(0, 1, 2, 3, 6, 7).
The 3-variable K-map has 8 cells. Place 1 in cells 0, 1, 2, 3, 6, 7.

| A \ BC | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 0 | 1 (m0) | 1 (m1) | 1 (m3) | 1 (m2) |
| 1 | 0 (m4) | 0 (m5) | 1 (m7) | 1 (m6) |

- Group 1: m0, m1, m3, m2 (the whole top row). A = 0 in all, so the term is **A'**.
- Group 2: m3, m2, m7, m6 (the two middle-right columns). B = 1 in all, so the term is **B**.

**F = A' + B**

### 📝 Q6. Steps to simplify with a K-map.
1. Draw the map: 2 variables = 4 cells, 3 variables = 8 cells, 4 variables = 16 cells.
2. Label rows and columns in Gray code order (00, 01, 11, 10).
3. Put 1 in cells for each minterm.
4. Make groups of 1s in sizes 1, 2, 4, 8 or 16. Make groups as big as possible.
5. Groups may overlap and may wrap around the edges.
6. For each group, keep only the variables that do not change.
7. OR the terms of all groups.

### 📝 Q7. Explain the basic logic gates.
- **NOT:** one input. The output is the opposite. A → A'.
- **AND:** output is 1 only if all inputs are 1.
- **OR:** output is 1 if any input is 1.
- **NAND:** AND followed by NOT. Output is 0 only if all inputs are 1.
- **NOR:** OR followed by NOT. Output is 1 only if all inputs are 0.

---


## 🧠 Part C: Objective Questions (MCQ)

**🧠 Q1.** A + 1 =  
&emsp;**(A)** A  │  **(B)** 1  │  **(C)** 0  │  **(D)** A'

**🧠 Q2.** A . 0 =  
&emsp;**(A)** A  │  **(B)** 1  │  **(C)** 0  │  **(D)** A'

**🧠 Q3.** A + A' =  
&emsp;**(A)** 0  │  **(B)** 1  │  **(C)** A  │  **(D)** A'

**🧠 Q4.** A . A' =  
&emsp;**(A)** 0  │  **(B)** 1  │  **(C)** A  │  **(D)** A'

**🧠 Q5.** A + A =  
&emsp;**(A)** 2A  │  **(B)** A  │  **(C)** 1  │  **(D)** 0

**🧠 Q6.** A . A =  
&emsp;**(A)** A  │  **(B)** A²  │  **(C)** 0  │  **(D)** 1

**🧠 Q7.** (A + B)' =  
&emsp;**(A)** A' + B'  │  **(B)** A'.B'  │  **(C)** A.B  │  **(D)** A + B

**🧠 Q8.** (A . B)' =  
&emsp;**(A)** A'.B'  │  **(B)** A' + B'  │  **(C)** A + B  │  **(D)** A.B

**🧠 Q9.** A + AB =  
&emsp;**(A)** B  │  **(B)** A  │  **(C)** AB  │  **(D)** 1

**🧠 Q10.** A(A + B) =  
&emsp;**(A)** AB  │  **(B)** 1  │  **(C)** A + B  │  **(D)** A

**🧠 Q11.** (A')' =  
&emsp;**(A)** A'  │  **(B)** A  │  **(C)** 0  │  **(D)** 1

**🧠 Q12.** The output of a NAND gate is 0 when:  
&emsp;**(A)** any input is 0  │  **(B)** all inputs are 1  │  **(C)** all inputs are 0  │  **(D)** never

**🧠 Q13.** The output of a NOR gate is 1 when:  
&emsp;**(A)** all inputs are 0  │  **(B)** any input is 1  │  **(C)** all inputs are 1  │  **(D)** never

**🧠 Q14.** Universal gates are:  
&emsp;**(A)** AND, OR  │  **(B)** NAND, NOR  │  **(C)** NOT, AND  │  **(D)** OR, NOT

**🧠 Q15.** The dual of A + 0 = A is:  
&emsp;**(A)** A . 0 = A  │  **(B)** A . 1 = A  │  **(C)** A + 1 = A  │  **(D)** A' = A

**🧠 Q16.** Boolean values are:  
&emsp;**(A)** 0 and 1  │  **(B)** 1 and 2  │  **(C)** true only  │  **(D)** any number

**🧠 Q17.** A truth table with 3 inputs has how many rows?  
&emsp;**(A)** 3  │  **(B)** 6  │  **(C)** 8  │  **(D)** 9

**🧠 Q18.** A K-map for 3 variables has how many cells?  
&emsp;**(A)** 4  │  **(B)** 8  │  **(C)** 16  │  **(D)** 6

**🧠 Q19.** A K-map for 4 variables has how many cells?  
&emsp;**(A)** 8  │  **(B)** 12  │  **(C)** 16  │  **(D)** 32

**🧠 Q20.** Groups in a K-map must be of size:  
&emsp;**(A)** any number  │  **(B)** power of 2  │  **(C)** odd only  │  **(D)** 3 only

**🧠 Q21.** K-map cells are labelled in:  
&emsp;**(A)** binary order  │  **(B)** Gray code  │  **(C)** decimal order  │  **(D)** random

**🧠 Q22.** SOP stands for:  
&emsp;**(A)** Sum of Products  │  **(B)** Sum of Powers  │  **(C)** Set of Products  │  **(D)** Sum of Primes

**🧠 Q23.** POS stands for:  
&emsp;**(A)** Product of Sums  │  **(B)** Power of Sums  │  **(C)** Product of Sets  │  **(D)** Point of Sum

**🧠 Q24.** A product term containing all variables is a:  
&emsp;**(A)** maxterm  │  **(B)** minterm  │  **(C)** literal  │  **(D)** gate

**🧠 Q25.** A sum term containing all variables is a:  
&emsp;**(A)** maxterm  │  **(B)** minterm  │  **(C)** literal  │  **(D)** gate

**🧠 Q26.** A + A'B =  
&emsp;**(A)** A  │  **(B)** B  │  **(C)** A + B  │  **(D)** AB

**🧠 Q27.** 1 + 1 in Boolean algebra =  
&emsp;**(A)** 2  │  **(B)** 0  │  **(C)** 1  │  **(D)** 10

**🧠 Q28.** A NOT gate has how many inputs?  
&emsp;**(A)** 1  │  **(B)** 2  │  **(C)** 3  │  **(D)** 4

**🧠 Q29.** Which of these is NOT a logic gate?  
&emsp;**(A)** AND  │  **(B)** NOR  │  **(C)** IF()  │  **(D)** NAND

**🧠 Q30.** Boolean algebra was given by:  
&emsp;**(A)** Charles Babbage  │  **(B)** George Boole  │  **(C)** Alan Turing  │  **(D)** John Napier

### 🔑 Answer Key

| **Q** | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Ans** | **B** | **C** | **B** | **A** | **B** | **A** | **B** | **B** | **B** | **D** |

| **Q** | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Ans** | **B** | **B** | **A** | **B** | **B** | **A** | **C** | **B** | **C** | **B** |

| **Q** | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Ans** | **B** | **A** | **A** | **B** | **A** | **C** | **C** | **A** | **C** | **B** |

---

<p align="center">⭐ <b>Study smart, practise daily, and score well!</b> ⭐</p>
