class Solution(object):
    def bfs(self,graph,group,i):
        group[i]=-1
        q = deque()
        q.append(i)
        
        curr = -1
        while q:
            for _ in range(len(q)):
                i = q.popleft()
                for nei in graph[i]:
                    if nei in group:
                        side = group[nei]
                        if group[nei]==curr:
                            return False
                    else:                        
                        q.append(nei)
                    group[nei]=curr*-1
            curr*=-1
        return True
        
    def isBipartite(self, graph):


        group = {}


        n = len(graph)
        for i in range(n):
            if i not in group:
                res=self.bfs(graph,group,i)
                if res==False:                    
                    print(group)
                    return False
 
        if len(group)<n:
            return False
        return True

