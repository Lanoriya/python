#1
''' for i in range(10):
    print(i)
'''
#2
''' i = 0
while i < 10:
    print(i)
    i = i + 1
'''
#3
''' for i in range(10):
    if i == 7:
        break
    print(i, end = " ")
'''
#4
'''
for i in range(10):
    if i == 7:
        continue
    print(i, end = " ")
'''
#Цикл for
'''
for i in range(10):
    print(i, end = " ")
'''
#Цикл while
'''
i = 0
while i < 10:
    print(i, end= " ")
    i = i + 1
'''
#От-До точное значение
'''
a = int(input("Введите число A: "))
b = int(input("Введите число B: "))
for i in range(a,b+1):
    print(i, end = " ")
    '''
#break - если больше 10, то ломается
'''
a = int(input("Введите число A: "))
b = int(input("Введите число B: "))
for i in range(a,b+1):
    if i == 10:
        break
    print(i, end = " ")
'''
#Задача от 5 до 15
'''
for i in range(5,16):
    print(i, end= " ")
i = 5
while i <= 15: # 15 включительно
    print(i, end= " ")
    i = i + 1 # Чтобы каждую итерацию на 1 был
'''
#Вывести четные числа от 1 до 20
'''
for i in range(1,21):
    if i % 2 == 0:
        print(i, end = " ")
'''
#Вывести четные числа от 1 до 20 (2)
'''
for i in range(1,21,2): #1-2 параметр - диапазон от-до | 3 параметр - шаг
    print(i, end = " ")
'''
#Вывести четные числа от 1 до 20 (3) while
'''
i = 1
while i <= 20:
    print(i, end = " ")
    i = i + 1
'''
#Найти сумму цифр от 1 до 25 1+2+3+4+5...+25=?
'''
s = 0 #Перменная в которую будем записывать сумму
for i in range(1,26):
    s = s + i
print("Сумма всех чисел от 1 до 25:", s, end = " ") 
'''
#Найти произведение четных цифр от 4 до 30 (циклом for и while)
#for
''' s = 1
for i in range(4,31):
    if i % 2 == 0:
        s = s * i
print("Произведение чётных чисел =",s)
'''
#while
''' s = 1
i = 4
while i <= 30:
    s = s * i
    i = i + 2
print ("Произведение чётных чисел =",s)
'''
#while (2)
''' i = 4
s = 1
while i <= 30:
    if i % 2 == 0:
        s = s * i
    i = i + 1
print ("Произведение чётных чисел =",s)
'''
#Вывести числа от 10 до 0
'''
for i in range(10,-1,-1):
    print(i, end = " ")
'''
#while
'''
i = 10
while i >= 1: #Или i > 0
    print (i, end = " ")
    i = i - 1
''' 















