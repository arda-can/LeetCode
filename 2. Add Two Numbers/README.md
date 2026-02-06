# 2. Add Two Numbers (İki Sayıyı Topla) ➕

**Difficulty:** Medium | **Category:** Linked List, Math | **Language:** Python 3

## 📝 Problem Description
You are given two **non-empty** linked lists representing two non-negative integers. The digits are stored in **reverse order**. Add the two numbers and return the sum as a linked list.



## 🚀 Examples & Test Runs

The solution is designed to be runnable locally. Below are the test cases included in the code:

| Example | Input L1 | Input L2 | Expected Output | Explanation |
| :--- | :--- | :--- | :--- | :--- |
| **Example 1** | `[2,4,3]` | `[5,6,4]` | `[7,0,8]` | 342 + 465 = 807 |
| **Example 2** | `[0]` | `[0]` | `[0]` | 0 + 0 = 0 |
| **Example 3** | `[9,9,9,9,9,9,9]` | `[9,9,9,9]` | `[8,9,9,9,0,0,0,1]` | Addition with multiple carries |

---

## 💡 Solution Logic
The algorithm simulates a column-addition by traversing both lists:
1.  Initialize a `dummy` node to act as the head of the result.
2.  Iterate through `l1` and `l2` while there are nodes or a remaining `carry`.
3.  Calculate `sum = val1 + val2 + carry`.
4.  Update `carry = sum // 10` and create a new node with `sum % 10`.

### Complexity Analysis
* **Time:** $O(\max(m, n))$ where $m, n$ are lengths of lists.
* **Space:** $O(\max(m, n))$ for the new list.

## 🛠️ How to Run
Simply run the python file in your terminal:
```bash
python solution.py