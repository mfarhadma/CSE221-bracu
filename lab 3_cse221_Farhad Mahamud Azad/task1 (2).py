#task 1 
#md farhad mahamud azad
#20301378

input_file = open('C:\\Users\\mdfar\\OneDrive\\Desktop\\221\\leb\\lab 3\\input1.txt')
input_file = input_file.read()
input_file = input_file.split('\n')

places = int(input_file[0])

graph_dict = {}

for i in range(1,places+1):

    lst = input_file[i].split()

    graph_dict[lst[0]] = lst[1:]

print(graph_dict)