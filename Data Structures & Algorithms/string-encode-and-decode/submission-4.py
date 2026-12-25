class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        for i in strs:
            s += i + "`"
        return s


    def decode(self, s: str) -> List[str]:
        strs = []
        st = ""
        for j in range(0, len(s)):
            if s[j] != "`":
                st += s[j]
            else:
                strs.append(st)
                st = ""
        return strs