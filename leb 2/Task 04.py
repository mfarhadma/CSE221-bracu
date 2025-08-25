#Md Farhad Mahamud Azad
#20301378
#task 4

ary_input = open('input4.txt')
ary_output = open('output4.txt', 'w')
ary_input = ary_input.read()
ary_input = ary_input.split('\n')

array_1 = map(int, ary_input[1].split())
array_1 = list(array_1)

l=[]
for i in array_1:
    zoo=int(i)
    l.append(zoo)
new=l

def MergeSort(a):
    if len(a) > 1:
        mid = len(a) // 2
        left = a[:mid]
        right= a[mid:]
        MergeSort(left)
        MergeSort(right)
        i = 0
        j = 0
        k= 0
        
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                a[k] = left[i]
                i=i+1
            else:
                a[k] = right[j]
                j=j+1
            k += 1

        while i < len(left):
            a[k] = left[i]
            i= i+ 1
            k= k+1

        while j < len(right):
            a[k] = right[j]
            j= j+1
            k=k+1

MergeSort(new)


for j in new:
    ary_output.write(f'{j} ')

ary_output.close()
