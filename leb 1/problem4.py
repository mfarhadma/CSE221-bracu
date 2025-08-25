# MD FARhad Mahamud Azad
# ID: 20301378
# question 4

matrix = open('C:\\Users\\mdfar\\OneDrive\\Desktop\\221\leb1\\matrix.txt', 'r')
result = open('C:\\Users\\mdfar\\OneDrive\\Desktop\\221\leb1\\matrix output.txt', 'w')

x = []
y = []

matrices = matrix.read()
matrices = matrices.split('\n')
array = map(int, matrices[0].split())
array = list(array)
n = len(array)
z = []


for i in range(n):
    array = map(int, matrices[i].split())
    array = list(array)
    x.append(array)


for j in range(n+1,len(matrices)):
    array = map(int, matrices[j].split())
    array = list(array)
    y.append(array)


for w in range(n):
    array = [0]*n
    z.append(array)


for x in range(n):
    for y in range (n):
        for z in range(n):
            c[x][y] += a[x][z]*b[z][y]

for r in range(n):
    for p in range(n):
        if p != n-1:
            data = result.write(f'{c[r][p]} ')
        elif r != n-1:
            data = result.write(f'{c[r][p]}\n')
        else:
            data = result.write(f'{c[r][p]}')
            
result.close()
matrix.close()