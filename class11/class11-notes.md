# 📘 Class 11 Computer Science Notes

> 📘 **Bihar Board Computer Science** &nbsp;·&nbsp; *Class 11*  
> [🏠 Home](../README.md)  ·  [📘 Class 11](../class11/class11-notes.md)


Theory 70 marks: Computer Fundamentals 6, Programming Methodology 10, Introduction to C++ 44, Computer System Organisation 10.
Practical 30 marks: programme 10, project 10, practical file 5, viva 5.

Class 11 C++ basics also appear in Class 12 papers, so revise them.

---

## 📘 Unit 1: Computer Fundamentals (6 marks)

- **Functional components:** input unit, CPU (ALU + control unit + registers), memory, output unit.
- **Booting:** loading the operating system into memory when the computer starts. *Cold boot* = from power off. *Warm boot* = restart.
- **Software types:**
  - **System software:** operating system, compilers, interpreters, assemblers.
  - **Utility software:** antivirus, disk cleaner, backup.
  - **Application software:** word processor, spreadsheet.
- **Language translators:**
  - **Assembler:** assembly language to machine code.
  - **Compiler:** translates the whole program at once. C++ uses a compiler.
  - **Interpreter:** translates and runs line by line.
- **Operating system:** the program that manages hardware and software resources.
  - Functions: process management, memory management, file management, device management.
  - Types: interactive (GUI), time sharing, real time, distributed.
  - Examples: Windows, Linux, UNIX, Solaris, Mac OS.
- OS tasks: directory listing, renaming, deleting, copying files, installation and removal of applications.

---

## 📘 Unit 2: Programming Methodology (10 marks)

- **Good programming:** modular approach, clear and simple expressions, meaningful identifier names, comments, indentation, documentation.
- **Types of errors:**
  - **Syntax error:** violation of language rules (missing `;`). Detected at compile time.
  - **Run-time error:** occurs during execution. Examples: division by zero, array index out of range, file not found.
  - **Logical error:** the programme runs but gives the wrong result (using `+` instead of `*`).
- **Problem solving steps:** understand the problem, identify inputs and outputs, design step-by-step solution (algorithm), break into simple steps, identify arithmetic and logical operations, code, test and debug.
- **Algorithm:** finite sequence of steps to solve a problem.
- **Flowchart:** diagrammatic representation of an algorithm.
- **Control structures:** sequence, selection (conditional) and iteration (looping, finite or infinite).

---

## 📘 Unit 3: Introduction to C++ (44 marks)

### 🔹 Structure of a C++ programme
```cpp
#include <iostream.h>      // header file (preprocessor directive)
int main() {               // main function
    cout << "Hello";       // output
    return 0;
}
```
- Preprocessor directives start with `#`.
- Single-line comment: `//`. Multi-line comment: `/* ... */`.
- Statements end with `;`.

### 🔹 Tokens
Smallest units of a programme: **keywords**, **identifiers**, **constants (literals)**, **operators**, **punctuators**.
- **Keywords:** reserved words (`int`, `while`, `for`, `do`, `if`, `else`, `switch`).
- **Identifiers:** names of variables and functions. Letters, digits and underscore only, cannot start with a digit, cannot be a keyword. (`abc2` valid, `ab%c` invalid.)

### 🔹 Data types
- Built-in: `char` (1 byte), `int` (2 or 4 bytes; compiler dependent), `float` (4 bytes), `double` (8 bytes).
- Array is a derived type, not a basic type.
- Modifiers: `signed`, `unsigned`, `long`, `short`.
- Constants: integer, character (`'A'`, `'\n'`, `'\t'`), floating point, string (`"Hello"`).
- `const` makes a variable read-only.

**Escape sequences:** `\n` new line, `\t` tab, `\a` alert, `\\` backslash.

### 🔹 Input / Output
```cpp
cin >> x;          // extraction operator >>
cout << x;         // insertion operator <<
cout << "Sum = " << a + b << endl;   // cascading, endl = new line
setw(5)            // from iomanip.h, sets field width
gets(str); puts(str);   // stdio.h
```

### 🔹 Operators
| Type | Operators |
|---|---|
| Arithmetic | `+ - * / %` (`%` is the modulus operator: remainder) |
| Unary | `-` |
| Increment / decrement | `++ --` (pre: `++n`, post: `n++`) |
| Relational | `> >= < <= == !=` |
| Logical | `!` (NOT), `&&` (AND), `||` (OR) |
| Conditional | `condition ? true_value : false_value` |
| Shorthand assignment | `+= -= *= /= %=` |

- Precedence: `()` then unary, then `* / %`, then `+ -`, then relational, then logical, then assignment.
- Type casting: `(float)a / b`.
- Automatic type conversion promotes to the larger type.

### 🔹 Control flow
```cpp
if (marks >= 33) cout << "Pass"; else cout << "Fail";

switch (ch) {
    case 1: cout << "One"; break;
    default: cout << "Other";
}

for (int i = 1; i <= 5; i++) cout << i;
while (i <= 5) { cout << i; i++; }
do { cout << i; i++; } while (i <= 5);    // runs at least once
```
- `break` leaves a loop or switch.
- Nested if, nested switch, nested loops are allowed.

### 🔹 Programmes to know
```cpp
// Largest of three
if (a > b && a > c) cout << a; else if (b > c) cout << b; else cout << c;

// Factorial
long f = 1; for (int i = 1; i <= n; i++) f *= i;

// Palindrome / reverse number
int rev = 0; while (n > 0) { rev = rev * 10 + n % 10; n /= 10; }

// Prime check
bool prime = n > 1; for (int i = 2; i * i <= n; i++) if (n % i == 0) prime = false;

// Fibonacci
int a = 0, b = 1; for (int i = 0; i < n; i++) { cout << a; int t = a + b; a = b; b = t; }
```

### 🔹 Arrays (1D)
```cpp
int a[10];                       // declaration
int b[5] = {1, 2, 3, 4, 5};      // initialisation
for (int i = 0; i < 5; i++) sum += b[i];
```
Common tasks: sum, product, average, linear search, maximum/minimum.

### 🔹 Strings
- A string is a character array ending with `'\0'`. `char name[20];`
- `string.h`: `strlen()`, `strcpy()`, `strcat()`, `strcmp()`, `strcmpi()`.
- `ctype.h`: `isalnum()`, `isalpha()`, `isdigit()`, `islower()`, `isupper()`, `tolower()`, `toupper()`.
- `math.h`: `fabs()`, `log()`, `log10()`, `pow()`, `sqrt()`, `sin()`, `cos()`, `abs()`.
- `stdlib.h`: `randomize()`, `random()`.

### 🔹 User-defined functions
```cpp
int add(int a, int b);            // prototype
int add(int a, int b) { return a + b; }   // definition
int c = add(5, 3);                // call
```
- Default argument: `void f(int a, int b = 10);`
- Call by value (copy, original unchanged) vs call by reference (`int &a`, original changed).
- Default return type in older C++ is `int`. Use `void` for no return value.
- Scope: local variables (inside function) vs global variables (outside all functions).
- Function ends its declaration with `;`.

### 🔹 Two-dimensional arrays
```cpp
int m[3][3];
for (int i = 0; i < 3; i++)
    for (int j = 0; j < 3; j++) cin >> m[i][j];
// sum of diagonal elements: m[i][i]
```

### 🔹 Event programming (games, for the project)
Memory game, tic-tac-toe, Hangman, Cows and Bulls.

---

## 📘 Unit 4: Computer System Organisation (10 marks)

### 🔹 Number systems
| System | Base | Digits |
|---|---|---|
| Binary | 2 | 0, 1 |
| Octal | 8 | 0 to 7 |
| Decimal | 10 | 0 to 9 |
| Hexadecimal | 16 | 0 to 9, A to F |

A digit's value depends on its **position** (positional number system).

**Conversions**
- Decimal to binary: divide by 2 repeatedly, read remainders bottom to top. 13 = 1101₂.
- Binary to decimal: multiply each bit by a power of 2. 1101₂ = 8 + 4 + 0 + 1 = 13.
- Binary to octal: group into 3 bits. 101₂ = 5₈. So the 3-bit binary of 5₈ is **101**.
- Binary to hex: group into 4 bits. 1111 0000₂ = F0₁₆.
- **2's complement:** invert all bits, add 1. For 5 (0101): invert 1010, add 1 gives 1011 (= −5).

### 🔹 Character encoding
- **ASCII:** 7-bit code, 128 characters. (A = 65, a = 97, 0 = 48.)
- **ISCII:** Indian Script Code for Information Interchange (8-bit).
- **UNICODE:** universal code covering all languages.

### 🔹 Processors and CPU
- **Microprocessor:** CPU on a single chip. Clock speed measured in MHz or GHz. 16, 32 and 64-bit processors.
- **CISC** (Complex Instruction Set) vs **RISC** (Reduced Instruction Set).
- **Buses:** address bus (carries addresses), data bus (carries data), control bus.
- **Registers:** accumulator (stores ALU results), instruction register (holds current instruction), programme counter (address of the next instruction).
- Common CPUs: Intel Pentium, Celeron, Xeon, AMD, Cyrix. Heat sink and CPU fan cool the CPU.

### 🔹 Memory
| Type | Detail |
|---|---|
| **Cache (L1, L2)** | Very fast memory between CPU and RAM |
| **RAM** | Volatile main memory (DRAM, SDRAM) |
| **ROM** | Non-volatile (PROM, EPROM) |
| **Buffer** | Temporary storage during data transfer |
| **Secondary** | Hard disk, CD/DVD, floppy |

Access time: time to read or write data.

### 🔹 Ports and connectors
Serial (COM), parallel (LPT), USB, PS/2, SCSI, PCI, infrared (IR), audio and mic sockets, power connector, monitor connector.

### 🔹 Peripherals
- **Keyboards:** QWERTY, Inscript, multilingual, Dvorak.
- **Printers:** dot matrix, line, inkjet / deskjet / bubblejet, laser.
- **Power supply:** SMPS (Switched Mode Power Supply). Units: volt, ampere, watt.
- **Power conditioning:** voltage stabiliser, CVT, UPS (online and offline).

---

## 🎯 Class 11 high-yield list
> 1. Number conversions (practice 10 each way).
> 2. Types of errors and examples.
> 3. C++ tokens, data types, operators.
> 4. Loops: `for`, `while`, `do-while`.
> 5. 1D and 2D array programmes.
> 6. String and character functions.
> 7. Functions: call by value vs reference.
> 8. Memory types, ports, printers.
>

---

<p align="center">⭐ <b>Study smart, practise daily, and score well!</b> ⭐</p>
