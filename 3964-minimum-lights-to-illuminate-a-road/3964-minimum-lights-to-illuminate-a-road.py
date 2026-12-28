class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        diff = [0] * (n + 1)

        # 1. Record ranges illuminated by existing working bulbs
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        # 2. Build visibility array using prefix sums
        covered = [False] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            if cur > 0:
                covered[i] = True

        # 3. Greedily place additional bulbs covering 3 positions at a time
        added = 0
        i = 0
        while i < n:
            if covered[i]:
                i += 1
            else:
                added += 1
                i += 3

        return added