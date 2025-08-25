# Md Farhad Mahamud Azad
# ID- 20301378
# Task 01

import heapq
def Dijkstra( Graph, source):
    dist = [0] * ( len(Graph)+1 )
    visited = [False] * ( len(Graph)+1 )
    
    priority_queue = []
    for i in Graph :
        
        if i != source:
            dist[i] = float('inf')
            
        heapq.heappush( priority_queue, [dist[i], i] )

    while len(priority_queue) > 0:
        
        u = heapq.heappop(priority_queue)[1]
        if visited[u] == False:
            
            visited[u] = True
            for v in Graph[u] :
                
                if dist[u] + Graph[u][v] < dist[v]:
                    
                    dist[v] = dist[u] + Graph[u][v]
                    index1 = [float('inf') , v]
                    index1 = priority_queue.index(index1)
                    
                    if index1 in priority_queue:
                        priority_queue.pop(index1)
                        
                    heapq.heappush(priority_queue, [dist[v] , v])

    path = dist[list(Graph.keys())[-1]]
    return path



input_file = open('C:\\Users\\mdfar\\OneDrive\\Desktop\\221\\leb\\lab 4\\input1.txt')
input_file = input_file.read()

input_file = input_file.split('\n')

test_case = int(input_file[0])

input_file = input_file[1:]
output_file = open('C:\\Users\\mdfar\\OneDrive\\Desktop\\221\\leb\\lab 4\\output1.txt', 'w')

while test_case > 0:
    place, roads = [int(i) for i in input_file[0].split()]
    
    input_file = input_file[1:]
    titans = 0
    connections = {}

    for j in range(roads):
        
        u, v, w = [int(k) for k in input_file[j].split()]

        danger = {v: w}


        if u in connections.keys():
            connections[u][v] = w

        else:
            connections[u] = {}
            connections[u][v] = w


    if len(connections.keys()) < place and len(connections.keys()) > 0:
        key = list(connections.keys())
        
        key.sort()
        k = key[-1]
        
        while k != place:
            
            k += 1
            connections[k] = {}

        titans = Dijkstra(connections, 1)
        
    output_file.write( f'{titans}\n' )

    input_file = input_file[ roads: ]
    test_case = test_case - 1
    
output_file.close()