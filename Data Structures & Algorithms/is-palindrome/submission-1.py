class Solution:
    def isPalindrome(self, s: str) -> bool:
        s1 = s.lower()
        s2 = ''.join(char for char in s1 if char.isalnum())
        r = s2[::-1]
        print(s2)
        print(r)
        if r == s2:
            return True
        else:
            return False