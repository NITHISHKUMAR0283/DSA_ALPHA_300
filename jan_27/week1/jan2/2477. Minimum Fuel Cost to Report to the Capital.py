class Solution(object):
    def minimumFuelCost(self, roads, seats):
        n = len(roads)+1
        adj  = [[]for _ in range(n)]
        for u , v in roads:
            adj[u].append(v)
            adj[v].append(u)

        visited = set([0])
        fuel =[0]

        def explore(curr , parent):
            incoming = 1
            count = 0
            for nei in adj[curr]:
                if nei ==parent:
                    continue
                incoming += explore(nei, curr)
            
            if curr ==0 :
                return 
            
            fuel[0]+=((incoming-1)+seats)//seats
            return incoming
        explore(0,0)
        return fuel[0]
