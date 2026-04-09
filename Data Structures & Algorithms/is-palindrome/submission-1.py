class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        new_s=""
        for char in s:
            if char.isalnum():
                new_s+=char
        ns=""
        for i in range(len(new_s)):
                ns+=new_s[len(new_s)-1-i]
  
        if ns==new_s:
            return True
        else: 
            return False