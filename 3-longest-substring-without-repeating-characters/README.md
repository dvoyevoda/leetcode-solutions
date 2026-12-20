<h2><a href="https://leetcode.com/problems/longest-substring-without-repeating-characters">Longest Substring Without Repeating Characters</a></h2> <img src='https://img.shields.io/badge/Difficulty-Medium-orange' alt='Difficulty: Medium' /><hr><p>Given a string <code>s</code>, find the length of the <strong>longest</strong> <span data-keyword="substring-nonempty"><strong>substring</strong></span> without duplicate characters.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;abcabcbb&quot;
<strong>Output:</strong> 3
<strong>Explanation:</strong> The answer is &quot;abc&quot;, with the length of 3. Note that <code>&quot;bca&quot;</code> and <code>&quot;cab&quot;</code> are also correct answers.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;bbbbb&quot;
<strong>Output:</strong> 1
<strong>Explanation:</strong> The answer is &quot;b&quot;, with the length of 1.
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre>
<strong>Input:</strong> s = &quot;pwwkew&quot;
<strong>Output:</strong> 3
<strong>Explanation:</strong> The answer is &quot;wke&quot;, with the length of 3.
Notice that the answer must be a substring, &quot;pwke&quot; is a subsequence and not a substring.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>0 &lt;= s.length &lt;= 10<sup>5</sup></code></li>
	<li><code>s</code> consists of English letters, digits, symbols and spaces.</li>
</ul>

---

<!-- leetgit:generated -->
<!-- leetgit:state eyJzbHVnIjoibG9uZ2VzdC1zdWJzdHJpbmctd2l0aG91dC1yZXBlYXRpbmctY2hhcmFjdGVycyIsInByb2JsZW0iOnsidGl0bGUiOiJMb25nZXN0IFN1YnN0cmluZyBXaXRob3V0IFJlcGVhdGluZyBDaGFyYWN0ZXJzIiwiZnJvbnRlbmRJZCI6IjMiLCJkaWZmaWN1bHR5IjoiTWVkaXVtIiwidG9waWNzIjpbXX0sInJvd3MiOlt7ImlkIjoiMjIxNTc0NDIzMCIsImxhbmd1YWdlIjoicHl0aG9uMyIsImFjY2VwdGVkQXQiOiIyMDI2LTEyLTEzVDAyOjExOjEwLjE3MFoiLCJzdGF0cyI6eyJydW50aW1lIjoiMjEyIG1zIiwibWVtb3J5IjoiMTkuNyBNQiIsInJ1bnRpbWVQZXJjZW50aWxlIjo1NS41OCwibWVtb3J5UGVyY2VudGlsZSI6ODQuNDEsInRvdGFsVGVzdHMiOjEwMzYsInRlc3RzUGFzc2VkIjoxMDM2fX1dfQ== -->

# 3. Longest Substring Without Repeating Characters

![Medium difficulty](https://img.shields.io/badge/Difficulty-Medium-A65E00?labelColor=35383D)

[View on LeetCode](https://leetcode.com/problems/longest-substring-without-repeating-characters/)

## Submission results

| Language | Verdict | Runtime | Memory | Tests passed | Date (UTC) |
| --- | --- | ---: | ---: | ---: | --- |
| [Python 3](python3.py) | [Accepted](https://leetcode.com/problems/longest-substring-without-repeating-characters/submissions/2215744230/) | 212 ms (beats 55.58%) | 19.7 MB (beats 84.41%) | 1036/1036 | 2026-12-13 |

## Solution · Python 3

[View source](python3.py)

<!-- leetgit:preview -->
```python
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = ans = curr = 0
        seen = set()

        for curr in range(len(s)):
            while s[curr] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[curr])
            ans = max(ans, curr - left + 1)

        return ans

```
<!-- /leetgit:preview -->

<!-- /leetgit:generated -->
