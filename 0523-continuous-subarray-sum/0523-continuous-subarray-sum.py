class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        curr_sum = 0
        seen_at = {0: -1}

        for curr_idx, num in enumerate(nums):
            curr_sum += num
            mod = curr_sum % k

            if mod in seen_at:
                prev_idx = seen_at[mod]
                if curr_idx - prev_idx >= 2:
                    return True
            else:
                seen_at[mod] = curr_idx

        return False