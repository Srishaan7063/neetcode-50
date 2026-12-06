class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for n in nums:
            if n in seen:        # if n already seen before -> that means its a duplicate
                return True
            seen.add(n)          # means n not seen->  not a duplicate  --> add n
        return False     
                                         

# Problem: Contains Duplicate
# Approach: set to track seen(duplicate) numbers --> hashing 
# Time: O(n) | Space: O(n)
