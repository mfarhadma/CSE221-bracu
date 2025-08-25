#task 3
#md farhad mahamud azad
#20301378


#import task1
input_file = open('C:\\Users\\mdfar\\OneDrive\\Desktop\\221\\leb\\lab 3\\input1.txt')
input_file = input_file.read()
input_file = input_file.split('\n')

places = int(input_file[0])


output_file = open('output3.txt', 'w')
output_file.write('Places: ')

graph_dict = {}

for i in range(1,places+1):
    lst = input_file[i].split()
    graph_dict[lst[0]] = lst[1:]


visited = []
printed = []

def DFS_VISIT(graph, node):
    visited.append(node)
    printed.append(node)
    
    for i in graph[node]:
        if i not in visited:
            DFS_VISIT(graph, i)

def DFS(graph, endpoint):
    
    for node in graph:
        if node not in visited:
            DFS_VISIT(graph, node)

    j = 0
    while printed[j] != endpoint:
        output_file.write(f'{printed[j]} ')
        j += 1
    output_file.write(f'{printed[j]}')
    
DFS(graph_dict, '12')

output_file.close()