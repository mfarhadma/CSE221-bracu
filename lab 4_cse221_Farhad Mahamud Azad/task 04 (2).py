# Md Farhad Mahamud Azad
# ID: 20301378
# Task 04

import heapq

def Network(graph,source):
    
    dist = [float('inf')] * (len(graph)+ 1)
    visited = [False] * (len(graph)+ 1)
    
    priority_queue = []
    for v in graph:
        
        if v!= source:
            dist[v] = float('-inf')
            
        heapq.heappush(priority_queue,[dist[v] * -1 , v])
        
    while len(priority_queue) > 0:
        u = heapq.heappop(priority_queue)[1]
        
        if visited[u] == False:
            visited[u] = True
            
            for v in graph[u]:
                alt = min( dist[u] , graph[u][v])
                
                if alt > dist[v]:
                    dist[v] = alt
                    
                    index1 = [float('inf'), v]
                    index1 = priority_queue.index( index1)
                    
                    if index1 in priority_queue:
                        priority_queue.pop( index1)
                        
                    heapq.heappush(priority_queue , [dist[v]* -1 , v])
                    
    dist[source] = 0
    for i in range(len(dist)):
        
        if dist[i] == float('-inf'):
            dist[i] = -1
            
    return dist[1:]



input_file = open('C:\\Users\\mdfar\\OneDrive\\Desktop\\221\\leb\\lab 4\\input4.txt')
input_file = input_file.read()

input_file = input_file.split('\n')

test_case = int(input_file[0])
input_file = input_file[1:]

output_file = open('C:\\Users\\mdfar\\OneDrive\\Desktop\\221\\leb\\lab 4\\output4.txt', 'w')


while test_case > 0:
    
    device, links = [int(i) for i in input_file[0].split()]
    input_file = input_file[1:]
    
    titans = [0]
    connections = {}

    for j in range(links):
        u, v, w = [int(k) for k in input_file[j].split()]

        danger = {v: w}

        if u in connections.keys():
            connections[u][v] = w

        else:
            connections[u] = {}
            connections[u][v] = w


    if len(connections.keys()) < links+1 and len(connections.keys()) > 0:
        
        key = list(connections.keys())
        key.sort()
        
        k = key[-1]
        while k != device:
            
            k+=1
            connections[k] = {}

        src = input_file[links]
        
        titans = Network(connections, int(src))

    for j in range(len(titans)):
        
        if j == len(titans)-1:
            output_file.write( f'{titans[j]}\n')
            
        else:
            output_file.write( f'{titans[j]} ')

    input_file = input_file[ links+1:]
    test_case = test_case - 1


output_file.close()