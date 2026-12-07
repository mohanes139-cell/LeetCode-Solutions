class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        buckets = 0
        i = 0
        n = len(hamsters)
        
        while i < n:
            if hamsters[i] == 'H':
                # 1. Prefer placing a bucket to the right (i + 1) to potentially feed a future hamster
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    # Skip i + 1 (the bucket) and i + 2 (already fed if it's a hamster)
                    i += 3
                # 2. Otherwise, we must place a bucket to the left (i - 1)
                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                    i += 1
                # 3. Neither side has an empty spot
                else:
                    return -1
            else:
                i += 1
                
        return buckets