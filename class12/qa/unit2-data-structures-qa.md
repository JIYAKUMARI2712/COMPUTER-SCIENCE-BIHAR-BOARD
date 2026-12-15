# 🧱 Unit 2: Data Structures: Questions and Answers

> 🧱 **Bihar Board Computer Science** &nbsp;·&nbsp; *Class 12 · Unit 2 Q&A*  
> [🏠 Home](../../README.md)  ·  [📘 Class 11](../../class11/class11-notes.md)



## ⚡ Part A: Short Questions (2 marks)

**🔹 Q1. What is a data structure?**

> ✅ **Answer:** A data structure is a way to store and organise data in memory so it can be used well. Examples: array, stack, queue, linked list.

**🔹 Q2. What is a stack?**

> ✅ **Answer:** A stack is a linear data structure that follows LIFO (Last In First Out). Insertion and deletion happen at one end, called the top.

**🔹 Q3. What are PUSH and POP?**

> ✅ **Answer:** PUSH adds an item to the top of the stack. POP removes the top item.

**🔹 Q4. What are overflow and underflow?**

> ✅ **Answer:** Overflow means pushing into a full stack. Underflow means popping from an empty stack.

**🔹 Q5. What is a queue?**

> ✅ **Answer:** A queue is a linear data structure that follows FIFO (First In First Out). Items are added at the rear and removed from the front.

**🔹 Q6. What is a circular queue?**

> ✅ **Answer:** In a circular queue, the last position is joined to the first position. This lets the queue reuse empty space.

**🔹 Q7. What is a linked list?**

> ✅ **Answer:** A linked list is a set of nodes. Each node has data and a pointer to the next node.

**🔹 Q8. What is an empty list?**

> ✅ **Answer:** A list with no nodes. In code, the head pointer is `NULL`.

**🔹 Q9. What is traversal?**

> ✅ **Answer:** Visiting every element of a data structure exactly once.

**🔹 Q10. What is linear search?**

> ✅ **Answer:** Checking each element one by one until the key is found. Time: O(n).

**🔹 Q11. What is binary search?**

> ✅ **Answer:** Searching a sorted array by repeatedly comparing the key with the middle element and halving the range. Time: O(log n).

**🔹 Q12. What is bubble sort?**

> ✅ **Answer:** A sorting method that compares neighbouring elements and swaps them if they are in the wrong order, pass after pass.

**🔹 Q13. What are infix, prefix and postfix?**

> ✅ **Answer:** Infix: operator between operands (A+B). Prefix: operator before operands (+AB). Postfix: operator after operands (AB+).

**🔹 Q14. Why is a stack used to convert infix to postfix?**

> ✅ **Answer:** The stack holds operators until their turn comes, based on precedence.

**🔹 Q15. What is a binary tree?**

> ✅ **Answer:** A tree in which every node has at most two children.

**🔹 Q16. What is a two-dimensional array?**

> ✅ **Answer:** An array with rows and columns, declared like `int a[3][4];`

**🔹 Q17. What is merging?**

> ✅ **Answer:** Combining two sorted arrays into one sorted array.

**🔹 Q18. Name two uses of a stack.**

> ✅ **Answer:** Recursion (function calls) and expression conversion/evaluation.

---


## 📝 Part B: Long Questions (5 marks)

### 📝 Q1. Write a C++ program to implement a stack using an array with PUSH and POP.
```cpp
#include <iostream.h>
#define MAX 5

class Stack {
    int a[MAX];
    int top;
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
    void display() {
        if (top == -1) cout << "Stack is empty\n";
        else for (int i = top; i >= 0; i--) cout << a[i] << " ";
        cout << endl;
    }
};
int main() {
    Stack s;
    int ch, x;
    do {
        cout << "1.Push 2.Pop 3.Display 4.Exit: ";
        cin >> ch;
        if (ch == 1) { cin >> x; s.push(x); }
        else if (ch == 2) s.pop();
        else if (ch == 3) s.display();
    } while (ch != 4);
    return 0;
}
```
**Steps:** start with `top = -1`. PUSH: check full, then increase top and store. POP: check empty, then read and decrease top.

### 📝 Q2. Write a C++ program to implement a linear queue using an array.
```cpp
#include <iostream.h>
#define MAX 5
class Queue {
    int a[MAX], front, rear;
public:
    Queue() { front = -1; rear = -1; }
    void insert(int x) {
        if (rear == MAX - 1) { cout << "Queue Full\n"; return; }
        if (front == -1) front = 0;
        a[++rear] = x;
    }
    void del() {
        if (front == -1 || front > rear) { cout << "Queue Empty\n"; return; }
        cout << "Deleted: " << a[front++] << endl;
    }
    void display() {
        if (front == -1 || front > rear) { cout << "Empty\n"; return; }
        for (int i = front; i <= rear; i++) cout << a[i] << " ";
        cout << endl;
    }
};
```

### 📝 Q3. Explain a circular queue. Why is it better than a linear queue?
In a linear queue, space freed at the front cannot be reused, so the queue can look full while it has empty space. In a circular queue, the rear moves back to index 0 using `rear = (rear + 1) % MAX`.
- Full condition: `(rear + 1) % MAX == front`
- Empty condition: `front == -1`

### 📝 Q4. Convert `A + B * C - D / E` to postfix and evaluate it for A=2, B=3, C=4, D=8, E=2.
**Conversion:** `*` and `/` are higher than `+` and `-`.
- B*C → `BC*`, D/E → `DE/`
- Expression becomes A + (BC*) - (DE/)
- Postfix: **ABC\*+DE/-**

**Evaluation** with values: `2 3 4 * + 8 2 / -`
- 3 × 4 = 12
- 2 + 12 = 14
- 8 / 2 = 4
- 14 − 4 = **10**

### 📝 Q5. Write a program for binary search.
```cpp
#include <iostream.h>
int main() {
    int a[10], n, key, low, high, mid, found = 0;
    cout << "How many elements (sorted)? ";
    cin >> n;
    for (int i = 0; i < n; i++) cin >> a[i];
    cout << "Enter key: ";
    cin >> key;
    low = 0; high = n - 1;
    while (low <= high) {
        mid = (low + high) / 2;
        if (a[mid] == key) { found = 1; break; }
        else if (key < a[mid]) high = mid - 1;
        else low = mid + 1;
    }
    if (found) cout << "Found at position " << mid;
    else cout << "Not found";
    return 0;
}
```

### 📝 Q6. Write a program to sort an array using bubble sort.
```cpp
#include <iostream.h>
int main() {
    int a[10], n, i, j, t;
    cin >> n;
    for (i = 0; i < n; i++) cin >> a[i];
    for (i = 0; i < n - 1; i++)
        for (j = 0; j < n - 1 - i; j++)
            if (a[j] > a[j + 1]) { t = a[j]; a[j] = a[j + 1]; a[j + 1] = t; }
    for (i = 0; i < n; i++) cout << a[i] << " ";
    return 0;
}
```

### 📝 Q7. Write a program to add two 3×3 matrices.
```cpp
#include <iostream.h>
int main() {
    int a[3][3], b[3][3], s[3][3], i, j;
    cout << "Enter first matrix: ";
    for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) cin >> a[i][j];
    cout << "Enter second matrix: ";
    for (i = 0; i < 3; i++) for (j = 0; j < 3; j++) cin >> b[i][j];
    for (i = 0; i < 3; i++) {
        for (j = 0; j < 3; j++) {
            s[i][j] = a[i][j] + b[i][j];
            cout << s[i][j] << " ";
        }
        cout << endl;
    }
    return 0;
}
```

### 📝 Q8. Explain tree traversals. The postfix traversal of a tree is DEBFCA. Find the preorder.
- **Preorder:** Root, Left, Right
- **Inorder:** Left, Root, Right
- **Postorder:** Left, Right, Root

In postorder the last node is the root, so A is the root. Of the rest (D E B F C): the left subtree is D E B (root B with children D and E), and the right subtree is F C (root C with child F).
Preorder = Root, Left, Right = **A B D E C F**.

---


## 🧠 Part C: Objective Questions (MCQ)

**🧠 Q1.** A stack follows:  
&emsp;**(A)** FIFO  │  **(B)** LIFO  │  **(C)** LILO  │  **(D)** random

**🧠 Q2.** A queue follows:  
&emsp;**(A)** FIFO  │  **(B)** LIFO  │  **(C)** FILO  │  **(D)** none

**🧠 Q3.** In an array-based stack, the starting value of top is:  
&emsp;**(A)** 0  │  **(B)** 1  │  **(C)** -1  │  **(D)** MAX

**🧠 Q4.** Pushing into a full stack causes:  
&emsp;**(A)** underflow  │  **(B)** overflow  │  **(C)** deletion  │  **(D)** sorting

**🧠 Q5.** Popping from an empty stack causes:  
&emsp;**(A)** overflow  │  **(B)** underflow  │  **(C)** insertion  │  **(D)** none

**🧠 Q6.** The time complexity of binary search is:  
&emsp;**(A)** O(n)  │  **(B)** O(log n)  │  **(C)** O(n²)  │  **(D)** O(n log n)

**🧠 Q7.** Binary search needs the array to be:  
&emsp;**(A)** empty  │  **(B)** sorted  │  **(C)** full of zeros  │  **(D)** 2-dimensional

**🧠 Q8.** The worst-case time of bubble sort is:  
&emsp;**(A)** O(n)  │  **(B)** O(log n)  │  **(C)** O(n²)  │  **(D)** O(1)

**🧠 Q9.** Postfix form of A+B is:  
&emsp;**(A)** +AB  │  **(B)** AB+  │  **(C)** A+B  │  **(D)** BA+

**🧠 Q10.** Prefix form of A+B is:  
&emsp;**(A)** +AB  │  **(B)** AB+  │  **(C)** A+B  │  **(D)** B+A

**🧠 Q11.** The value of postfix `5 3 +` is:  
&emsp;**(A)** 2  │  **(B)** 8  │  **(C)** 15  │  **(D)** 53

**🧠 Q12.** The value of postfix `2 3 4 * +` is:  
&emsp;**(A)** 20  │  **(B)** 14  │  **(C)** 24  │  **(D)** 9

**🧠 Q13.** In a circular queue of size MAX, the next rear is:  
&emsp;**(A)** rear+1  │  **(B)** (rear+1)%MAX  │  **(C)** rear-1  │  **(D)** MAX-rear

**🧠 Q14.** A node of a singly linked list contains:  
&emsp;**(A)** only data  │  **(B)** only pointer  │  **(C)** data and pointer  │  **(D)** two data items

**🧠 Q15.** Preorder traversal order is:  
&emsp;**(A)** L-R-Root  │  **(B)** Root-L-R  │  **(C)** L-Root-R  │  **(D)** R-L-Root

**🧠 Q16.** Inorder traversal order is:  
&emsp;**(A)** L-R-Root  │  **(B)** Root-L-R  │  **(C)** L-Root-R  │  **(D)** R-Root-L

**🧠 Q17.** Postorder traversal order is:  
&emsp;**(A)** L-R-Root  │  **(B)** Root-L-R  │  **(C)** L-Root-R  │  **(D)** Root-R-L

**🧠 Q18.** In a queue, insertion happens at the:  
&emsp;**(A)** front  │  **(B)** rear  │  **(C)** middle  │  **(D)** top

**🧠 Q19.** In a queue, deletion happens at the:  
&emsp;**(A)** front  │  **(B)** rear  │  **(C)** middle  │  **(D)** top

**🧠 Q20.** Recursion uses which data structure internally?  
&emsp;**(A)** queue  │  **(B)** stack  │  **(C)** tree  │  **(D)** graph

**🧠 Q21.** Infix to postfix conversion uses a:  
&emsp;**(A)** queue  │  **(B)** stack  │  **(C)** array only  │  **(D)** graph

**🧠 Q22.** An empty linked list has head equal to:  
&emsp;**(A)** 0  │  **(B)** -1  │  **(C)** NULL  │  **(D)** 1

**🧠 Q23.** Row-major address of `a[i][j]` in an array with COLS columns is:  
&emsp;**(A)** Base + (i*COLS + j)*size  │  **(B)** Base + (j*COLS + i)*size  │  **(C)** Base + i + j  │  **(D)** Base + size

**🧠 Q24.** The last index of `int a[10]` is:  
&emsp;**(A)** 10  │  **(B)** 9  │  **(C)** 11  │  **(D)** 0

**🧠 Q25.** Number of elements in `int a[3][4]`:  
&emsp;**(A)** 7  │  **(B)** 12  │  **(C)** 34  │  **(D)** 1

**🧠 Q26.** Linear search worst case time:  
&emsp;**(A)** O(1)  │  **(B)** O(log n)  │  **(C)** O(n)  │  **(D)** O(n²)

**🧠 Q27.** Inserting an element in the middle of an array needs:  
&emsp;**(A)** shifting elements  │  **(B)** no work  │  **(C)** deleting the array  │  **(D)** sorting

**🧠 Q28.** Selection sort works by:  
&emsp;**(A)** finding the smallest element and placing it in position  │  **(B)** reversing the array  │  **(C)** halving the array  │  **(D)** hashing

**🧠 Q29.** A linear queue shows "full" when:  
&emsp;**(A)** rear == MAX-1  │  **(B)** front == 0  │  **(C)** rear == 0  │  **(D)** front == rear

**🧠 Q30.** Value of postfix `6 2 / 3 *` is:  
&emsp;**(A)** 1  │  **(B)** 9  │  **(C)** 4  │  **(D)** 36

### 🔑 Answer Key

| **Q** | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Ans** | **B** | **A** | **C** | **B** | **B** | **B** | **B** | **C** | **B** | **A** |

| **Q** | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Ans** | **B** | **B** | **B** | **C** | **B** | **C** | **A** | **B** | **A** | **B** |

| **Q** | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Ans** | **B** | **C** | **A** | **B** | **B** | **C** | **A** | **A** | **A** | **B** |

---

<p align="center">⭐ <b>Study smart, practise daily, and score well!</b> ⭐</p>
