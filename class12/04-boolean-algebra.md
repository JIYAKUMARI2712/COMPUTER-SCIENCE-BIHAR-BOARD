# 🔣 Unit 4: Boolean Algebra (8 marks)

> 🔣 **Bihar Board Computer Science** &nbsp;·&nbsp; *Class 12 · Unit 4*  
> [🏠 Home](../README.md)  ·  [📘 Class 11](../class11/class11-notes.md)


## 📌 Basics

- **Boolean variable:** holds only 0 or 1 (for example `A`, `B`).
- **Boolean constant:** the fixed values 0 and 1.
- **Boolean operators:** AND (`.`), OR (`+`), NOT (`'` or bar).
- **Binary-valued quantity:** a quantity that takes one of two values (true/false, on/off, 1/0).

## 📊 Truth tables

| A | B | A·B (AND) | A+B (OR) | A' (NOT) | (A·B)' NAND | (A+B)' NOR |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 | 0 |
| 1 | 0 | 0 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 |

## ⚖️ Laws of Boolean algebra

| Law | OR form | AND form |
|---|---|---|
| Closure | A + B is Boolean | A · B is Boolean |
| Identity | A + 0 = A | A · 1 = A |
| Null / Domination | **A + 1 = 1** | A · 0 = 0 |
| Idempotent (Idem potent) | A + A = A | A · A = A |
| Inverse (complement) | A + A' = 1 | A · A' = 0 |
| Commutative | A + B = B + A | A · B = B · A |
| Associative | (A+B)+C = A+(B+C) | (A·B)·C = A·(B·C) |
| Distributive | A + BC = (A+B)(A+C) | A(B+C) = AB + AC |
| Absorption | A + AB = A | **A(A + B) = A** |
| Involution | (A')' = A | |
| De Morgan | (A+B)' = A'·B' | (A·B)' = A' + B' |

**Principle of duality:** swap OR with AND and 0 with 1 in a true Boolean statement, and the new statement is also true.

**Proof of absorption A(A+B) = A:**
A(A+B) = AA + AB = A + AB = A(1 + B) = A·1 = A.

## 📌 SOP and POS

- **SOP (Sum of Products):** OR of AND terms. Example: AB + A'C.
  - **Minterm:** a product term with all variables, giving output 1. (For two variables: A'B', A'B, AB', AB.)
- **POS (Product of Sums):** AND of OR terms. Example: (A+B)(A'+C).
  - **Maxterm:** a sum term with all variables, giving output 0.

**From a truth table:** for SOP, write a minterm for each row with output 1 and OR them. For POS, write a maxterm for each row with output 0 and AND them.

## 🗺️ Karnaugh map (K-map)

A graphical method to minimise Boolean expressions (up to 4 variables).
- 2 variables: 4 cells. 3 variables: 8 cells. 4 variables: 16 cells.
- Cells are numbered in **Gray code** order (00, 01, 11, 10), so adjacent cells differ by one bit.
- Steps:
  1. Fill 1s for each minterm.
  2. Group adjacent 1s in powers of two (1, 2, 4, 8, 16). Make groups as large as possible.
  3. Groups can wrap around the edges and can overlap.
  4. For each group, keep the variables that do not change. Write the product term.
  5. OR all the product terms.

**Example (3 variables):** F = Σ(1, 3, 5, 7) means all minterms where C = 1. Grouping all four 1s gives **F = C**.

## 🚪 Logic gates

| Gate | Symbol logic | Output |
|---|---|---|
| NOT | inverter | A' |
| AND | | A·B |
| OR | | A+B |
| NAND | AND followed by NOT | (A·B)' |
| NOR | OR followed by NOT | (A+B)' |

NAND and NOR are **universal gates**: any circuit can be built from either one.

**Logic gate:** an electronic circuit that performs a basic logical operation on one or more inputs and gives one output. (`IF()` is not a logic gate.)

## 🎯 Most likely exam questions (Unit 4)
>
> - State and prove De Morgan's theorems (truth table proof).
> - Minimise an expression using K-map.
> - Draw the truth table of AND, OR, NOT, NAND, NOR.
> - Reduce an expression with Boolean laws.
> - Define Boolean variable, constant and operator (2 marks).
>

---

<p align="center">⭐ <b>Study smart, practise daily, and score well!</b> ⭐</p>
