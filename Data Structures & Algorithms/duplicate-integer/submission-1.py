class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        newl = []
        for i in nums:
            if i not in newl:
                newl.append(i)
            else:
                return True
            
        return False