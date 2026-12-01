class Solution:
    def maxProbability(self, n: int, edges: list[list[int]], succProb: list[float], start_node: int, end_node: int) -> float:
        graph=[[] for _ in range(n)]
        for i in range(len(edges)):
            a,b=edges[i]
            p=succProb[i]
            graph[a].append((b,p))
            graph[b].append((a,p))
        prob=[0]*n
        prob[start_node]=1
        heap=[(-1,start_node)]
        while heap:
            curr, node=heapq.heappop(heap)
            curr=-curr
            if node==end_node:
                return curr
            if curr<prob[node]:
                continue
            for nei, p in graph[node]:
                newProb = curr*p
                if newProb>prob[nei]:
                    prob[nei]=newProb
                    heapq.heappush(heap,(-newProb,nei))
        return 0