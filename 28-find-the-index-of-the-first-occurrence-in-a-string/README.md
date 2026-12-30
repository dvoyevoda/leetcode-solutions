<h2><a href="https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string">Find the Index of the First Occurrence in a String</a></h2> <img src='https://img.shields.io/badge/Difficulty-Easy-brightgreen' alt='Difficulty: Easy' /><hr><p>Given two strings <code>needle</code> and <code>haystack</code>, return the index of the first occurrence of <code>needle</code> in <code>haystack</code>, or <code>-1</code> if <code>needle</code> is not part of <code>haystack</code>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> haystack = &quot;sadbutsad&quot;, needle = &quot;sad&quot;
<strong>Output:</strong> 0
<strong>Explanation:</strong> &quot;sad&quot; occurs at index 0 and 6.
The first occurrence is at index 0, so we return 0.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> haystack = &quot;leetcode&quot;, needle = &quot;leeto&quot;
<strong>Output:</strong> -1
<strong>Explanation:</strong> &quot;leeto&quot; did not occur in &quot;leetcode&quot;, so we return -1.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= haystack.length, needle.length &lt;= 10<sup>4</sup></code></li>
	<li><code>haystack</code> and <code>needle</code> consist of only lowercase English characters.</li>
</ul>

---

<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoiZmluZC10aGUtaW5kZXgtb2YtdGhlLWZpcnN0LW9jY3VycmVuY2UtaW4tYS1zdHJpbmciLCJwcm9ibGVtIjp7InRpdGxlIjoiRmluZCB0aGUgSW5kZXggb2YgdGhlIEZpcnN0IE9jY3VycmVuY2UgaW4gYSBTdHJpbmciLCJmcm9udGVuZElkIjoiMjgiLCJkaWZmaWN1bHR5IjoiRWFzeSIsInRvcGljcyI6W119LCJyb3dzIjpbeyJpZCI6IjIyMjc3NzkxNTgiLCJsYW5ndWFnZSI6InB5dGhvbjMiLCJhY2NlcHRlZEF0IjoiMjAyNi0xMi0zMFQwMTozNTozMS43OThaIiwic3RhdHMiOnsicnVudGltZSI6IjIgbXMiLCJtZW1vcnkiOiIxOS4yIE1CIiwicnVudGltZVBlcmNlbnRpbGUiOjE2LjY0LCJtZW1vcnlQZXJjZW50aWxlIjoyNC44OCwidG90YWxUZXN0cyI6ODgsInRlc3RzUGFzc2VkIjo4OH19XX0= -->

# 28. Find the Index of the First Occurrence in a String

![Easy difficulty](https://img.shields.io/badge/Difficulty-Easy-137B59?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/submissions/2227779158/) | 2 ms (beats 16.64%) | 19.2 MB (beats 24.88%) | 88/88 | 2026-12-30 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        n_pointer = 0
        last_match = 0
        matching = False

        i = 0
        while i < len(haystack):
            if haystack[i] == needle[n_pointer] and n_pointer < len(needle):
                n_pointer += 1

                if n_pointer == len(needle):
                    return (i - n_pointer + 1)
            
            else:
                i = i - n_pointer + 1
                n_pointer = 0
                continue
            i += 1

            
        return -1
            
    
```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
