# Two Sum

## Problem

Given an array of integers `nums` and an integer `target`, return the indices of the two numbers such that they add up to `target`.

You may assume that each input has **exactly one solution**, and you may not use the same element twice.

You can return the answer in any order.

---

## Examples

### Example 1

**Input**

```text
nums = [2,7,11,15]
target = 9
```

**Output**

```text
[0,1]
```

**Explanation**

`nums[0] + nums[1] = 2 + 7 = 9`

---

### Example 2

**Input**

```text
nums = [3,2,4]
target = 6
```

**Output**

```text
[1,2]
```

**Explanation**

`nums[1] + nums[2] = 2 + 4 = 6`

---

### Example 3

**Input**

```text
nums = [3,3]
target = 6
```

**Output**

```text
[0,1]
```

**Explanation**

`nums[0] + nums[1] = 3 + 3 = 6`

---

## Constraints

- `2 <= nums.length <= 10^4`
- `-10^9 <= nums[i] <= 10^9`
- `-10^9 <= target <= 10^9`
- Only one valid answer exists.

---

## Follow-up

Can you come up with an algorithm that runs in less than **O(n²)** time complexity?

---

# Solution

## Approach 1: HashMap (Optimal Solution)

### Intuition

For every element `nums[i]`, we need another number that equals:

```java
target - nums[i]
```

Instead of searching for this value repeatedly, we store previously visited numbers and their indices in a `HashMap`.

For each element:

1. Calculate the complement.
2. Check if the complement already exists in the HashMap.
3. If found, return the stored index and the current index.
4. Otherwise, add the current number and index to the HashMap.

### Java Solution

```java
import java.util.HashMap;
import java.util.Map;

class Solution {
    public int[] twoSum(int[] nums, int target) {
        Map<Integer, Integer> map = new HashMap<>();

        for (int i = 0; i < nums.length; i++) {
            int complement = target - nums[i];

            if (map.containsKey(complement)) {
                return new int[]{map.get(complement), i};
            }

            map.put(nums[i], i);
        }

        return new int[]{};
    }
}
```

### Complexity Analysis

**Time Complexity**

```text
O(n)
```

Each element is processed exactly once.

**Space Complexity**

```text
O(n)
```

The HashMap may store up to `n` elements.

---

## Approach 2: Brute Force

### Intuition

Check every possible pair of numbers until a pair whose sum equals the target is found.

### Java Solution

```java
class Solution {
    public int[] twoSum(int[] nums, int target) {
        int[] result = new int[2];

        for (int i = 0; i < nums.length - 1; i++) {
            for (int j = i + 1; j < nums.length; j++) {
                int sum = nums[i] + nums[j];

                if (sum == target) {
                    result[0] = i;
                    result[1] = j;
                }
            }
        }

        return result;
    }
}
```

### Complexity Analysis

**Time Complexity**

```text
O(n²)
```

Every possible pair is checked.

**Space Complexity**

```text
O(1)
```

Only a fixed-size result array is used.

---

## Comparison

| Approach | Time Complexity | Space Complexity |
|-----------|----------------|------------------|
| HashMap (Optimal) | O(n) | O(n) |
| Brute Force | O(n²) | O(1) |

---

## Key Takeaways

- The **HashMap approach** is the preferred solution for interviews and production code.
- It improves time complexity from **O(n²)** to **O(n)** by trading additional memory for faster lookups.
- The **Brute Force approach** is easier to understand but becomes inefficient for large inputs.