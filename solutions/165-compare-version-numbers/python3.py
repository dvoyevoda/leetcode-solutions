class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        v1_split = version1.split(".")
        v2_split = version2.split(".")

        bigger = v1_split if len(v1_split) > len(v2_split) else v2_split
        smaller = v1_split if len(v1_split) < len(v2_split) else v2_split

        if len(v1_split) > len(v2_split):
            for i in range(len(v1_split)):
                if not str(v1_split[i]).isdigit():
                    continue
                v1_val = int(v1_split[i])
                v2_val = 0 if i > len(v2_split)-1 else int(v2_split[i])


                if v1_val < v2_val:
                    return -1
                if v1_val > v2_val:
                    return 1

        else:
            for i in range(len(v2_split)):
                if not str(v2_split[i]).isdigit():
                    continue
                v2_val = int(v2_split[i])
                v1_val = 0 if i > len(v1_split)-1 else int(v1_split[i])


                if v1_val < v2_val:
                    return -1
                if v1_val > v2_val:
                    return 1


        return 0


