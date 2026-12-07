
class Solution:
    def minOperations(self, nums):

        parent = {}

        def find(x):
            if x not in parent:
                parent[x] = x

            if parent[x] != x:
                parent[x] = find(parent[x])

            return parent[x]

        operations = 0

        n = len(nums)

        for i in range(n // 2):

            x = find(nums[i])
            y = find(nums[n - 1 - i])

            if x != y:
                parent[x] = y
                operations += 1

        return operations
