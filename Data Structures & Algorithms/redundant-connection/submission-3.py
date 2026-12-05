class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # n edges means n nodes (a tree has n-1 edges, plus one extra)
        n = len(edges)
        # adjacency list, index 0 unused because nodes are labeled 1 to n
        adj = [[] for _ in range(n + 1)]

        # DFS that answers: "do I reach an already visited node again?"
        def dfs(node, par):
            # seen this node earlier in this DFS, so we looped back, cycle
            if visit[node]:
                return True
            # mark this node as visited
            visit[node] = True
            # look at every neighbor of this node
            for nei in adj[node]:
                # going back to the node we just came from is not a cycle
                if nei == par:
                    continue
                # go deeper, remember that we came from node
                if dfs(nei, node):
                    # a cycle was found below us, pass True all the way up
                    return True
            # explored everything from here and found no cycle
            return False

        # add edges one at a time, in the given order
        for u, v in edges:
            # connect u to v
            adj[u].append(v)
            # connect v to u (undirected graph, so both ways)
            adj[v].append(u)
            # fresh visited array, since each edge gets its own DFS
            visit = [False] * (n + 1)

            # start from u with no parent, a cycle must include this new edge
            if dfs(u, -1):
                # this edge closed a cycle, so it is the redundant one
                return [u, v]
        # never reached for valid input, but Python wants a return
        return []