#Md Farhad Mahamud Azad
#20301378
#task 2

def Selection_Sort(ary):

    for cou in range(len(ary)-1,-1,-1):
        maxv = ary[cou]
        max_idx = cou

        for i in range(0,cou):

            if(ary[i]>maxv):
                maxv = ary[i]
                max_idx = i

        temp = ary[max_idx]
        ary[max_idx]=ary[cou]
        ary[cou]=temp


ary_input = open('input2.txt')
ary_output = open('output2.txt', 'w')
ary_input = ary_input.read()
ary_input = ary_input.split('\n')
array = map(int, ary_input[0].split())

array = list(array)

cos = map(int, ary_input[1].split())
cos = list(cos)
Selection_Sort(cos)

for i in range(array[1]):
    ary_output.write(f'{cos[i]} ')
    
ary_output.close()