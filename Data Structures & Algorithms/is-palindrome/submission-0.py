class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        s = s.replace(" ", "")
        print(s)
        rev_s =  s[::-1]
        print(rev_s)
        clean = ""
        for i in s:
            if i.isalnum():
                clean += i
        
        return clean == clean[::-1]