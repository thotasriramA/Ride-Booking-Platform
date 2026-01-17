'''a = {10,20,30}
b = {20,30,20}
for i in a:
    if i in b:
        print(i,end = " ")'''

#second quastion


'''set1 = {10,20,30,40}
set2 = {20,30,5,9,60}
set3 = set()
for i in set1:
    if i in set2:
        continue
    print(i,end = " ")'''

# third programe

'''set1 = {10,20,30,40}
list1 = [{20,30,5,9,60},{1,2,3,4,5},{10,20,30,40}]

list_set1 = 0
list_set2 = 0
list_set3 = 0

for i in set1:
    if i in list1[0]:
        list_set1 += 1
    if i in list1[1]:
        list_set2 += 1
    if i in list1[2]:
        list_set3 += 1


print(max(list_set1,list_set2,list_set3))'''

'''set1 =  {2,3,4,5,6,7,8,10}
even_set = set()
odd_set = set()
for i in set1:
    if i % 2 == 0:
        even_set.add(i)
    else:
        odd_set.add(i)
print("Even set :",even_set)
print("Odd set :",odd_set)'''


'''list_sets = [
    {1,2,3},
    {3,2,1},
    {1,2},
    {2,1},
    {7,7,8},
    {10,20,30}
]

appednded = []
for i in list_sets:
    if i not in appednded:
        appednded.append(i)
print(appednded)'''

'''set1 = {8, 20,2, 30, 40,1}

set2 = set1[0]
set3 = set()
for i in range(len(set1)):
    if set1[1] < set2:
        set3.add(set1[1])
print(set3)'''
'''
original = [1,2,3,[5,6]]
copy  = []
for i in original:
    copy.append(i)
copy[0] = 10
copy[3][0] = 7
print("original data: ",original)
print("copy data: ",copy)'''

'''import random

ran = random.randint(1,6)

while True:
    
    intpu = int(input("enter the number between 1 to 10:  "))
    if intpu == ran:
        print(20 * "-")
        print("ERRIPUKA..🖖😒")
        print("-" * 20)
        break
    else:
        print(20 * "-")
        print("MADDA KUDU....😂")
        print(20 * "-")'''




import numpy as np

list_data   = np.array([[["A","B","C"],["D","E","F"],["G","H","I"]],
                       [["J","K","L"],["M","N","O"],["P","Q","R"]],
                       [["S","T","U"],["V","W","X"],["Y","Z"," "]]])

word = list_data(0,2,2) + list_data(0,2,3) + list_data(0,2,3)


print(word)


        

