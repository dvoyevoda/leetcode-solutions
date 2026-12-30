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
            
    