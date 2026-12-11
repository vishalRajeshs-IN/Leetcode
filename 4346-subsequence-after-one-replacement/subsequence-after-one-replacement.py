class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # pref[i]: earliest index in t where s[0..i] finishes matching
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

        # suff[i]: latest index in t where s[i..n-1] starts matching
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

        # Try replacing s[i] for every index i
        for i in range(n):
            left_bound = pref[i - 1] if i > 0 else -1
            right_bound = suff[i + 1] if i + 1 < n else m

            # Need valid prefix & suffix matches with at least 1 character between them in t
            if left_bound < m and right_bound >= 0 and left_bound + 1 < right_bound:
                return True

        return False