class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
# Understand
# Input: array of integers and target
# Output: indices of two numbers that add up to target

# Plan
# 1. Create an empty dictionary
# 2. Loop through the array with its indices
# 3. Calculate the complement (target - num)
# 4. Check if the complement exists in the dictionary
# 5. If it exists, return both indices
# 6. Otherwise, store the current number and its index
# Impliment
        seen = {}
        for i, num in enumerate(nums):
            compliment = target - num
            if compliment in seen:
                return [seen[compliment], i]
            else:
                seen[num] = i
            
        