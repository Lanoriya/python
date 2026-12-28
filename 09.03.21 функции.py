
#1 Функция для написания суммы двух чисел
'''
def fun(a=4,b=10): # Объявление функции
    c = a + b
    return c
'''
#2 Процедура нахождения суммы двух цифр и вывод на экран 
'''
def fun1(a,b):
    c = a + b
    print("Сумма =",c)
fun1(5,20)

print(fun(3,5))
print(fun())
'''
#3 Написать функцию произведения трех параметров
'''
def fun2 (a=1,b=2,c=3):
    d = a*b*c
    return d
print(fun2(5,2,3))
'''
#4 Написать функцию, вывести сообщение четное число или нет
'''
def chet(a):
    if a % 2 == 0:
        print("Чётное число")
    else:
        print("Нечётное число")
chet(663)
'''
#5 Написать функцию подсчитывающую количество букв 'о' в строке
'''
def fun3(strr):
    s = 0
    for i in range(len(strr)):
        if strr[i] == "о":
            s = s + 1
    return s
#st = input("Введите строку: ") #111
#st = "sdsdsd" # 333
#f = fun3(st) #111
#print("Количество о:",f) #111
print(fun3("Здарова Дружище, попей чаю да покушай")) #222
'''
#6 Написать функцию, найти сумму чисел от 0 до n (n - параметр)
'''
def summ (n):
    s = 0
    for i in range(n + 1):
        s = s + i
        return
def summ1(n):
    s = 0
    i = 0
    while i <= n:
        s = s + i
        i = i + 1
    return s

suma = summ(3)
print(suma)
'''
#7 Дана строка и удалить все пробелы
'''
def str1(st):
    # d    f   f  f f => dffff
    s = ""
    for i in st:
        if i == " ":
            continue
        s = s + i
    return s

print(str1("qw   q  ww ggg       g"))
'''
#7 2 вариант
'''
def str2(st):
    s = st.replace(" ","")
    return s

print(str2("qw   q  ww ggg       g"))
'''
#8 Написать функцию, вводиться фио через параметр. Получить фамилию и инициалы. Пример: Иванов Иван Иванович -> Иванов. И. И.
# Иванов И. И.
'''
def str3(st):
    s = st.split(" ")
    print(s)
    st1 = s[0] + " " + s[1][0]+ ". " + s[2][0] + "."
    print(st1)
str3("Иванов Иван Иванович")
'''
#9 Написать функцию, дана строка через параметр, заменить все пробелы на '*'
'''
def str4(st):
    s = ""
    for i in st:
        if i == " ":
            s = s + "*"
        else:
            s = s + i
    return s
print(str4("q   q   y"))
'''
#9 2 вариант
'''
def str4_1(n):
    s = n.replace(" ","*")
    return s
print(str4_1("#33   55 5  5"))
'''