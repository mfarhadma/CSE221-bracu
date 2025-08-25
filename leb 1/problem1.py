#Md Farhad Mahamud Azad
#20301378
#section 07
#leb 01, cse221


def parity(num):
    if int(num)%2==0:
        return 'even'
    elif int(num)%2!=0:
        return 'odd'
    

def  isPalindrome(word):
    if word == "":
        return False
        
    s= len(word)-1
    l= (len(word)//2)
    
    for i in range(l):
        if word[i] != word[s-i]:
            return False
    return True

fdata= open('C:\\Users\\mdfar\\OneDrive\\Desktop\\221\leb1\\input.txt')  
fdata2= fdata.read()
data= (fdata2.split('\n'))

 
fileout= open('C:\\Users\\mdfar\\OneDrive\\Desktop\\221\leb1\\output.txt', 'w')    

total_cou =0
odd_cou =0
even_cou =0
no_pry_cou =0
pldm_cou =0
notplmd_cou =0
print(data)
    
    
for i in data:

    p= i.split(' ')
    total_cou += 1
    num = p[0]
    word = p[1]

    
    if "." in num:
        no_pry_cou +=1
        fileout.write(f'{num} cannot have parity ')

    elif parity(num) == "odd": 
        odd_cou += 1
        fileout.write(f'{num} has odd parity ')
        
    elif parity(num) == "even":
        even_cou += 1
        fileout.write(f'{num} has even parity ' )

    if isPalindrome(word) == True:
        fileout.write( f'and {word} is a palindrome \n')
        pldm_cou += 1

    elif isPalindrome(word) == False:
        notplmd_cou += 1
        fileout.write( f'and {word} is not a palindrome \n')
        
        
        
odd_prcntg= (odd_cou/total_cou)*100
even_prcntg= (even_cou/total_cou)*100
no_parity_prcntg= (no_pry_cou/total_cou)*100
plndrm_prcntg= (pldm_cou/total_cou)*100
notplndrm_prcntg= (notplmd_cou/total_cou)*100


filerec= open('C:\\Users\\mdfar\\OneDrive\\Desktop\\221\leb1\\record.txt', 'w')    
filerec.write( f'Percentage of odd parity: {odd_prcntg}% \n')
filerec.write( f'Percentage of even parity: {even_prcntg}% \n')
filerec.write( f'Percentage of no parity: {no_parity_prcntg}% \n')
filerec.write( f'Percentage of palindrome: {plndrm_prcntg}% \n')
filerec.write( f'Percentage of non-palindrome: {notplndrm_prcntg}% \n')

    
fdata.close()
file.close()
filerec.close()
fileout.close()