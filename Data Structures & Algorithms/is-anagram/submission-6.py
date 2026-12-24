class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_set = set(s)
        t_set = set(t)
        s_dict = {}
        t_dict = {}
        for i in s_set:
            s_dict[i] = s.count(i)
        for j in t_set:
            t_dict[j] = t.count(j)
        if s_dict == t_dict:
            return True
        return False