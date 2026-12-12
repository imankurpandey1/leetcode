class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}  # Maps each visited number to its index: {num: index}
        for i in range(len(nums)):  # Iterate through indices of nums
            req = target - nums[i]  # Complement needed to reach target
            if req in seen:  # Check if the complement has been seen before
                return [seen[req], i]  # Return complement's index and current index
            seen[nums[i]] = i  # Record current number and its index