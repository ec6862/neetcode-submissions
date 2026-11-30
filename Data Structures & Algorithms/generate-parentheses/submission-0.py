class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def dfs(l, r, curr):
            if l == 0 and r == 0:
                res.append(curr)
                return
            
            if l < 0 or r < 0:
                return
            
            print(f"curr: {curr}")
            
            if l > 0:
                curr += "("
                dfs(l - 1, r, curr)
                curr = curr[:-1]

            if r > l:
                curr += ")"
                dfs(l, r - 1, curr)
                curr = curr[:-1]
        
        dfs(n, n, "")
        return res