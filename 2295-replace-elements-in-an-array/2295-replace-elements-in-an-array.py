class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # Map each value to its current index in nums
        pos = {val: idx for idx, val in enumerate(nums)}
        
        for old_val, new_val in operations:
            # Find the index of the value to be replaced
            idx = pos[old_val]
            
            # Update the array in-place
            nums[idx] = new_val
            
            # Update the hash map: add new_val's index and remove old_val
            pos[new_val] = idx
            del pos[old_val]
            
        return nums