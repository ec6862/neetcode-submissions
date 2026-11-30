class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # [1, 2, 3]
        # LIST: [1, 2, 3], [1, 3, 2], [2, 1, 3]
        res, curr = [], []
        inArray = [False] * len(nums)

        def backtrack(i):
            if len(curr) == len(nums):
                res.append(curr[:])
                return
            
            if i > len(nums):
                return
            
            for i in range(len(nums)):
                if inArray[i] == True:
                    continue

                curr.append(nums[i])
                inArray[i] = True

                backtrack(i + 1)

                curr.pop()
                inArray[i] = False
        
        backtrack(0)
        return res