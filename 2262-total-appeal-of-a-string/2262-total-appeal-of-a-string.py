class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        last = {}      # Stores the most recent index of each character
        cur = 0        # Total appeal of all substrings ending at index i
        total = 0      # Running sum of all appeals

        for i, ch in enumerate(s):
            cur += i - last.get(ch, -1)
            total += cur
            last[ch] = i

        return total