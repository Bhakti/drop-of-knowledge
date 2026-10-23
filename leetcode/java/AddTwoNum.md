Problem

You are given two non-empty linked lists representing two non-negative integers. The digits are stored in reverse order, and each of their nodes contains a single digit. Add the two numbers and return the sum as a linked list.

You may assume the two numbers do not contain any leading zero, except the number 0 itself.

 

Example 1:


Input: l1 = [2,4,3], l2 = [5,6,4]
Output: [7,0,8]
Explanation: 342 + 465 = 807.
Example 2:# Add Two Numbers

## Problem

You are given two non-empty linked lists representing two non-negative integers. The digits are stored in reverse order, and each of their nodes contains a single digit.

Add the two numbers and return the sum as a linked list.

You may assume the two numbers do not contain any leading zero, except the number `0` itself.

---

## Examples

### Example 1

**Input**

```text
l1 = [2,4,3]
l2 = [5,6,4]
```

**Output**

```text
[7,0,8]
```

**Explanation**

```text
342 + 465 = 807
```

---

### Example 2

**Input**

```text
l1 = [0]
l2 = [0]
```

**Output**

```text
[0]
```

---

### Example 3

**Input**

```text
l1 = [9,9,9,9,9,9,9]
l2 = [9,9,9,9]
```

**Output**

```text
[8,9,9,9,0,0,0,1]
```

---

## Constraints

- The number of nodes in each linked list is in the range `[1, 100]`
- `0 <= Node.val <= 9`
- It is guaranteed that the list represents a number that does not have leading zeros.

---

# Solution

## Approach: Elementary Addition with Carry

### Intuition

Since the digits are stored in reverse order, we can simulate the way we perform addition by hand:

1. Traverse both linked lists simultaneously.
2. Add corresponding digits along with any carry from the previous step.
3. Create a new node containing the digit `(sum % 10)`.
4. Update the carry as `(sum / 10)`.
5. Continue until both lists are fully processed and no carry remains.

A **dummy node** is used to simplify linked list construction.

---

## Java Solution

```java
class Solution {
    public ListNode addTwoNumbers(ListNode l1, ListNode l2) {
        ListNode dummy = new ListNode(0);
        ListNode curr = dummy;
        int carry = 0;

        while (l1 != null || l2 != null || carry != 0) {
            int sum = carry;

            if (l1 != null) {
                sum += l1.val;
                l1 = l1.next;
            }

            if (l2 != null) {
                sum += l2.val;
                l2 = l2.next;
            }

            curr.next = new ListNode(sum % 10);
            curr = curr.next;

            carry = sum / 10;
        }

        return dummy.next;
    }
}
```

---

## Dry Run

### Input

```text
l1 = [2,4,3]
l2 = [5,6,4]
```

### Step-by-Step

| Digit 1 | Digit 2 | Carry In | Sum | Node Value | Carry Out |
|----------|----------|-----------|-----|------------|-----------|
| 2 | 5 | 0 | 7 | 7 | 0 |
| 4 | 6 | 0 | 10 | 0 | 1 |
| 3 | 4 | 1 | 8 | 8 | 0 |

### Result

```text
[7,0,8]
```

---

## Complexity Analysis

### Time Complexity

```text
O(max(m, n))
```

Where:

- `m` = length of first linked list
- `n` = length of second linked list

We traverse each list only once.

### Space Complexity

```text
O(max(m, n))
```

A new linked list is created to store the result.

---

## Why This Works

- The digits are already arranged from least significant to most significant.
- This allows us to process digits from left to right in the linked list.
- Carry handling naturally mirrors elementary arithmetic.
- The algorithm correctly handles:
  - Different list lengths
  - Multiple carry operations
  - A final carry creating an additional node

---

## Key Takeaways

- Use a **dummy node** to simplify linked list construction.
- Track the carry while traversing both lists.
- Continue processing as long as:
  - `l1` has nodes,
  - `l2` has nodes, or
  - `carry` is non-zero.
- This is the optimal solution with **O(max(m, n))** time complexity and is the standard interview solution.

Input: l1 = [0], l2 = [0]
Output: [0]
Example 3:

Input: l1 = [9,9,9,9,9,9,9], l2 = [9,9,9,9]
Output: [8,9,9,9,0,0,0,1]
 

Constraints:

The number of nodes in each linked list is in the range [1, 100].
0 <= Node.val <= 9
It is guaranteed that the list represents a number that does not have leading zeros.

Solution
class Solution {
    public ListNode addTwoNumbers(ListNode l1, ListNode l2) {
        ListNode dummy = new ListNode(0);
        ListNode curr = dummy;
        int carry = 0;

        while (l1 != null || l2 != null || carry != 0) {
            int sum = carry;
            if (l1 != null) {
                sum += l1.val;
                l1 = l1.next;
            }
            if (l2 != null) {
                sum += l2.val;
                l2 = l2.next;
            }

            curr.next = new ListNode(sum % 10);
            curr = curr.next;
            carry = sum / 10;
        }

        return dummy.next;
    }
}
