# Md Farhad Mahamud Azad
# ID- 20301378
# Task 02

def insertion_sort(Arr):
    for i in range(0,len(Arr)-1):
        temp = Arr[i+1][0]

        for j in range(i,-1,-1):
            if(Arr[j][0]>temp):
                temporary = Arr[j]
                Arr[j] = Arr[j+1]
                Arr[j+1] = temporary
            else:
                break

input_file = open('C:\\Users\\mdfar\\OneDrive\\Desktop\\221\\leb\\lab 5 221\\input2.txt')
output_file = open('C:\\Users\\mdfar\\OneDrive\\Desktop\\221\\leb\\lab 5 221\\task2_output.txt', 'w')

input_file = input_file.read()
input_file = input_file.split('\n')

test_case, people = [int(i) for i in input_file[0].split()]

input_file = input_file[1:]
assignment = []

for i in range(test_case):
    x,y = [int(k) for k in input_file[i].split()]
    assignment.append([y,x])

insertion_sort(assignment)

queue = []
st = f'{assignment[0][1]} {assignment[0][0]}'

queue.append(st)

count = 0


new = []
new.append(assignment[0])


for j in range(people):
    another = []
    
    for i in range(1, len(assignment)):
        start = assignment[i][1]
        qu_finish = int(queue[-1][-1])
        
        if start >= qu_finish and assignment[i] not in new:
            st = f'{assignment[i][1]} {assignment[i][0]}'
            queue.append(st)
            new.append(assignment[i])

        else:
            if assignment[i] not in new:
                another.append(assignment[i])

    count = count+len(queue)
    queue = []
    st = f'{another[0][1]} {another[0][0]}'
    queue.append(st)

output_file.write(f'{count}')

output_file.close()