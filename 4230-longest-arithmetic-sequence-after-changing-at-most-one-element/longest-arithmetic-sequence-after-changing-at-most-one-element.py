from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        left = [1] * n
        left_diff = [0] * n
        left[1] = 2
        left_diff[1] = nums[1] - nums[0]

        for i in range(2, n):
            d = nums[i] - nums[i - 1]
            if d == left_diff[i - 1]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2
            left_diff[i] = d

        right = [1] * n
        right_diff = [0] * n
        right[n - 2] = 2
        right_diff[n - 2] = nums[n - 1] - nums[n - 2]

        for i in range(n - 3, -1, -1):
            d = nums[i + 1] - nums[i]
            if d == right_diff[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2
            right_diff[i] = d

        ans = max(
            max(left) + 1 if max(left) < n else n,
            max(right) + 1 if max(right) < n else n,
        )
        ans = min(ans, n)

        for i in range(n):
            if i > 0:
                ans = max(ans, left[i - 1] + 1)
            if i + 1 < n:
                ans = max(ans, right[i + 1] + 1)

            if 0 < i < n - 1:
                diff_neighbors = nums[i + 1] - nums[i - 1]
                if diff_neighbors % 2 == 0:
                    d = diff_neighbors // 2
                    left_len = left[i - 1] if (i - 1 == 0 or left_diff[i - 1] == d) else 1
                    right_len = right[i + 1] if (i + 1 == n - 1 or right_diff[i + 1] == d) else 1
                    if i - 1 > 0 and left_diff[i - 1] != d:
                        left_len = 1
                    if i + 1 < n - 1 and right_diff[i + 1] != d:
                        right_len = 1
                    ans = max(ans, left_len + 1 + right_len)

        return ans