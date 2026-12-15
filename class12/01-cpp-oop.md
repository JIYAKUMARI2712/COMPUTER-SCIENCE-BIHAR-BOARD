# 💻 Unit 1: Programming in C++ (30 marks)

> 💻 **Bihar Board Computer Science** &nbsp;·&nbsp; *Class 12 · Unit 1*  
> [🏠 Home](../README.md)  ·  [📘 Class 11](../class11/class11-notes.md)


## 📌 1. Review and basics

- `typedef` gives a new name to an existing type: `typedef unsigned int uint;`
- `#define` defines a macro (no semicolon): `#define PI 3.14`
- A user-defined data type (structure, class) lets you group related data.

## 📌 2. Structures

```cpp
#include <iostream>
using namespace std;

struct Student {
    int roll;
    char name[20];
    float marks;
};

void show(Student s) {              // pass by value
    cout << s.roll << " " << s.name << " " << s.marks << endl;
}
void update(Student &s) {           // pass by reference
    s.marks += 5;
}
int main() {
    Student s1 = {1, "Ravi", 78.5};
    show(s1);
    update(s1);
    Student arr[3];                 // array of structures
    for (int i = 0; i < 3; i++) {
        cin >> arr[i].roll >> arr[i].name >> arr[i].marks;
    }
    return 0;
}
```

- Access members with the dot operator (`s1.roll`). Use `->` with a pointer to a structure.
- Structure members are public by default.

## 🧩 3. Object-Oriented Programming concepts

| Concept | Meaning |
|---|---|
| **Object** | An instance of a class, with data and behaviour |
| **Class** | A blueprint or user-defined type that binds data and functions |
| **Data hiding** | Private data cannot be accessed from outside the class |
| **Data encapsulation** | Wrapping data and functions into one unit (the class) |
| **Abstraction** | Showing only essential features and hiding implementation |
| **Inheritance** | A new class (derived) acquires properties of an existing class (base). Gives reusability |
| **Polymorphism** | "Many forms": one name, different behaviour (function overloading) |
| **Abstract class** | A class that cannot be instantiated (has a pure virtual function) |
| **Concrete class** | A class whose objects can be created |

**Advantages of OOP:** reusability, data security, easier maintenance, models real-world entities, less redundancy.

**Procedural vs OOP:** procedural programs focus on functions and use top-down design, with data open to all functions. OOP focuses on objects and uses bottom-up design, with data hidden.

## 🧩 4. Class: definition and members

```cpp
class Rectangle {
    int length, breadth;            // private by default
public:
    void input() {                  // defined inside the class
        cin >> length >> breadth;
    }
    int area();                     // declared here
};
int Rectangle::area() {             // defined outside with ::
    return length * breadth;
}
int main() {
    Rectangle r;
    r.input();
    cout << r.area();
}
```

- Default visibility in a class is **private**. In a struct it is public.
- `::` is the scope resolution operator.
- Objects as function arguments can be passed by value or by reference.
- Array of objects: `Rectangle r[5];`

## 🏗️ 5. Constructor and destructor

**Constructor:** special member function called automatically when an object is created.
- Same name as the class, no return type (not even void). It is usually public.

Types: default, parameterized, copy, overloaded, and a constructor with default arguments (for example `Book(int p, float pr = 100)`, used instead of, not alongside, the parameterized one below).

```cpp
class Book {
    int pages; float price;
public:
    Book() { pages = 0; price = 0; }                          // default
    Book(int p, float pr) { pages = p; price = pr; }          // parameterized
    Book(Book &b) { pages = b.pages; price = b.price; }       // copy
    ~Book() { cout << "Destroyed"; }                          // destructor
};
```

**Destructor:** called automatically when an object is destroyed.
- Name is `~ClassName`. It takes no arguments, returns nothing and cannot be overloaded.

## ⚙️ 6. Polymorphism: function overloading

Same function name, different parameters.

```cpp
int add(int a, int b)        { return a + b; }
double add(double a, double b) { return a + b; }
```

C++ supports 2 types: **compile-time** (function/operator overloading) and **run-time** (virtual functions).

## 🧬 7. Inheritance

```cpp
class Person { protected: char name[20]; public: void getName() { cin >> name; } };
class Student : public Person { int roll; public: void getRoll() { cin >> roll; } };
```

Types: single, multilevel, multiple, hierarchical, hybrid.

| Base member | Public inheritance | Protected inheritance | Private inheritance |
|---|---|---|---|
| public | public | protected | private |
| protected | protected | protected | private |
| private | not accessible | not accessible | not accessible |

- `protected` members are accessible in derived classes but not outside.

## 📁 8. Data file handling

Header: `<fstream.h>` or `<fstream>`. Classes: `ifstream` (read), `ofstream` (write), `fstream` (both).

**File modes:** `ios::in`, `ios::out`, `ios::app` (append), `ios::binary`, `ios::ate`, `ios::trunc`.

**Text file: write and read**
```cpp
#include <fstream>
#include <iostream>
using namespace std;
int main() {
    ofstream fout("data.txt");
    fout << "Hello Bihar Board";
    fout.close();

    ifstream fin("data.txt");
    char ch;
    while (fin.get(ch)) cout << ch;     // or: while (!fin.eof())
    fin.close();
}
```

**Binary file: write and read an object**
```cpp
class Student { public: int roll; char name[20]; };
Student s;
ofstream f("stu.dat", ios::binary | ios::app);
f.write((char*)&s, sizeof(s));
f.close();

ifstream g("stu.dat", ios::binary);
while (g.read((char*)&s, sizeof(s))) cout << s.roll << s.name << endl;
g.close();
```

| Function | Use |
|---|---|
| `open()`, `close()` | Open or close a file |
| `get()`, `put()` | Read or write one character |
| `getline()` | Read a line |
| `read()`, `write()` | Binary I/O |
| `eof()` | Detect end of file |
| `seekg()`, `seekp()` | Move get or put pointer |
| `tellg()`, `tellp()` | Return get or put pointer position |

**Text vs binary file:** a text file stores data as readable characters with newline translation. A binary file stores raw bytes, is faster and more compact.

## 👉 9. Pointers

```cpp
int a = 10;
int *p = &a;        // p holds the address of a
cout << *p;         // 10 (dereference)
```

- `&` is the address-of operator and `*` is the dereference operator.
- Dynamic memory: `int *q = new int;` then `delete q;`. For arrays: `int *arr = new int[5]; delete[] arr;`
- Array of pointers: `int *ap[5];`. Pointer to an array: `int (*pa)[5];`
- A function can return a pointer.
- Reference variable (alias): `int &r = a;`
- Call by reference can use pointers or references.
- Pointer to a structure uses `->`: `ptr->roll`
- Self-referential structure (for linked lists):
```cpp
struct Node { int data; Node *next; };
```

## 📌 10. Other 2-mark topics

- **Inline function:** the compiler replaces the call with the function body, which reduces call overhead. Declared with `inline`.
- **Template:** one generic function or class that works with any data type.
```cpp
template <class T>
T maxOf(T a, T b) { return (a > b) ? a : b; }
```
- **Private variable:** a data member accessible only inside its own class.
- **Header file:** contains declarations of predefined functions and classes (`iostream.h`, `string.h`) and is included with `#include`.
- **Linker:** combines the object code with library files to produce an executable.
- **Run-time error:** occurs while the program is running, for example divide by zero or file not found.
- **Data file:** a file stored on disk used to save data permanently.

## 🎯 Most likely exam questions (Unit 1)
>
> - Define class and object with a programme.
> - Constructor and destructor (types, features).
> - Inheritance and its types, with an example.
> - Difference between text and binary files, and file operations programmes.
> - Function overloading, inline function, template.
> - Pointers: `new` and `delete`, `->` operator.
> - Structure vs class.
>

---

<p align="center">⭐ <b>Study smart, practise daily, and score well!</b> ⭐</p>
