class Solution(object):
    def possiblyEquals(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        m, n = len(s1), len(s2)
        visited = set()

        def dfs(i, j, diff):
            if i == m and j == n:
                return diff == 0
            
            state = (i, j, diff)
            if state in visited:
                return False
            visited.add(state)

            # Parse consecutive digits in s1 when diff <= 0
            if diff <= 0 and i < m and s1[i].isdigit():
                num = 0
                k = i
                while k < m and s1[k].isdigit():
                    num = num * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + num):
                        return True
                    k += 1
                return False

            # Parse consecutive digits in s2 when diff >= 0
            if diff >= 0 and j < n and s2[j].isdigit():
                num = 0
                k = j
                while k < n and s2[k].isdigit():
                    num = num * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - num):
                        return True
                    k += 1
                return False

            # Match a letter in s1 against a wildcard from s2
            if diff < 0 and i < m and s1[i].isalpha():
                return dfs(i + 1, j, diff + 1)

            # Match a letter in s2 against a wildcard from s1
            if diff > 0 and j < n and s2[j].isalpha():
                return dfs(i, j + 1, diff - 1)

            # Direct character match when no wildcards remain
            if diff == 0 and i < m and j < n and s1[i] == s2[j]:
                return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)