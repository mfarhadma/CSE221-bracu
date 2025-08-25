#Md Farhad Mahamud Azad
#20301378
#task 3

def Insertion_Sort(Array):
    for cou in range(0,len(Array)):

        for i in range(cou-1,-1,-1):

            if(Array[i]<Array[i+1]):
                temp = Array[i]
                Array[i]=Array[i+1]
                Array[i+1]=temp
            else:
                break


ary_input = open('input3.txt')
ary_output = open('output3.txt', 'w')

ary_input = ary_input.read()
ary_input = ary_input.split('\n')

array_1 = map(int, ary_input[1].split())
array_1 = list(array_1)
array_2 = map(int, ary_input[2].split())
array_2 = list(array_2)

St_dict = {}

for i in range(int(ary_input[0])):
    if array_2[i] in St_dict.keys():
        St_dict[array_2[i]] += f' {array_1[i]}'
    else:
        St_dict[array_2[i]] = f'{array_1[i]}'
        
Insertion_Sort(array_2)

array_3=[]
for i in array_2:
    if i not in array_3:
        array_3.append(i)


for i in array_3:
    ary_output.write(f'{St_dict[i]} ')
    
ary_output.close()