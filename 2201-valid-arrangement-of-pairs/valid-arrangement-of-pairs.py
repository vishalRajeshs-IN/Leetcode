from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        degree_diff = defaultdict(int)  # out_degree - in_degree

        for u, v in pairs:
            adj[u].append(v)
            degree_diff[u] += 1
            degree_diff[v] -= 1

        # Default start node (used if the graph is an Eulerian circuit)
        start_node = pairs[0][0]
        for node, diff in degree_diff.items():
            if diff == 1:
                start_node = node
                break

        # Iterative Hierholzer's algorithm to avoid recursion depth limits
        path = []
        stack = [start_node]

        while stack:
            curr = stack[-1]
            if adj[curr]:
                stack.append(adj[curr].pop())
            else:
                path.append(stack.pop())

        # Reverse the post-order path and reconstruct the pairs
        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]