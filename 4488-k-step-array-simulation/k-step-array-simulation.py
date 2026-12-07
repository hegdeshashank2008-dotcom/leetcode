
class Solution:
    def simulateArray(self, nums, k):

        for step in range(k):

            updated = nums[:]

            for i in range(len(nums)):

                if i > 0 and nums[i] > nums[i - 1]:
                    updated[i] += 1

                if i < len(nums) - 1 and nums[i] <= nums[i + 1]:
                    updated[i] -= 1

            nums = updated

        return nums
