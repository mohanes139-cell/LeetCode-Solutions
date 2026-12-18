from itertools import accumulate
from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pref_nums = list(accumulate(nums, initial=0))
        pref_cost = list(accumulate(cost, initial=0))
        total_cost = pref_cost[n]

        # dp[l] = min cost to divide suffix nums[l..n-1]
        dp = [0] * (n + 1)

        for l in range(n - 1, -1, -1):
            suffix_cost = total_cost - pref_cost[l]
            k_penalty = k * suffix_cost
            best = float('inf')

            for r in range(l, n):
                sub_cost = pref_cost[r + 1] - pref_cost[l]
                curr = pref_nums[r + 1] * sub_cost + k_penalty + dp[r + 1]
                if curr < best:
                    best = curr

            dp[l] = best

        return dp[0]