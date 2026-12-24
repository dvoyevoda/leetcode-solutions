class Solution:
    def myAtoi(self, s: str) -> int:
        signed = False
        negative = False
        start_count = False
        end_count = False
        number = []
        ans = 0

        str_number = {
            '0' : 0,
            '1' : 1,
            '2' : 2,
            '3' : 3,
            '4' : 4,
            '5' : 5,
            '6' : 6,
            '7' : 7,
            '8' : 8,
            '9' : 9
        }

        for char in s:
            if char.isdigit():
                if end_count:
                    break
                start_count = True

                number.append(char)
            else:
                if not start_count:
                    if char == '-':
                        if signed:
                            break
                        negative = True
                        signed = True
                    elif char == '+':
                        if signed:
                            break
                        signed = True
                    elif char == ' ':
                        if signed:
                            break
                        continue
                    else:
                        break
                else:
                    end_count = True
                    break
        if number:
            for digit in number:
                ans = ans * 10 + str_number[digit]
            if negative:
                ans *= -1
                if ans < -2**31:
                    ans = -2**31
            else:
                if ans > 2**31 - 1:
                    ans = 2**31 - 1

        return ans