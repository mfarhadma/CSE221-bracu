#task 2
#md farhad mahamud azad
#20301378


#import task1
input_file = open('C:\\Users\\mdfar\\OneDrive\\Desktop\\221\\leb\\lab 3\\input1.txt')
input_file = input_file.read()
input_file = input_file.split('\n')

places = int(input_file[0])


output_file = open('output2.txt', 'w')
output_file.write('Places: ')

graph_dict = {}

for x in range(1, places+1):
    lst = input_file[x].split()
    graph_dict[lst[0]] = lst[1:]


visited = [0]*places
queue = []

def BFS( visited, graph, node, endpoint ):
    visited.append(node)
    queue.append(node)
    
    while queue:
        p = queue.pop(0)
        output_file.write(f'{p} ')
        
        if p == endpoint:
            break
            
        for neighbour in graph[p]:
            if neighbour not in visited:
                visited.append(neighbour)
                queue.append(neighbour)

BFS( visited, graph_dict, '1', '12' )

output_file.close()
