<h2><a href="https://leetcode.com/problems/search-insert-position">Search Insert Position</a></h2> <img src='https://img.shields.io/badge/Difficulty-Easy-brightgreen' alt='Difficulty: Easy' /><hr><p>Given a sorted array of distinct integers and a target value, return the index if the target is found. If not, return the index where it would be if it were inserted in order.</p>

<p>You must&nbsp;write an algorithm with&nbsp;<code>O(log n)</code> runtime complexity.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> nums = [1,3,5,6], target = 5
<strong>Output:</strong> 2
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> nums = [1,3,5,6], target = 2
<strong>Output:</strong> 1
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> nums = [1,3,5,6], target = 7
<strong>Output:</strong> 4
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= nums.length &lt;= 10<sup>4</sup></code></li>
	<li><code>-10<sup>4</sup> &lt;= nums[i] &lt;= 10<sup>4</sup></code></li>
	<li><code>nums</code> contains <strong>distinct</strong> values sorted in <strong>ascending</strong> order.</li>
	<li><code>-10<sup>4</sup> &lt;= target &lt;= 10<sup>4</sup></code></li>
</ul>

---

<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoic2VhcmNoLWluc2VydC1wb3NpdGlvbiIsInByb2JsZW0iOnsidGl0bGUiOiJTZWFyY2ggSW5zZXJ0IFBvc2l0aW9uIiwiZnJvbnRlbmRJZCI6IjM1IiwiZGlmZmljdWx0eSI6IkVhc3kiLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjIxNDcxMjg4IiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMjBUMjM6Mjc6MDEuNDA1WiIsInN0YXRzIjp7InJ1bnRpbWUiOiIwIG1zIiwibWVtb3J5IjoiMTkuOCBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjoxMDAsIm1lbW9yeVBlcmNlbnRpbGUiOjQxLjg3LCJ0b3RhbFRlc3RzIjo2OCwidGVzdHNQYXNzZWQiOjY4fX1dfQ== -->

# 35. Search Insert Position

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/search-insert-position/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/search-insert-position/submissions/2221471288/) | 0 ms (beats 100%) | 19.8 MB (beats 41.87%) | 68/68 | 2026-12-20 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums) - 1

        while left <= right:
            middle = (left + right) // 2

            if nums[middle] == target:
                return middle

            if target < nums[middle]:
                right = middle - 1
            if nums[middle] < target:
                left = middle + 1
        return left
        

            

```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
