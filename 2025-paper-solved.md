# 📝 Intermediate Exam 2025: Computer Science (Solved)

> 📝 **Bihar Board Computer Science** &nbsp;·&nbsp; *Solved Paper*  
> [🏠 Home](README.md)  ·  [📝 2025 Paper](2025-paper-solved.md)


Answers marked **(likely)** are ambiguous because of the paper's wording or typos. Check them with your teacher or textbook.

## 🧠 Section A: MCQ answer key

| Q | Ans | Q | Ans | Q | Ans | Q | Ans |
|---|---|---|---|---|---|---|---|
| 1 | A or C (typo: "While" listed twice; keywords are lowercase, so `While` is not valid) | 2 | A (`//`) | 3 | C (Compiler) | 4 | B (Like) |
| 5 | A (Rename is DDL) | 6 | D (Delete) | 7 | B (AB*CD/+) | 8 | B (Stack) |
| 9 | B (Stack) | 10 | B (&&) | 11 | D (depends on compiler) | 12 | C (3: syntax, run-time, logical) |
| 13 | B (2: compile-time, run-time) | 14 | C (BCNF) | 15 | C (likely) | 16 | D (TCP and UDP) |
| 17 | B (Function & Data) (likely) | 18 | C (`int 1;` is illegal) | 19 | A (Hashing) | 20 | D (Email service) |
| 21 | C (Array) | 22 | B (Modulus) | 23 | A (abc2) | 24 | D (hobby is an attribute) |
| 25 | A (Array) | 26 | A (int) | 27 | B (do-while) | 28 | A (True) |
| 29 | B (`\n`) | 30 | A (`++n`) | 31 | B (O(log n)) | 32 | A (Traversal) |
| 33 | C (ABDECF) | 34 | B (Post Office Protocol) | 35 | C (7 layers) | 36 | C (Network device) |
| 37 | D (HTTP) | 38 | D (URL) | 39 | A (ARPANET) | 40 | B (Repeater) |
| 41 | D (All) | 42 | B (First_name) (likely) | 43 | C (ADL) | 44 | A (Create) |
| 45 | B (Update) | 46 | B (Quantity) (likely) | 47 | D (101) | 48 | A (`<<`) |
| 49 | A (1) | 50 | D (A) | 51 | D (`int array[10];`) | 52 | A (`;`) |
| 53 | C (`#`) | 54 | B (Stack) | 55 | B (Binary search) | 56 | A (LIFO) |
| 57 | A (Primary key) | 58 | B (Boolean) | 59 | B (Delete an existing table) | 60 | D (insert) |
| 61 | C (IF()) | 62 | D (16) | 63 | B (Hub) | 64 | A (Data type) |
| 65 | B (Header file) | 66 | C (BCNF) | 67 | B (SQL) | 68 | B (From behind) |
| 69 | B (empty list) | 70 | D (21) | | | | |

### 🔹 Worked MCQ calculations
- **Q7:** A*B + C/D. Postfix: AB* then CD/ then + gives `AB*CD/+`.
- **Q33:** Postfix DEBFCA. Root = A. Left subtree = D E B (root B, children D and E). Right subtree = F C (root C, left child F). Preorder = A B D E C F.
- **Q47:** 5 in octal = 101 in 3-bit binary.
- **Q70:** `7 9 3 + 4 / *` gives (9+3)=12, 12/4=3, 7×3=**21**.

---

## ✍️ Section B: Short answers (2 marks each)

1. **Wide Area Network (WAN):** a network spanning a large geographical area such as cities, countries or continents. It connects many LANs using routers and telecom links. Example: the Internet.
2. **DML (Data Manipulation Language):** the SQL commands used to access and change data in tables: SELECT, INSERT, UPDATE, DELETE.
3. **Boolean variable and constant:** a Boolean variable holds only 0 or 1 and can change (A, B). Boolean constants are the fixed values 0 and 1.
4. **Infix conversion:** converting an expression with operators between operands (A+B) into postfix (AB+) or prefix (+AB) using a stack. Operators are kept on the stack by precedence, and operands go straight to the output.
5. **Data types in C++:** they tell the compiler the kind and size of data. Built-in: `char` (1 byte), `int` (2/4 bytes), `float` (4), `double` (8), `void`. Derived: array, pointer. User-defined: structure, class.
6. **Database:** an organised collection of related data stored so it can be easily accessed, managed and updated. Example: student records of a school.
7. **Comments in C++:** non-executable text that explains code. Single line: `// text`. Multi-line: `/* text */`. The compiler ignores them.
8. **Boolean operators:** AND (`.`) is 1 only when both inputs are 1. OR (`+`) is 1 when any input is 1. NOT (`'`) inverts the input.
9. **Table:** the basic storage object of a relational database. It organises data into rows (records) and columns (fields).
10. **Voice mail:** a computer-based system that records and stores spoken messages in a mailbox so the receiver can listen later.
11. **Logic gate:** an electronic circuit with one or more inputs and one output that performs a basic logical function (AND, OR, NOT, NAND, NOR).
12. **Data file:** a file on secondary storage that stores data permanently. Types: text file and binary file.
13. **Linker:** a program that joins object files and library routines into a single executable file.
14. **E-R diagram:** Entity-Relationship diagram. It shows entities (rectangles), attributes (ellipses) and relationships (diamonds) of a database design.
15. **Private variable:** a data member declared under `private` in a class. It can be accessed only by member functions of that class (data hiding).
16. **Search engine:** a program that searches the web for keywords and returns a ranked list of matching pages. Example: Google.
17. **Header file:** a file with declarations of predefined functions and classes (such as `iostream.h`), included using `#include`.
18. **Data anomalies:** problems caused by redundancy in a database: insertion anomaly, deletion anomaly and update anomaly. Normalisation removes them.
19. **Template:** a feature that lets one function or class work with any data type. Example: `template <class T> T big(T a, T b)`.
20. **Inline function:** a function declared with `inline`. The compiler replaces each call with the function code, saving call overhead. Best for small functions.

---

## ✍️ Section B: Long answers (5 marks each)

### 📝 Q21. Run-time error with two examples
A run-time error occurs while the programme is running, after successful compilation. It stops the programme abnormally.

**Example 1: division by zero**
```cpp
int a = 10, b = 0;
cout << a / b;      // run-time error
```
**Example 2: array index out of range / file not found**
```cpp
int arr[5];
arr[10] = 3;        // invalid memory access
```
Other causes: insufficient memory, opening a missing file, invalid input. (Syntax errors are found at compile time, and logical errors give wrong output with no error message.)

### 📝 Q22. Two-dimensional array with a C++ programme
A two-dimensional array stores data as rows and columns (a matrix). Declaration: `int a[3][3];`. Elements are accessed as `a[row][col]`.

```cpp
#include <iostream.h>
int main() {
    int a[3][3], i, j, sum = 0;
    cout << "Enter 9 elements: ";
    for (i = 0; i < 3; i++)
        for (j = 0; j < 3; j++) {
            cin >> a[i][j];
            sum += a[i][j];
        }
    cout << "Matrix:\n";
    for (i = 0; i < 3; i++) {
        for (j = 0; j < 3; j++) cout << a[i][j] << " ";
        cout << endl;
    }
    cout << "Sum = " << sum;
    return 0;
}
```

### 📝 Q23. Programme for "volume of a square" (a square has no volume; this is almost certainly a cube or a square-based solid)
Write both versions. This is the safe approach in the exam:
```cpp
#include <iostream.h>
int main() {
    float side, volume;
    cout << "Enter side: ";
    cin >> side;
    volume = side * side * side;      // volume of a cube
    cout << "Volume = " << volume;
    return 0;
}
```
Add a note: "Area of the square = side × side." Also show the class-based version if you have time.

### 📝 Q24. DBMS vs RDBMS
| Basis | DBMS | RDBMS |
|---|---|---|
| Storage | Files | Tables (relations) |
| Relationships | Not maintained | Maintained by keys |
| Normalisation | Not supported | Supported |
| Users | Usually single | Multiple |
| Security | Lower | Higher |
| Data volume | Small | Large |
| Examples | File systems | MySQL, Oracle |

### 📝 Q25. Languages in a DBMS
- **DDL:** defines structure. CREATE, ALTER, DROP, RENAME, TRUNCATE.
- **DML:** manipulates data. SELECT, INSERT, UPDATE, DELETE.
- **DCL:** controls access. GRANT, REVOKE.
- **TCL:** manages transactions. COMMIT, ROLLBACK, SAVEPOINT.

### 📝 Q26. Stack using an array with push and pop
Use the full programme in `class12/02-data-structures.md` (section "Stack using an array").

---

<p align="center">⭐ <b>Study smart, practise daily, and score well!</b> ⭐</p>
