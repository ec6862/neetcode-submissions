class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()

        res, curr = [], []
        
        def backtrack(i, total):
            if total == target:
                res.append(curr.copy())
                return

            if i >= len(candidates) or total > target:
                return

            # 1st option: use the current number
            curr.append(candidates[i])
            backtrack(i + 1, total + candidates[i])

            # 2nd option: we do not use this number
            curr.pop()
            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1
            backtrack(i + 1, total)

        backtrack(0, 0)
        return res
        # [1,2,2,4,5,6,9]

        # # edge 1: No duplicate combinations
        # [1,2,5] # first 2
        # [1,2,5] # second 2
        # # solution: if there are duplicates, we skip to the last iteration of the number
        #     # but what about solutions that have duplicates?

        


        