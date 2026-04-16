#1
#()
"""
from random import *
num=[randint (10,99)for i in range(10)]
print(num)
def sum_0(num):
    sum_=0
    while num>0:
        dig = num%10
        num//=10
        sum_+=dig
    return sum_

for i in range (10):
    for s in range (8,i-1,-1):
        if sum_0(num[s])>sum_0(num[s+1]):
            num[s],num[s+1]=num[s+1],num[s]
print(num)
"""
#1
"""
from random import *
num=[randint (10,99)for i in range(10)]
print(num)
def artan(num):
    for i in range (len(num)):
        for s in range (len(num)-2,i-1,-1):
            if num[s]>num[s+1]:
                num[s],num[s+1]=num[s+1],num[s]
    return num
def azalan(num):
    for i in range (len(num)):
        for s in range (len(num)-2,i-1,-1):
            if num[s]<num[s+1]:
                num[s],num[s+1]=num[s+1],num[s]
    return num
print(f"{artan(num[:5])+azalan(num[5:])}")
"""
#2
"""
from random import *
num=[randint (-100,100)for i in range(10)]
print(num)
def azalan(num):
    for i in range (len(num)):
        for s in range (len(num)-2,i-1,-1):
            if num[s]<num[s+1]:
                num[s],num[s+1]=num[s+1],num[s]
    return num
num_=azalan(num)
count=0
for i in range (10):
    if num[i]>0:
        count+=1
a=azalan(num)[:count]+azalan(num)[10:count:-1]
print(a)
"""
#3
"""
from random import *
num=[randint (-100,100)for i in range(1000)]
print(num)

from random import choice
def qsort (A):
    if len() <= 1 : return A
    x=random.choice(A)
    B1=[b for b in A if b<x]
    BX =[b for b in A if b==x]
    B2=[b for b in A if b<x]
    return qSort(B1)+BX+qSort(B2)
def azalan(num):
    for i in range (len(num)):
        for s in range (len(num)-2,i-1,-1):
            if num[s]<num[s+1]:
                num[s],num[s+1]=num[s+1],num[s]
    return num
"""
#1
'''
from random import *
num=[randint (0,5)for i in range(10)]
print(num)
len_1,output,char=0,'',input()
for t in num:len_1+=1
for l in range(len_1):
    if l==char:output+='l'+' '
'''
#3
"""
num=[]
for i in range (5):num+=[input()]
print(num)
for i in range (5):
    for s in range (5-i-1):
        if num[s]>num[s+1]:
            num[s],num[s+1]=num[s+1],num[s]
print(num)
"""
#4
"""
num=[]
n= int(input(f'nece ad daxil edeceksiniz: '))
for i in range (n):num+=[input("Ad, ata adı və soyadınizi daxil edin:\n")]
print(f"Evvelki: {num}")
for i in range (n):
    for s in range (n-i-1):
        if num[s][5]>num[s+1][5]:
            num[s],num[s+1]=num[s+1],num[s]
print(num)
"""
#8
"""
from random import *
n= int(input(f'nece eded daxil edeceksiniz: '))
num=[randint (0,5)for i in range(n)]
print(f"Massiv: {num}")
muqayise_count=0
for i in range (n):
    for s in range (n-i-1):
        if num[s]>num[s+1]:
            num[s],num[s+1]=num[s+1],num[s]
            muqayise_count+=1
print(f"Chesidlemeden sonra: {num}")
char=int(input(f"X ededi daxil edin: "))
if char in num:print(f"{char} ededi tapildi.")
else:print(f"{char} ededi tapilmadi.")
print(f"Muqayiselerin sayi: {muqayise_count}")
"""
#9
"""
from random import *
n = int(input(f'nece eded daxil edeceksiniz: '))
num = [randint (0,5)for i in range(n)]
print(f"Massiv: {num}")
char_count = 0
for i in range (n) :
    for s in range (n-i-1) :
        if num[s] > num[s+1] :
            num[s], num[s+1] = num[s+1], num[s]
print (f"Chesidlemeden sonra: {num}")
char =int(input(f"X ededi daxil edin: "))
left = 0
right = n - 1
first_index = -1
while left <= right:
    mid = (left + right) // 2
    if num[mid] == char:
        first_index=mid
        right = mid - 1
    elif num[mid] < char:
        left = mid + 1
    else:
        right = mid - 1
left = 0
right = n - 1
last_index = -1
while left <= right:
    mid = (left + right) // 2
    if num[mid] == char:
        last_index=mid
        left = mid + 1
    elif num[mid] < char:
        left = mid + 1
    else:
        right = mid - 1
if first_index != -1 :
    char_count = last_index - first_index + 1
    print(f"{char} ededi {char_count} defe tekrar edir. ")
else:
    print(f"{char} ededi tapilmadi")
"""
#10
"""
from random import *
n= int(input(f'nece eded daxil edeceksiniz: '))
num=[randint (0,5)for i in range(n)]
print(f"Massiv: {num}")
print(f"Chesidlemeden sonra: {num}")
char=int(input(f"X ededi daxil edin: "))
lamp = 0
left = 0
right = n - 1
first_index = -1
while left <= right:
    mid = (left + right) // 2
    if num[mid] == char:
        print(f"{char} ededi tapildi.")
        lamp = 1
        break
    elif num[mid] < char:
        left = mid + 1
    else:
        right = mid - 1
if lamp == 0 :
    for i in range (char) :
        left = 0
        right = n - 1
        while  left <= right:
            mid = (left + right) // 2
            if num[mid] == char - i :
                print(f"{char} ededi tapilmadi. En yaxin eded: {char - i}")
                lamp = 1
                if num[mid] == char + i :
                    print(f"{char} ededi tapilmadi. En yaxin eded: {char + i}")
                break
            if num[mid] == char + i :
                print(f"{char} ededi tapilmadi. En yaxin eded: {char + i}")
                lamp = 1
                break
            elif num[mid] < char + i or num[mid] < char - i :
                left = mid + 1
            else:
                right = mid - 1
        if lamp == 1 : break
"""
#11
"""
from random import *
n = int(input(f'nece eded daxil edeceksiniz: '))
num=[randint (0,5)for i in range(n)]
print(f"Massiv: {num}")
print(f"Chesidlemeden sonra: {num}")
new = []
for i in num [0 ; len (num) // 2] :
    while i>0 :
        dig = i % 10
        i //= 10
        if dig % 2 == 1 :
            count += 1
"""
