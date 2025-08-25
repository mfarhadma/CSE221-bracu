# Md Farhad Mahamud Azad
# ID- 20301378
# Task 03

def insertion_sort(Arr):
    for i in range(0,len(Arr)-1):
        temp = Arr[i+1]
        for j in range(i,-1,-1):
            if(Arr[j]>temp):
                temporary = Arr[j]
                Arr[j] = Arr[j+1]
                Arr[j+1] = temporary
            else:
                break

input_file = open('C:\\Users\\mdfar\\OneDrive\\Desktop\\221\\leb\\lab 5 221\\input3.txt')
output_file = open('C:\\Users\\mdfar\\OneDrive\\Desktop\\221\\leb\\lab 5 221\\task3_output.txt', 'w')

input_file = input_file.read()
input_file = input_file.split('\n')

test_case = int(input_file[0])
assignment = [int(k) for k in input_file[1].split()]

insertion_sort(assignment)
sequence = input_file[2]

brother = []
sister = []
none = []
boy_time = 0
girl_time = 0
count = 0

for i in sequence:
    
    if i == 'J':
        
        brother.append(assignment[count])
        output_file.write(f'{assignment[count]}')
        boy_time = boy_time+assignment[count]
        count += 1

    else:
        for j in range(len(brother)-1,-1,-1):
            
            if brother[j] not in sister:
                sister.append(brother[j])
                
                output_file.write(f'{brother[j]}')
                
                girl_time = girl_time+brother[j]
                
                break

output_file.write(f'''
Jack will work for {boy_time} hours
Jill will work for {girl_time} hours''')

output_file.close()