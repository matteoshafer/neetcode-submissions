
class Solution:
    def isValid(self, s: str) -> bool:
        fin = []
        for i in s:
            if i == "(" or i == "{" or i == "[":
                fin.append(i)
            elif i == ")" and fin and fin[-1] == "(":
                fin.pop()
            elif i == "]" and fin and fin[-1] == "[":
                fin.pop()
            elif i == "}" and fin and fin[-1] == "{":
                fin.pop()  
            else:
                return False
        
        return not fin