class Solution:
    def getOrder(self, tasks: list[list[int]]) -> list[int]:
        n=len(tasks)
        arr=[]
        for i in range(n):
            arr.append([tasks[i][0], tasks[i][1], i])
        arr.sort()
        heap=[]
        result=[]
        time=0
        i=0
        while i<n or heap:
            if not heap and time<arr[i][0]:
                time=arr[i][0]
            while i<n and arr[i][0]<=time:
                enqueue, processing, index=arr[i]
                heapq.heappush(heap, (processing, index))
                i+=1

            processing, index = heapq.heappop(heap)

            time+=processing
            result.append(index)
        return result
        