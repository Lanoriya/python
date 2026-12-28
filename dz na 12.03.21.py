#1 Написать функцию. Дана строка через параметр. Замерить все буквы «о» на буквы «а»
'''
def str1(st):
    s = ""
    for i in st:
        if i == "o":
            s = s + "a"
        else:
            s = s + i
    return s
print(str1("oooo aaa oo"))
'''
#2 Написать функцию. Дана строка через параметр. Подсчитать общее количество букв «b» и «f» и «c» в строке
'''
def fun3(strr):
    b = 0
    for i in range(len(strr)):
        if strr[i] == "b":
            b = b + 1
    return b
def fun2(strr):
    f = 0
    for i in range(len(strr)):
        if strr[i] == "f":
            f = f + 1
    return f
def fun1(strr):
    c = 0
    for i in range(len(strr)):
        if strr[i] == "c":
            c = c + 1
    return c
st = "aaabbbbfffccccc" 
b = fun3(st)
f = fun2(st)
c = fun1(st)
print("Количество b:",b) 
print("Количество f:",f)
print("Количество c:",c)
'''
#3 Написать функцию. Дана строка через параметр. Удалить последнее слово в строке
'''
def str1(st):
    s = st.split(" ")
    st = s[:-1]
    s = ' '.join(st)
    print(s)
str1("Добрый вечер господин Меркель")
'''




