# Median of Two Sorted Arrays

## Problem

Given two sorted arrays `nums1` and `nums2` of size `m` and `n` respectively, return the **median** of the two sorted arrays.

The overall run time complexity should be `O(log(m+n))`.

---

## Examples

### Example 1

**Input**

```text
nums1 = [1,3]
nums2 = [2]
```

**Output**

```text
2.00000
```

**Explanation**

Merged array:

```text
[1,2,3]
```

Median:

```text
2
```

---

### Example 2

**Input**

```text
nums1 = [1,2]
nums2 = [3,4]
```

**Output**

```text
2.50000
```

**Explanation**

Merged array:

```text
[1,2,3,4]
```

Median:

```text
(2 + 3) / 2 = 2.5
```

---

## Constraints

- `nums1.length == m`
- `nums2.length == n`
- `0 <= m <= 1000`
- `0 <= n <= 1000`
- `1 <= m + n <= 2000`
- `-10^6 <= nums1[i], nums2[i] <= 10^6`

---

# Solution

## Approach 1: Merge Both Sorted Arrays

### Intuition

Since both arrays are already sorted:

1. Merge them into a single sorted array.
2. Find the median of the merged array.
3. If the total number of elements is odd, return the middle element.
4. If the total number of elements is even, return the average of the two middle elements.

---

## Java Solution

```java
class Solution {
    public double findMedianSortedArrays(int[] nums1, int[] nums2) {

        int[] nums3 = new int[nums1.length + nums2.length];

        int i = 0;
        int j = 0;
        int k = 0;

        while (i < nums1.length && j < nums2.length) {
            if (nums1[i] < nums2[j]) {
                nums3[k++] = nums1[i++];
            } else {
                nums3[k++] = nums2[j++];
            }
        }

        while (i < nums1.length) {
            nums3[k++] = nums1[i++];
        }

        while (j < nums2.length) {
            nums3[k++] = nums2[j++];
        }

        if (nums3.length % 2 == 0) {
            int index = nums3.length / 2;
            return (nums3[index - 1] + nums3[index]) / 2.0;
        } else {
            int index = nums3.length / 2;
            return nums3[index];
        }
    }
}
```

---

## Dry Run

### Input

```text
nums1 = [1,2]
nums2 = [3,4]
```

### Merging Process

```text
1 < 3 → [1]

2 < 3 → [1,2]

nums1 exhausted

Copy remaining:
[1,2,3,4]
```

### Finding Median

```text
Length = 4

Middle Elements:
2 and 3
```

Median:

```text
(2 + 3) / 2 = 2.5
```

---

## Complexity Analysis

### Time Complexity

```text
O(m + n)
```

Where:

- `m` = length of nums1
- `n` = length of nums2

Every element is visited exactly once while merging.

### Space Complexity

```text
O(m + n)
```

An additional array is created to store the merged result.

---

## Approach 2: Optimal Binary Search Solution

### Intuition

The follow-up requires:

```text
O(log(m+n))
```

Instead of merging arrays, we use Binary Search to partition both arrays such that:

```text
Left Partition <= Right Partition
```

The median can then be computed directly from the partition boundaries.

This approach:

- Avoids creating a merged array.
- Uses binary search on the smaller array.
- Achieves logarithmic runtime.

### Complexity

**Time Complexity**

```text
O(log(min(m, n)))
```

**Space Complexity**

```text
O(1)
```

---

## Comparison

| Approach | Time Complexity | Space Complexity |
|-----------|----------------|------------------|
| Merge Arrays | O(m + n) | O(m + n) |
| Binary Search Partition | O(log(min(m,n))) | O(1) |

---

## Key Takeaways

- The merge approach is intuitive and easy to implement.
- It correctly computes the median by combining the two sorted arrays.
- Time complexity is `O(m+n)`, which is sufficient for many practical cases.
- The interview-optimized solution uses Binary Search Partitioning to achieve `O(log(min(m,n)))`.
- Understanding the merge solution first makes the binary search solution much easier to grasp.