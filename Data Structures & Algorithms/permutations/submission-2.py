class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result, curr = [], []
        inArray = [False] * len(nums)

        print(inArray)

        def backtrack():
            if len(curr) == len(nums):
                result.append(curr.copy())
                return

            # we append the number. Once we append, we keep track of the remaining numbers.
            for j in range(len(nums)):
                if inArray[j] == True:
                    continue

                curr.append(nums[j])
                inArray[j] = True
                backtrack()

                curr.pop()
                inArray[j] = False
            
            
            
        backtrack()
        return result