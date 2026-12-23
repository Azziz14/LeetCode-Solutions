class Solution:
    def appealSum(self, s: str) -> int:
        last_seen = [-1] * 26
        total = 0
        current = 0
        for i, ch in enumerate(s):
            idx = ord(ch) - ord('a')
            current += i - last_seen[idx]
            last_seen[idx] = i
            total += current
        return total