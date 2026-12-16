
# 📝 Model Paper 2026 (Set A, Code 26/XII/732): Computer Science (Solved)

> 📝 **Bihar Board Computer Science** &nbsp;·&nbsp; *Solved Paper*  
> [🏠 Home](README.md)  ·  [📝 2026 Paper](2026-paper-solved.md)


Paper codes: [122/221/328], 26/XII/732 (theory) and XII/PR/805 (practical). Answers marked **(likely)** are ambiguous because of the wording or a misprint. Check them with your teacher or textbook.

## 🧠 Section A: MCQ answer key (Q1 to Q70)

| Q | Ans | Q | Ans | Q | Ans | Q | Ans |
|---|---|---|---|---|---|---|---|
| 1 | B (OR gate) | 2 | C (NAND gate) | 3 | B (Logic) | 4 | A (A) |
| 5 | C (Array) | 6 | B (Stack) | 7 | B (Stack) | 8 | A (AND) |
| 9 | B (Stack) | 10 | C (Graph) | 11 | A (`int x;`) | 12 | B (`//comment`, printed as `\|\|comment`) (likely) |
| 13 | B (`==`) | 14 | B (C) | 15 | D (95) (likely) | 16 | A (Hierarchical) |
| 17 | A (Structured Query Language) | 18 | B (Foreign key) | 19 | B (INSERT) | 20 | D (WHERE) |
| 21 | C (Counts the number of rows) | 22 | D (All of these) | 23 | D (All of these) | 24 | C (REMOVE) |
| 25 | C (UPDATE) | 26 | D (All of these) | 27 | D (Full duplex) | 28 | D (Connectivity) |
| 29 | A (Printer) | 30 | C (Repeater) | 31 | C (Presentation layer) | 32 | C (Transport layer) |
| 33 | C (Top level domain) | 34 | B (`@`) | 35 | D (Stack) | 36 | D (Tree) |
| 37 | D (Queue) | 38 | A (Stack) | 39 | A (Linked list) | 40 | A (Priority Queue) |
| 41 | C (if statement) | 42 | C (float) | 43 | D (all of these) | 44 | C (break) |
| 45 | B (default) | 46 | A (if-else) | 47 | B (`!`) | 48 | B (`<<`) |
| 49 | A (`:` and `?`) | 50 | A (if inside another if) | 51 | C (`<iostream.h>`) | 52 | A (`>>`) |
| 53 | B (int) | 54 | B (`main()`) | 55 | C (do-while) | 56 | D (goto) |
| 57 | C (`num1`) | 58 | B (A way to store and organize data) | 59 | D (Dequeue) | 60 | B (Dynamic size) |
| 61 | B (Filters rows based on a condition) | 62 | B (0) | 63 | B (Idempotent law) | 64 | A (0) |
| 65 | B (RAM) | 66 | D (Bit) | 67 | D (Bluetooth) | 68 | D (`void`) (likely) |
| 69 | C (void function) | 70 | A (All types of loop) | | | | |

### 🔹 Reasons for the trickier answers
- **Q4:** A(A+B) = AA + AB = A + AB = A(1+B) = **A** (absorption law).
- **Q12:** C++ comments are `//` (single line) and `/* */`. The option printed as `\|\|comment` is a `//comment` that the print has distorted. `#` starts a preprocessor directive and `**` is not a comment.
- **Q15:** Reserved keywords differ by C++ standard (about 95 including the alternative tokens). 95 is the textbook figure, but 48 and 63 also appear in older books. Use your textbook's number.
- **Q24:** SELECT, INSERT, UPDATE and DELETE are SQL commands. There is no `REMOVE`.
- **Q43:** if-else-ladder, nested if and switch are all used to test several conditions.
- **Q56:** `goto` is a jump statement. if, if-else and switch are decision control statements.
- **Q62:** A AND 0 = 0 (null law).
- **Q63:** A + A = A is the idempotent law.
- **Q64:** The complement of 1 is 0.
- **Q68:** C++ has no keyword called "define" or "function". Of the options given, `void` is the only real keyword used in a function definition (return type). Likely intended answer: `void`.
- **Q70:** Any loop (for, while, do-while) can be nested inside any other loop.

---

## ✍️ Section B: Short answers (2 marks each, any 10)

1. **Data structure:** a way of storing and organising data in memory so that it can be accessed and modified efficiently. Examples: array, stack, queue, linked list, tree, graph.
2. **Stack vs queue:** a stack follows LIFO (Last In First Out). Insertion (push) and deletion (pop) happen at the same end, called top. A queue follows FIFO (First In First Out). Insertion (enqueue) happens at the rear and deletion (dequeue) at the front.
3. **Pointer in data structures:** a pointer stores the address of another variable. It is used to link nodes in a linked list, tree or graph, and to allocate memory dynamically with `new` and `delete`.
4. **Linked list:** a linear data structure made of nodes. Each node holds data and a pointer to the next node. The nodes need not be in contiguous memory. Types: singly, doubly and circular linked list.
5. **`#include` in C++:** a preprocessor directive that inserts the contents of a header file into the programme before compiling. Example: `#include <iostream>` gives access to `cout` and `cin`.
6. **Function:** a named block of code that performs one task and can be called many times. It makes a programme modular and reusable. Example: `int add(int a, int b) { return a + b; }`.
7. **Loop:** a control structure that repeats a block of statements while a condition is true. C++ has `for`, `while` and `do-while` loops.
8. **Class in C++:** a user-defined data type that groups data members and member functions. It is the blueprint for objects. Example: `class Student { int roll; public: void show(); };`.
9. **Router:** a network device that connects different networks and forwards data packets between them using the best path, based on IP addresses.
10. **Protocol:** a set of rules that defines how data is formatted, sent and received between devices on a network. Examples: HTTP, FTP, TCP/IP, SMTP.
11. **Computer network:** a group of two or more computers and devices connected by cables or wireless links to share data and resources such as files, printers and the Internet.
12. **Database:** an organised collection of related data stored so that it can be easily accessed, managed and updated. Example: the student records of a school.
13. **Primary key:** a column (or set of columns) that uniquely identifies each row of a table. It cannot be NULL or duplicate. Example: `RollNo` in a Student table.
14. **SELECT statement:** it retrieves data from one or more tables. Example: `SELECT Name, Salary FROM Employee WHERE Salary > 30000;`.
15. **Table in DBMS:** the basic storage object of a database. Data is stored in rows (records) and columns (fields).
16. **Boolean algebra:** the algebra of variables that take only the values 0 and 1 (false and true), using the operators AND, OR and NOT. It is the basis of digital circuit design (George Boole).
17. **Basic Boolean operations:** AND (`.`) gives 1 only when all inputs are 1. OR (`+`) gives 1 when any input is 1. NOT (`'` or bar) inverts the input.
18. **Array in C++:** a collection of elements of the same data type stored in contiguous memory and accessed by an index starting at 0. Example: `int marks[5] = {70, 80, 65, 90, 75};`.
19. **C++:** an object-oriented programming language developed by Bjarne Stroustrup at Bell Labs in 1979 as an extension of C. It supports classes, inheritance, polymorphism and encapsulation.
20. **Recursion:** a technique in which a function calls itself until a base condition is met. Example: factorial, where `fact(n) = n * fact(n-1)` and `fact(0) = 1`.

---

## ✍️ Section B: Long answers (5 marks each, any 3)

### 📝 Q21. Stack, its operations (push, pop, peek) with examples
A **stack** is a linear data structure that follows the **LIFO** (Last In First Out) principle. Insertion and deletion take place only at one end, called the **top**. Example: a pile of plates, or the Undo feature in an editor.

| Operation | Meaning |
|---|---|
| `push(x)` | Insert element `x` at the top. If the stack is full, this is **overflow**. |
| `pop()` | Remove and return the top element. If the stack is empty, this is **underflow**. |
| `peek()` | Return the top element without removing it. |

**Example:** start with an empty stack.
- push(10), push(20), push(30) gives the stack 10, 20, 30 (30 is on top).
- peek() returns 30 and the stack is unchanged.
- pop() removes 30, so the stack is 10, 20.

```cpp
#include <iostream>
using namespace std;
#define MAX 5

class Stack {
    int a[MAX], top;
public:
    Stack() { top = -1; }
    void push(int x) {
        if (top == MAX - 1) cout << "Stack Overflow\n";
        else a[++top] = x;
    }
    void pop() {
        if (top == -1) cout << "Stack Underflow\n";
        else cout << "Popped: " << a[top--] << endl;
    }
    void peek() {
        if (top == -1) cout << "Stack is empty\n";
        else cout << "Top: " << a[top] << endl;
    }
};

int main() {
    Stack s;
    s.push(10); s.push(20); s.push(30);
    s.peek();   // Top: 30
    s.pop();    // Popped: 30
    s.peek();   // Top: 20
    return 0;
}
```
Uses: function call management, recursion, undo/redo, expression evaluation, depth-first search.

### 📝 Q22. Linked list and its types
A **linked list** is a linear data structure that stores elements in **nodes**. Each node has a **data** part and a **pointer (link)** to the next node. Nodes are created dynamically and need not be in contiguous memory. The first node is called **head**, and the last node points to `NULL`.

```cpp
struct Node {
    int data;
    Node *next;
};
```

**Types:**
1. **Singly linked list:** each node points only to the next node. Traversal is in one direction. `[10|•]→[20|•]→[30|NULL]`
2. **Doubly linked list:** each node has two pointers, `prev` and `next`, so traversal works in both directions. `NULL←[10]⇄[20]⇄[30]→NULL`
3. **Circular linked list:** the last node points back to the first node instead of NULL. It can be singly or doubly circular.

**Advantages:** dynamic size, easy insertion and deletion (no shifting). **Disadvantages:** no direct access by index and extra memory for pointers.

### 📝 Q23. Constructor and destructor: types and roles in memory management
**Constructor:** a special member function with the same name as the class and no return type. It is called automatically when an object is created and initialises the data members. It can also allocate memory dynamically.

**Types of constructor:**
1. **Default constructor:** takes no arguments. `Student() { roll = 0; }`
2. **Parameterised constructor:** takes arguments to set values. `Student(int r) { roll = r; }`
3. **Copy constructor:** creates an object from another object. `Student(Student &s) { roll = s.roll; }`

**Destructor:** a special member function with the class name preceded by `~`. It takes no arguments, has no return type and cannot be overloaded. It is called automatically when the object goes out of scope or is deleted, and it releases resources.

**Role in memory management:** the constructor allocates memory with `new` and the destructor releases it with `delete`. This prevents memory leaks.

```cpp
#include <iostream>
using namespace std;

class Demo {
    int *p;
public:
    Demo(int n) {           // constructor allocates memory
        p = new int[n];
        cout << "Memory allocated\n";
    }
    ~Demo() {               // destructor frees memory
        delete[] p;
        cout << "Memory released\n";
    }
};

int main() {
    Demo d(5);
    return 0;               // destructor is called here
}
```

### 📝 Q24. Function overloading and operator overloading
**Function overloading:** defining several functions with the **same name** but different **parameter lists** (number, type or order of parameters) in the same scope. The compiler chooses the right one at compile time (compile-time polymorphism).

```cpp
int add(int a, int b)        { return a + b; }
float add(float a, float b)  { return a + b; }
int add(int a, int b, int c) { return a + b + c; }
```

**Operator overloading:** giving an existing operator an extra meaning for user-defined types (objects), using the keyword `operator`.

```cpp
class Complex {
    int re, im;
public:
    Complex(int r = 0, int i = 0) { re = r; im = i; }
    Complex operator+(Complex c) {
        return Complex(re + c.re, im + c.im);
    }
    void show() { cout << re << " + " << im << "i\n"; }
};
// Complex c3 = c1 + c2;
```

| Function overloading | Operator overloading |
|---|---|
| Same function name, different parameters | Gives a new meaning to an operator for objects |
| Uses the function name | Uses the `operator` keyword |
| Any user function can be overloaded | `::`, `.`, `.*`, `?:` and `sizeof` cannot be overloaded |
| The parameter list distinguishes the functions | The operand types distinguish the meaning |

### 📝 Q25. OSI model and its seven layers
The **OSI (Open Systems Interconnection) model** is a reference model by ISO that divides network communication into **seven layers**. Each layer has a defined function and talks to the layers above and below it.

| No. | Layer | Function | Examples |
|---|---|---|---|
| 7 | Application | Gives network services to user applications | HTTP, FTP, SMTP, DNS |
| 6 | Presentation | Data translation, encryption and decryption, compression | SSL, JPEG |
| 5 | Session | Starts, manages and ends sessions between devices | NetBIOS, RPC |
| 4 | Transport | End-to-end delivery, segmentation, error and flow control | TCP, UDP |
| 3 | Network | Logical addressing and routing of packets | IP, router |
| 2 | Data Link | Frames, MAC addressing, error detection on a link | Ethernet, switch, bridge |
| 1 | Physical | Transmits raw bits over the medium | Cables, hub, repeater |

Memory aid, top to bottom: **A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing.

### 📝 Q26. SQL and its command types (DDL, DML, DCL, TCL)
**SQL (Structured Query Language)** is the standard language used to create, access and manage data in a relational database (RDBMS).

| Type | Full form | Purpose | Commands and examples |
|---|---|---|---|
| **DDL** | Data Definition Language | Defines or changes the structure of database objects | `CREATE TABLE Student(Roll INT, Name VARCHAR(20));` `ALTER TABLE Student ADD Age INT;` `DROP TABLE Student;` `TRUNCATE TABLE Student;` |
| **DML** | Data Manipulation Language | Adds, changes and reads data | `INSERT INTO Student VALUES(1,'Ravi');` `UPDATE Student SET Name='Ram' WHERE Roll=1;` `DELETE FROM Student WHERE Roll=1;` `SELECT * FROM Student;` |
| **DCL** | Data Control Language | Controls access and permissions | `GRANT SELECT ON Student TO user1;` `REVOKE SELECT ON Student FROM user1;` |
| **TCL** | Transaction Control Language | Manages transactions | `COMMIT;` `ROLLBACK;` `SAVEPOINT sp1;` |

(`SELECT` is sometimes classed separately as DQL, Data Query Language.)

---

## 🧪 Practical paper (XII/PR/805)

Marks: Logic 5, Documentation 2, Output presentation 3 (10 marks per programme). Project work 5, practical file 5, viva-voce 5, total 30.

### Part A: C++ programmes (answer any one, 10 marks)

#### 1. Factorial of a given integer
```cpp
#include <iostream>
using namespace std;

int main() {
    int n;
    unsigned long long fact = 1;
    cout << "Enter a number: ";
    cin >> n;
    if (n < 0)
        cout << "Factorial is not defined for negative numbers";
    else {
        for (int i = 1; i <= n; i++)
            fact *= i;
        cout << "Factorial of " << n << " = " << fact;
    }
    return 0;
}
```
Output: for `5`, `Factorial of 5 = 120`.

#### 2. Sort an array in ascending order
```cpp
#include <iostream>
using namespace std;

int main() {
    int a[50], n, t;
    cout << "Enter number of elements: ";
    cin >> n;
    cout << "Enter " << n << " elements: ";
    for (int i = 0; i < n; i++) cin >> a[i];

    for (int i = 0; i < n - 1; i++)           // bubble sort
        for (int j = 0; j < n - i - 1; j++)
            if (a[j] > a[j + 1]) {
                t = a[j]; a[j] = a[j + 1]; a[j + 1] = t;
            }

    cout << "Sorted array: ";
    for (int i = 0; i < n; i++) cout << a[i] << " ";
    return 0;
}
```
Output: for `5 2 9 1 3`, `Sorted array: 1 2 3 5 9`.

#### 3. Friend function
A friend function is not a member of a class but can access its private and protected members.
```cpp
#include <iostream>
using namespace std;

class Box {
    int length;
public:
    Box(int l) { length = l; }
    friend void showLength(Box b);      // friend declaration
};

void showLength(Box b) {                // not a member function
    cout << "Length = " << b.length;    // accesses private data
}

int main() {
    Box b(25);
    showLength(b);
    return 0;
}
```
Output: `Length = 25`.

#### 4. Fibonacci series up to n terms
```cpp
#include <iostream>
using namespace std;

int main() {
    int n, a = 0, b = 1, c;
    cout << "Enter number of terms: ";
    cin >> n;
    cout << "Fibonacci series: ";
    for (int i = 1; i <= n; i++) {
        cout << a << " ";
        c = a + b;
        a = b;
        b = c;
    }
    return 0;
}
```
Output: for `7`, `0 1 1 2 3 5 8`.

#### 5. Check whether a number is even or odd
```cpp
#include <iostream>
using namespace std;

int main() {
    int n;
    cout << "Enter a number: ";
    cin >> n;
    if (n % 2 == 0)
        cout << n << " is Even";
    else
        cout << n << " is Odd";
    return 0;
}
```
Output: for `7`, `7 is Odd`.

### Part B: SQL queries (answer any one, 5 marks)
These use the table `Employee(EmpID, EmpName, Department, Salary)`.

#### 6. Create the Employee table
```sql
CREATE TABLE Employee (
    EmpID      INT PRIMARY KEY,
    EmpName    VARCHAR(30),
    Department VARCHAR(20),
    Salary     DECIMAL(10,2)
);
```

#### 7. Total salary paid to all employees
```sql
SELECT SUM(Salary) AS Total_Salary FROM Employee;
```

#### 8. Employees whose salary is between Rs. 30,000 and Rs. 40,000
```sql
SELECT * FROM Employee
WHERE Salary BETWEEN 30000 AND 40000;
```
`BETWEEN` includes both 30000 and 40000.
