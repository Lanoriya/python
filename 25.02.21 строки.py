#1 Удалить каждый 2 символ из строки
'''
a = "abcdef"
s = ""
for i in range(len(a)):
    if i % 2 == 0:
        s = s + a[i]
        print(a[i],end= "")
print()
print(s)
'''
#1.1 Модификация с собственным вводом
'''
a = "abcdef"
a = input("Введите строку: ")
s = ""
for i in range(len(a)):
    if i % 2 == 0:
        s = s + a[i]
        print(a[i],end= "")
print()
print(s)
'''
#2 Подсчитать количество вхождений букв "а" и "о"
'''
a = "aavbbaaabooweaaaaaaawewqsddooiooccd"
s = 0
for i in range(len(a)):
    if a[i] == "a" or a[i] == "o":
        s = s + 1

print("Количество букв а и о:",s)
'''
#3 Вывести первое слово из строки
'''
a = "Мир труд май выбирай"
for i in range(len(a)):
    if a[i] == " ":
        break
    else:
        print(a[i],end= "")
'''
#3.1 2 способ
'''
a = "Мир труд май выбирай"
d = a.split(" ")
print(d[0])
'''
#3.2 3 способ
'''
a = "Мир труд май выбирай"
print(a[:a.index(" ")])
'''
#4 Удалить введенный с клавиатуры символ из строки
'''
a = "abcc"
b = input("Введите символ: ")
a = a.replace(b,"")
print(a)
'''
#4.1 2 способ
'''
a = "abcc"
b = input("Введите символ: ")
for i in range(len(a)):
    if a[i] == b:
        continue
    print(a[i],end= "")
'''
#5 Проверить является ли слово палиндромом
'''
a = "sos"
b = a[::-1]
if a == b:
    print("Палиндром")
else:
    print("Не палиндром")
'''
#5.1 2 вариант (СЛОМАНО :((((( )
'''
a = "sos"
b = a[::-1]
f = len(a) - 1
s = ""
i = 0
while f >= 0:
    print(a[f])
    s = s + a[f]
    f = f - 1
print(s)

if a == s:
    print("Палиндром")
else:
    print("Не палиндром")
'''
#6 Заменить все "v" на "p"
'''
a = "vvvpppvvvpppwwwppp"
a = a.replace("v","p")
print(a)
'''
#6.1 2 способ хрен знает короче не работает
'''
a = "vvvpppvvvpppwwwppp"
s = ""
for i in range(len(a)):
    s = s + "v"
    if a[i] == "v":
        print("p",end= "")
    else:
        s = s + a[i]
        print(a[i],end= "")
print()
print(s)
'''
#7 Удалить повторяющиеся символы
'''
a = "aaabbbccccdddd"
s = ""
for i in a:
    if i in s:
        continue
    else:
        s = s + i
print(s)
'''
#8 Игра угадайте слово :\ (Забавно не может сделать игру) )
'''
a = "лом"
slov = "*"*len(a)
print(slov)
f = ['*','*','*']
while 1:
    b = input("Введите букву: ")
    if a.count(b) != 0: #count - нахождение
        slov = ""
        for i in range(len(a)):
            if i == a.index(b):
                f[a.index(b)] == b
    for i in f:
     print(i,end= "")
    print()
'''
