from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        
        # pref[i]: longest non-decreasing subarray ending at i
        pref = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                pref[i] = pref[i - 1] + 1
                
        # suff[i]: longest non-decreasing subarray starting at i
        suff = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suff[i] = suff[i + 1] + 1
                
        # Case 1: Extend an existing non-decreasing subarray by 1 element
        ans = min(n, max(pref) + 1)
        
        # Case 2: Replace nums[i] to bridge pref[i - 1] and suff[i + 1]
        for i in range(1, n - 1):
            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, pref[i - 1] + 1 + suff[i + 1])
                
        return ans