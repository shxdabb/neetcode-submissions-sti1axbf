class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        graph = {i:[] for i in range(n)}

        for p,q in edges:
            graph[p].append(q)
            graph[q].append(p)

        # graph = {0:[1,2,3],1:[0,4],2:[0],3:[0],4:[1]}

        visited = set()

        def iscycle(node,parent):

            visited.add(node)

            for nei in graph[node]:

                if nei == parent:
                    continue
                if nei in visited:
                    return True
                
                if iscycle(nei,node):
                    return True
            return False



        for node in range(n):
            if node not in visited:
                if iscycle(0,-1):
                    return False

        return len(edges) == n-1
