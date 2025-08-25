# Md Farhad Mahamud Azad
# ID- 20301378
# Task 02

import heapq

def Dijkstra(Graph, source ) :
    dist = [0] * ( len(Graph) + 1 )
    
    visited = [False] * (len(Graph) + 1)
    priority_queue = []
    
    path = [0] * (len(Graph) + 1)
    for i in Graph:
        
        if i != source:
            dist[i] = float('inf')
            
        heapq.heappush(priority_queue, [dist[i], i])
    while len(priority_queue)>0:
        
        u = heapq.heappop( priority_queue )[1]
        if not visited[u]:
            
            visited[u] = True
            for v in Graph[u] :
                
                if dist[u] + Graph[u][v] < dist[v] :
                    
                    dist[v] = dist[u] + Graph[u][v]
                    if u not in path :
                        
                        path[v] = u
                        
                    index1 = [float('inf') , v]
                    index1 = priority_queue.index( index1 )
                    
                    if index1 in priority_queue:
                        priority_queue.pop( index1 )
                        
                    heapq.heappush( priority_queue, [dist[v] , v ] )

    return path


input_file =  open('C:\\Users\\mdfar\\OneDrive\\Desktop\\221\\leb\\lab 4\\input1.txt')

input_file = input_file.read()
input_file = input_file.split('\n')

test_case = int(input_file[0])
input_file = input_file[1:]
output_file = open('C:\\Users\\mdfar\\OneDrive\\Desktop\\221\\leb\\lab 4\\output2.txt', 'w')


while test_case > 0:
    
    place, roads = [ int(i) for i in input_file[0].split() ]
    input_file = input_file[1:]

    roads_map = []
    paths = [place]
    
    connections = {}
    count = 0
    
    for j in range(roads):
        u, v, w = [int(k) for k in input_file[j].split()]

        danger = { v: w }


        if u in connections.keys():
            connections[u][v] = w

        else:
            connections[u] = {}
            connections[u][v] = w

        count = count + 1

    if len(connections.keys()) < place and len(connections.keys()) > 0 :
        
        key = list(connections.keys())
        key.sort()
        
        k = key[-1]
        while k != place:
            
            k += 1
            connections[k] = {}

        paths = Dijkstra(connections, 1)
        paths.append(place)
        
    for i in paths:
        if i != 0:
            
            output_file.write( f'{i} ' )
            
    output_file.write( f'\n' )

    input_file = input_file[ count : ]
    test_case = test_case - 1


output_file.close()