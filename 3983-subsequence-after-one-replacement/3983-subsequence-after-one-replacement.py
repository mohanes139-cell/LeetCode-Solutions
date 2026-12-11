class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # pref[i] = earliest index in t matching s[i] after matching s[0..i-1]
        pref = [m] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j < m:
                pref[i] = j
                j += 1
            else:
                break

        # Already a subsequence without any replacement
        if pref[n - 1] < m:
            return True

        # suff[i] = latest index in t matching s[i] before matching s[i+1..n-1]
        suff = [-1] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                suff[i] = j
                j -= 1
            else:
                break

        # Try replacing s[i] for each index i
        for i in range(n):
            left_end = pref[i - 1] if i > 0 else -1
            right_start = suff[i + 1] if i + 1 < n else m
            
            # Need at least one character in t between left_end and right_start
            if left_end + 1 < right_start:
                return True

        return False