class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_set = set(s)
        t_set = set(t)
        if Counter(s) == Counter(t):
            return True
        else:
            return False