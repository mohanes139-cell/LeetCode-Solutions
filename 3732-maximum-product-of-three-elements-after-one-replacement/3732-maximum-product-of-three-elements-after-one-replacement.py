class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Sort by absolute value to find the two elements with the largest magnitudes
        nums.sort(key=abs)
        
        # Multiply the two largest magnitudes by 10^5
        return abs(nums[-1]) * abs(nums[-2]) * 10**5