<h2><a href="https://leetcode.com/problems/reverse-string">Reverse String</a></h2> <img src='https://img.shields.io/badge/Difficulty-Easy-brightgreen' alt='Difficulty: Easy' /><hr><p>Write a function that reverses a string. The input string is given as an array of characters <code>s</code>.</p>

<p>You must do this by modifying the input array <a href="https://en.wikipedia.org/wiki/In-place_algorithm" target="_blank">in-place</a> with <code>O(1)</code> extra memory.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<pre><strong>Input:</strong> s = ["h","e","l","l","o"]
<strong>Output:</strong> ["o","l","l","e","h"]
</pre><p><strong class="example">Example 2:</strong></p>
<pre><strong>Input:</strong> s = ["H","a","n","n","a","h"]
<strong>Output:</strong> ["h","a","n","n","a","H"]
</pre>
<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= s.length &lt;= 10<sup>5</sup></code></li>
	<li><code>s[i]</code> is a <a href="https://en.wikipedia.org/wiki/ASCII#Printable_characters" target="_blank">printable ascii character</a>.</li>
</ul>

---

<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoicmV2ZXJzZS1zdHJpbmciLCJwcm9ibGVtIjp7InRpdGxlIjoiUmV2ZXJzZSBTdHJpbmciLCJmcm9udGVuZElkIjoiMzQ0IiwiZGlmZmljdWx0eSI6IkVhc3kiLCJ0b3BpY3MiOltdfSwicm93cyI6W3siaWQiOiIyMjEzNjY5MTIxIiwibGFuZ3VhZ2UiOiJweXRob24zIiwiYWNjZXB0ZWRBdCI6IjIwMjYtMTItMTBUMDU6NDI6MzguNDk2WiIsInN0YXRzIjp7InJ1bnRpbWUiOiIxIG1zIiwibWVtb3J5IjoiMjMgTUIiLCJydW50aW1lUGVyY2VudGlsZSI6ODMuMiwibWVtb3J5UGVyY2VudGlsZSI6OTguOTcsInRvdGFsVGVzdHMiOjQ3NywidGVzdHNQYXNzZWQiOjQ3N319XX0= -->

# 344. Reverse String

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/reverse-string/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/reverse-string/submissions/2213669121/) | 1 ms (beats 83.2%) | 23 MB (beats 98.97%) | 477/477 | 2026-12-10 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def reverseString(self, s: list[str]) -> None:
        left = 0
        right = len(s)-1

        while left < right:
            left_char = s[left]
            right_char = s[right]
            s[left] = right_char
            s[right] = left_char
            right -= 1
            left += 1
        return s
        
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
