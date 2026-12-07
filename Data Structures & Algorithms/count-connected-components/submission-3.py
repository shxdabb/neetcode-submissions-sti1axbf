class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        rank = [1]*n
        parent = [i for i in range(n)]
        count = 0


        # rank = [1,1,1,1,1]
        # parent = [0,1,2,3,4]

        def find(x):
            if x!=parent[x]:
                parent[x] = find(parent[x])

            return parent[x]

        for u,v in edges:

            p1 = find(u)
            p2 = find(v)

            if p1==p2:
                continue
            if rank[p1] >= rank[p2]:
                parent[p2] = p1
                rank[p1] += rank[p2]
                count+=1

            if rank[p2] > rank[p1]:
                parent[p1] = p2
                rank[p2] += rank[p1]
                count+=1
        return n-count
            
