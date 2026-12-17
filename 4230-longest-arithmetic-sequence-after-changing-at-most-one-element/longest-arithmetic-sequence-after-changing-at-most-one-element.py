class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        left = [2] * n
        left[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2
        right = [1] * n
        right[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2
        ans = max(left)
        for i in range(n):
            if i > 0 and left[i - 1] + 1 > ans:
                ans = left[i - 1] + 1
            if i < n - 1 and right[i + 1] + 1 > ans:
                ans = right[i + 1] + 1
            if 0 < i < n - 1:
                diff = nums[i + 1] - nums[i - 1]
                if diff % 2 == 0:
                    d = diff // 2
                    l_len = left[i - 1] if i >= 2 and nums[i - 1] - nums[i - 2] == d else 1
                    r_len = right[i + 1] if i + 2 < n and nums[i + 2] - nums[i + 1] == d else 1
                    if l_len + 1 + r_len > ans:
                        ans = l_len + 1 + r_len
        return ans