# 🧱 Unit 2: Data Structures (16 marks)

> 🧱 **Bihar Board Computer Science** &nbsp;·&nbsp; *Class 12 · Unit 2*  
> [🏠 Home](../README.md)  ·  [📘 Class 11](../class11/class11-notes.md)


A **data structure** is a way of organizing data in memory for efficient use.
- **Linear:** array, stack, queue, linked list.
- **Non-linear:** tree, graph.

## 📚 1. Arrays

**One-dimensional array:** `int a[10];` Elements are stored in contiguous memory.
Address of `a[i] = Base + i * size` (when the lower bound is 0).

**Two-dimensional array:** `int m[3][4];`
- Row-major: `Addr(m[i][j]) = Base + (i * COLS + j) * size`
- Column-major: `Addr(m[i][j]) = Base + (j * ROWS + i) * size`

**Operations:** traversal, searching, insertion, deletion, sorting, merging.

### 🔹 Linear search: O(n)
```cpp
int linear(int a[], int n, int key) {
    for (int i = 0; i < n; i++)
        if (a[i] == key) return i;
    return -1;
}
```

### 🔹 Binary search: O(log n), array must be sorted
```cpp
int binary(int a[], int n, int key) {
    int low = 0, high = n - 1;
    while (low <= high) {
        int mid = (low + high) / 2;
        if (a[mid] == key) return mid;
        else if (key < a[mid]) high = mid - 1;
        else low = mid + 1;
    }
    return -1;
}
```

### 🔹 Sorting
**Bubble sort** compares adjacent pairs and swaps them. Complexity O(n²).
```cpp
for (int i = 0; i < n - 1; i++)
    for (int j = 0; j < n - 1 - i; j++)
        if (a[j] > a[j+1]) { int t = a[j]; a[j] = a[j+1]; a[j+1] = t; }
```
**Selection sort** finds the minimum and puts it in place each pass.
```cpp
for (int i = 0; i < n - 1; i++) {
    int min = i;
    for (int j = i + 1; j < n; j++) if (a[j] < a[min]) min = j;
    int t = a[i]; a[i] = a[min]; a[min] = t;
}
```
**Insertion sort** inserts each element into its place in the sorted part.
```cpp
for (int i = 1; i < n; i++) {
    int key = a[i], j = i - 1;
    while (j >= 0 && a[j] > key) { a[j+1] = a[j]; j--; }
    a[j+1] = key;
}
```

### 🔹 Insertion and deletion in an array
```cpp
// insert x at position pos (0-based)
for (int i = n; i > pos; i--) a[i] = a[i-1];
a[pos] = x; n++;

// delete element at pos
for (int i = pos; i < n - 1; i++) a[i] = a[i+1];
n--;
```

### 🔹 Merging two sorted arrays
```cpp
int i = 0, j = 0, k = 0;
while (i < n1 && j < n2) c[k++] = (a[i] < b[j]) ? a[i++] : b[j++];
while (i < n1) c[k++] = a[i++];
while (j < n2) c[k++] = b[j++];
```
**Concatenation:** copy the first array, then append the second.

### 🔹 Two-dimensional array operations
```cpp
int a[3][3], b[3][3], s[3][3];
for (int i = 0; i < 3; i++)
    for (int j = 0; j < 3; j++) {
        cin >> a[i][j];
    }
// sum of two matrices
for (int i = 0; i < 3; i++)
    for (int j = 0; j < 3; j++)
        s[i][j] = a[i][j] + b[i][j];
// transpose (interchange rows and columns)
for (int i = 0; i < 3; i++)
    for (int j = 0; j < 3; j++)
        t[j][i] = a[i][j];
```
Subtraction works the same way with `-`.

## 🥞 2. Stack (LIFO: Last In First Out)

Insertion (PUSH) and deletion (POP) both happen at one end, called the **top**.
- Overflow: pushing into a full stack.
- Underflow: popping from an empty stack.

### 🔹 Stack using an array (important long-answer programme)
```cpp
#include <iostream>
using namespace std;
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
        if (top == -1) { cout << "Stack is empty\n"; return; }
        for (int i = top; i >= 0; i--) cout << a[i] << " ";
        cout << endl;
    }
};
int main() {
    Stack s;
    int ch, x;
    do {
        cout << "1.Push 2.Pop 3.Display 4.Exit: ";
        cin >> ch;
        switch (ch) {
            case 1: cin >> x; s.push(x); break;
            case 2: s.pop(); break;
            case 3: s.display(); break;
        }
    } while (ch != 4);
    return 0;
}
```

### 🔹 Stack using linked list
```cpp
struct Node { int data; Node *next; };
Node *top = NULL;
void push(int x) {
    Node *n = new Node; n->data = x; n->next = top; top = n;
}
void pop() {
    if (top == NULL) { cout << "Underflow"; return; }
    Node *t = top; top = top->next; delete t;
}
```

### 🔹 Applications of stack
Recursion, expression conversion and evaluation, undo operations, function calls, parenthesis matching.

## 📌 3. Infix, postfix and prefix

| Type | Operator position | Example |
|---|---|---|
| Infix | between operands | A + B |
| Postfix | after operands | AB+ |
| Prefix | before operands | +AB |

**Precedence (high to low):** `^`, then `* /`, then `+ -`. Equal precedence is evaluated left to right.

### 🔹 Infix to postfix (using a stack)
1. Scan left to right. Operand: add to output.
2. Operator: pop stack operators of higher or equal precedence to the output, then push the current operator.
3. `(`: push. `)`: pop to output until `(`.
4. At the end, pop all remaining operators.

**Example:** `A * B + C / D`
- Output `A`, push `*`, output `B` → `AB`
- `+` has lower precedence than `*`, so pop `*` → `AB*`, push `+`
- Output `C` → `AB*C`, push `/` (higher than `+`), output `D` → `AB*CD`
- End: pop `/` then `+` → **AB\*CD/+**

### 🔹 Evaluating postfix
Scan left to right. Push operands. On an operator, pop two values (second popped is the left operand), apply the operator and push the result.

**Example:** `7 9 3 + 4 / *`
- push 7, 9, 3
- `+`: 9 + 3 = 12 → stack 7, 12
- push 4
- `/`: 12 / 4 = 3 → stack 7, 3
- `*`: 7 × 3 = **21**

## 🚶 4. Queue (FIFO: First In First Out)

Insertion at **rear**, deletion at **front**.

Types: linear queue, circular queue, deque, priority queue.

### 🔹 Linear queue using an array
```cpp
class Queue {
    int a[MAX], front, rear;
public:
    Queue() { front = rear = -1; }
    void insert(int x) {
        if (rear == MAX - 1) { cout << "Overflow\n"; return; }
        if (front == -1) front = 0;
        a[++rear] = x;
    }
    void del() {
        if (front == -1 || front > rear) { cout << "Underflow\n"; return; }
        cout << "Deleted: " << a[front++] << endl;
    }
};
```

### 🔹 Circular queue
The last position connects back to the first, so freed space is reused.
```cpp
void insert(int x) {
    if ((rear + 1) % MAX == front) { cout << "Full\n"; return; }
    if (front == -1) front = rear = 0;
    else rear = (rear + 1) % MAX;
    a[rear] = x;
}
void del() {
    if (front == -1) { cout << "Empty\n"; return; }
    cout << a[front];
    if (front == rear) front = rear = -1;
    else front = (front + 1) % MAX;
}
```
**Why circular?** A linear queue wastes space after deletions. A circular queue reuses it.

### 🔹 Queue using linked list
New nodes are added at the rear and removed from the front, with pointers `front` and `rear`.

## 🔗 5. Linked list (basics)

A collection of nodes. Each node holds data and a pointer to the next node.
- An **empty list** has no nodes, with `head == NULL`.
- Types: singly, doubly, circular.
- Advantage over arrays: dynamic size, and insertion and deletion need no shifting.
- Disadvantage: no direct access, extra memory for pointers.

```cpp
struct Node { int data; Node *next; };
// insert at beginning
Node *n = new Node; n->data = x; n->next = head; head = n;
// traversal
for (Node *p = head; p != NULL; p = p->next) cout << p->data;
```

## 🌳 6. Trees (basics for MCQ)

- **Binary tree:** each node has at most 2 children.
- **Traversals:**
  - Preorder: Root, Left, Right
  - Inorder: Left, Root, Right
  - Postorder: Left, Right, Root
- **Constructing preorder from postorder:** the last node of postorder is the root. Split the remaining nodes into left and right subtrees and repeat. Example: postorder DEBFCA gives preorder **ABDECF**.

## 📋 7. Complexity cheat sheet

| Algorithm | Time |
|---|---|
| Linear search | O(n) |
| Binary search | O(log n) |
| Bubble, selection, insertion sort | O(n²) |
| Array insert/delete | O(n) |
| Stack push/pop | O(1) |

## 🎯 Most likely exam questions (Unit 2)
>
> - Stack using an array with push and pop (5 marks programme).
> - Queue (linear and circular), with operations.
> - Convert infix to postfix and evaluate a postfix expression.
> - Binary search and bubble sort programmes.
> - Row-major address calculation.
> - Merging two sorted arrays.
>

---

<p align="center">⭐ <b>Study smart, practise daily, and score well!</b> ⭐</p>
