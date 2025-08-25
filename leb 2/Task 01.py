#Md Farhad Mahamud Azad
#20301378
#task 01


def BubbleSort(ary):
    for cou in range(len(ary)):

        flag = True
        for i in range(0, len(ary) - cou - 1):

            if ary[i] > ary[i + 1]:
                (ary[i], ary[i + 1]) = (ary[i + 1], ary[i])
                flag = False

                if flag == True :
                    break


ary_input = open('input1.txt', 'r')
ary_input = ary_input.read()
ary_input = ary_input.split('\n')
ary_output = open('output1.txt', 'w')
ary = map(int, ary_input[1].split())

ary = list(ary)
BubbleSort(ary)

for j in ary:
    ary_output.write(f'{j} ')
ary_output.close()


