class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        permute,res = [],[]
        def dfs(nums):
            if len(permute) == len(nums):
                res.append(permute[:])
                return
            
            for i in nums:
                if i not in permute:
                    permute.append(i)
                    dfs(nums)
                    permute.pop()
            

        dfs(nums)
        return res

        
        