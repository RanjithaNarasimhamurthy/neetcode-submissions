class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # adj[i] will hold the list of neighbors of node i
        adj=[[] for _ in range(n)]
        # visit[i] becomes True once node i has been reached by some search
        visit=[False]*n
        # go through every edge once to build the graph
        for u,v in edges:
            # u can reach v
            adj[u].append(v)
            # v can reach u too, because the graph is undirected
            adj[v].append(u)
        # explore everything connected to this node
        def dfs(node):
            # look at each neighbor of the current node
            for nei in adj[node]:
                # only continue if we have not been here before
                if not visit[nei]:
                    # mark it before going deeper so nobody enters it twice
                    visit[nei]=True
                    # keep exploring from that neighbor
                    dfs(nei)
        # counts how many separate groups we find
        res=0
        # try every node as a possible starting point
        for node in range(n):
            # an unvisited node means we found a group we haven't seen yet
            if not visit[node]:
                # mark the starting node itself
                visit[node]=True
                # visit every node connected to it, which is the whole group
                dfs(node)
                # one full group has been explored, so count it
                res+=1
        # total number of groups
        return res
        