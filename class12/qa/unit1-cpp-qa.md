# 💻 Unit 1: Programming in C++: Questions and Answers

> 💻 **Bihar Board Computer Science** &nbsp;·&nbsp; *Class 12 · Unit 1 Q&A*  
> [🏠 Home](../../README.md)  ·  [📘 Class 11](../../class11/class11-notes.md)



## ⚡ Part A: Short Questions (2 marks)

**🔹 Q1. What is a class?**

> ✅ **Answer:** A class is a blueprint for creating objects. It groups data members (variables) and member functions together.

**🔹 Q2. What is an object?**

> ✅ **Answer:** An object is an instance of a class. It uses the memory and can call the member functions of the class.

**🔹 Q3. What is data hiding?**

> ✅ **Answer:** Data hiding means keeping data private so that outside code cannot change it directly. It is done with the `private` keyword.

**🔹 Q4. What is encapsulation?**

> ✅ **Answer:** Encapsulation means wrapping data and the functions that use the data into one unit, the class.

**🔹 Q5. What is polymorphism?**

> ✅ **Answer:** Polymorphism means "many forms". One function name can do different jobs. In C++ it is shown by function overloading.

**🔹 Q6. What is inheritance?**

> ✅ **Answer:** Inheritance means a new class (derived class) gets the properties of an old class (base class). It helps reuse code.

**🔹 Q7. What is a constructor?**

> ✅ **Answer:** A constructor is a special member function with the same name as the class. It runs automatically when an object is created and has no return type.

**🔹 Q8. What is a destructor?**

> ✅ **Answer:** A destructor is a special member function with the name `~ClassName`. It runs automatically when an object is destroyed. It has no arguments and no return type.

**🔹 Q9. What is function overloading?**

> ✅ **Answer:** Writing many functions with the same name but different parameters (number or type) is called function overloading.

**🔹 Q10. What is the scope resolution operator?**

> ✅ **Answer:** `::` is the scope resolution operator. It is used to define a member function outside the class: `void Student::show() { }`

**🔹 Q11. What is a pointer?**

> ✅ **Answer:** A pointer is a variable that stores the address of another variable. Example: `int *p = &a;`

**🔹 Q12. What is the use of `new` and `delete`?**

> ✅ **Answer:** `new` allocates memory at run time. `delete` frees that memory. Example: `int *p = new int; delete p;`

**🔹 Q13. What is an inline function?**

> ✅ **Answer:** A function written with the keyword `inline`. The compiler puts its code in place of each call, so the call is faster.

**🔹 Q14. What is a template?**

> ✅ **Answer:** A template lets one function or class work with different data types.

**🔹 Q15. What is a structure?**

> ✅ **Answer:** A structure is a user-defined data type that groups variables of different types under one name, using the `struct` keyword.

**🔹 Q16. What is the difference between a structure and a class?**

> ✅ **Answer:** Members of a structure are public by default. Members of a class are private by default. A class can hide data. A structure normally does not.

**🔹 Q17. What is a data file?**

> ✅ **Answer:** A data file stores data permanently on a disk. The two types are text files and binary files.

**🔹 Q18. What is the difference between a text file and a binary file?**

> ✅ **Answer:** A text file stores readable characters. A binary file stores data in raw bytes. Binary files are faster and smaller.

**🔹 Q19. What is a copy constructor?**

> ✅ **Answer:** A constructor that creates a new object as a copy of an existing object. Example: `Book(Book &b)`.

**🔹 Q20. What is a reference variable?**

> ✅ **Answer:** A reference variable is another name (alias) for an existing variable. Example: `int &r = a;`

---


## 📝 Part B: Long Questions (5 marks)

### 📝 Q1. Explain the main features of Object Oriented Programming.
- **Class and object:** a class is a blueprint, an object is its instance.
- **Data hiding:** private data is protected from outside access.
- **Encapsulation:** data and functions are bound together.
- **Abstraction:** only the necessary details are shown.
- **Inheritance:** a derived class reuses a base class.
- **Polymorphism:** one name, many forms.

**Advantages:** code reuse, data security, easy maintenance, and it models real-life things.

### 📝 Q2. Write a C++ program using a class to read and show student details.
```cpp
#include <iostream.h>
class Student {
    int roll;
    char name[20];
    float marks;
public:
    void input() {
        cout << "Enter roll, name, marks: ";
        cin >> roll >> name >> marks;
    }
    void show() {
        cout << "Roll: " << roll << endl;
        cout << "Name: " << name << endl;
        cout << "Marks: " << marks << endl;
    }
};
int main() {
    Student s;
    s.input();
    s.show();
    return 0;
}
```

### 📝 Q3. Explain constructors and their types with an example.
A constructor is called automatically when an object is made. Types:
1. **Default constructor:** no arguments. `Rect() { l = 0; b = 0; }`
2. **Parameterized constructor:** takes arguments. `Rect(int x, int y) { l = x; b = y; }`
3. **Copy constructor:** copies another object. `Rect(Rect &r) { l = r.l; b = r.b; }`
4. **Overloaded constructors:** many constructors in one class with different arguments.

```cpp
class Rect {
    int l, b;
public:
    Rect() { l = 0; b = 0; }
    Rect(int x, int y) { l = x; b = y; }
    Rect(Rect &r) { l = r.l; b = r.b; }
    int area() { return l * b; }
};
```
Rules: same name as the class, no return type, usually public.

### 📝 Q4. What is inheritance? Explain its types.
Inheritance lets a derived class use members of a base class.

| Type | Meaning |
|---|---|
| Single | one base, one derived |
| Multilevel | A → B → C (chain) |
| Multiple | one derived class has two or more bases |
| Hierarchical | one base, many derived classes |
| Hybrid | a mix of the above |

```cpp
class Person { protected: char name[20]; };
class Student : public Person { public: int roll; };
```
`protected` members can be used in the derived class but not outside.

### 📝 Q5. Write a program to create a text file and read it back.
```cpp
#include <fstream.h>
#include <iostream.h>
int main() {
    ofstream fout("note.txt");
    fout << "Hello Bihar Board";
    fout.close();

    ifstream fin("note.txt");
    char ch;
    while (fin.get(ch)) cout << ch;
    fin.close();
    return 0;
}
```

### 📝 Q6. Write a program to store and display student records using a binary file.
```cpp
#include <fstream.h>
#include <iostream.h>
class Student {
public:
    int roll; char name[20];
    void input() { cin >> roll >> name; }
    void show()  { cout << roll << " " << name << endl; }
};
int main() {
    Student s;
    ofstream f("stu.dat", ios::binary | ios::app);
    s.input();
    f.write((char*)&s, sizeof(s));
    f.close();

    ifstream g("stu.dat", ios::binary);
    while (g.read((char*)&s, sizeof(s))) s.show();
    g.close();
    return 0;
}
```

### 📝 Q7. Explain pointers with `new` and `delete`.
```cpp
int *p = new int;      // allocate one int
*p = 25;
cout << *p;
delete p;              // free memory

int *a = new int[5];   // allocate array
delete[] a;
```
- `&` gives the address of a variable. `*` gives the value stored at an address.
- For a pointer to a structure or object, use `->`: `ptr->roll`.

---


## 🧠 Part C: Objective Questions (MCQ)

**🧠 Q1.** Which operator accesses a member through an object?  
&emsp;**(A)** `->`  │  **(B)** `.`  │  **(C)** `::`  │  **(D)** `&`

**🧠 Q2.** The default access in a class is:  
&emsp;**(A)** public  │  **(B)** protected  │  **(C)** private  │  **(D)** none

**🧠 Q3.** The default access in a structure is:  
&emsp;**(A)** public  │  **(B)** private  │  **(C)** protected  │  **(D)** none

**🧠 Q4.** A constructor has the same name as:  
&emsp;**(A)** the object  │  **(B)** the class  │  **(C)** main  │  **(D)** the file

**🧠 Q5.** Which symbol starts a destructor name?  
&emsp;**(A)** `!`  │  **(B)** `~`  │  **(C)** `#`  │  **(D)** `&`

**🧠 Q6.** A constructor returns:  
&emsp;**(A)** int  │  **(B)** void  │  **(C)** nothing  │  **(D)** float

**🧠 Q7.** A destructor can be overloaded.  
&emsp;**(A)** Yes  │  **(B)** No  │  **(C)** Sometimes  │  **(D)** Only in main

**🧠 Q8.** Protected members can be used in:  
&emsp;**(A)** the class and derived classes  │  **(B)** anywhere  │  **(C)** only outside  │  **(D)** none

**🧠 Q9.** The header file for file handling is:  
&emsp;**(A)** iostream  │  **(B)** fstream  │  **(C)** stdio  │  **(D)** conio

**🧠 Q10.** The class used to read from a file is:  
&emsp;**(A)** ofstream  │  **(B)** ifstream  │  **(C)** iostream  │  **(D)** stream

**🧠 Q11.** The mode used to add data at the end of a file is:  
&emsp;**(A)** ios::in  │  **(B)** ios::out  │  **(C)** ios::app  │  **(D)** ios::ate

**🧠 Q12.** Which function detects the end of a file?  
&emsp;**(A)** end()  │  **(B)** eof()  │  **(C)** stop()  │  **(D)** last()

**🧠 Q13.** Which function writes an object to a binary file?  
&emsp;**(A)** put()  │  **(B)** write()  │  **(C)** print()  │  **(D)** putline()

**🧠 Q14.** Which operator allocates memory dynamically?  
&emsp;**(A)** malloc  │  **(B)** new  │  **(C)** alloc  │  **(D)** get

**🧠 Q15.** Which operator frees memory?  
&emsp;**(A)** free  │  **(B)** remove  │  **(C)** delete  │  **(D)** clear

**🧠 Q16.** A pointer to an object uses which operator to reach a member?  
&emsp;**(A)** `.`  │  **(B)** `->`  │  **(C)** `::`  │  **(D)** `&`

**🧠 Q17.** The scope resolution operator is:  
&emsp;**(A)** `:`  │  **(B)** `::`  │  **(C)** `;;`  │  **(D)** `->`

**🧠 Q18.** Function overloading is an example of:  
&emsp;**(A)** run-time polymorphism  │  **(B)** compile-time polymorphism  │  **(C)** inheritance  │  **(D)** abstraction

**🧠 Q19.** A class with two base classes shows:  
&emsp;**(A)** single inheritance  │  **(B)** multiple inheritance  │  **(C)** multilevel inheritance  │  **(D)** hierarchical inheritance

**🧠 Q20.** Wrapping data and functions into one unit is called:  
&emsp;**(A)** inheritance  │  **(B)** encapsulation  │  **(C)** polymorphism  │  **(D)** overloading

**🧠 Q21.** A pointer stores:  
&emsp;**(A)** a value  │  **(B)** an address  │  **(C)** a character  │  **(D)** a function

**🧠 Q22.** In `int *p = &a;`, `&a` means:  
&emsp;**(A)** value of a  │  **(B)** address of a  │  **(C)** square of a  │  **(D)** pointer of a

**🧠 Q23.** Which is NOT an OOP concept?  
&emsp;**(A)** Inheritance  │  **(B)** Polymorphism  │  **(C)** Compilation  │  **(D)** Encapsulation

**🧠 Q24.** `seekg()` moves the:  
&emsp;**(A)** put pointer  │  **(B)** get pointer  │  **(C)** file name  │  **(D)** object

**🧠 Q25.** `tellp()` returns the position of the:  
&emsp;**(A)** get pointer  │  **(B)** put pointer  │  **(C)** file size  │  **(D)** object

**🧠 Q26.** An inline function is:  
&emsp;**(A)** never called  │  **(B)** replaced by its code at the call  │  **(C)** always recursive  │  **(D)** a macro name

**🧠 Q27.** Which keyword is used to make a generic function?  
&emsp;**(A)** generic  │  **(B)** template  │  **(C)** type  │  **(D)** class only

**🧠 Q28.** `#define PI 3.14` is a:  
&emsp;**(A)** function  │  **(B)** macro  │  **(C)** class  │  **(D)** variable

**🧠 Q29.** `typedef` is used to:  
&emsp;**(A)** give a new name to a type  │  **(B)** create a loop  │  **(C)** delete a type  │  **(D)** include a file

**🧠 Q30.** An object is created from a:  
&emsp;**(A)** function  │  **(B)** class  │  **(C)** file  │  **(D)** header

### 🔑 Answer Key

| **Q** | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Ans** | **B** | **C** | **A** | **B** | **B** | **C** | **B** | **A** | **B** | **B** |

| **Q** | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Ans** | **C** | **B** | **B** | **B** | **C** | **B** | **B** | **B** | **B** | **B** |

| **Q** | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Ans** | **B** | **B** | **C** | **B** | **B** | **B** | **B** | **B** | **A** | **B** |

---

<p align="center">⭐ <b>Study smart, practise daily, and score well!</b> ⭐</p>
