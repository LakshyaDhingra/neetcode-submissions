class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s = sorted(s)
        t = sorted(t)
        s1 = set(s)
        t1 = set(t)
        count_s = {}
        count_t = {}
        if s1 == t1:
            for j in s1:
                count_s[j] = s.count(j)
            for k in t1:
                count_t[k] = t.count(k)
            if count_s == count_t:
                return True
            else:
                return False
        else:
            return False
