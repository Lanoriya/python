#1 Удалить из строки символы от 3 до 6
'''
a = "ggwplanaya"
a = a[:3]+a[6]
print(a)
'''
#2 Подсчитать количество символов «а» «c» «f»
'''
a = "aaawwwcccwwwfffffwww"
s = 0
d = 0
v = 0
for i in range(len(a)):
    if a[i] == 'a':
        s = s + 1
    if a[i] == 'c':
        d = d + 1
    if a[i] == 'f':
        v = v + 1
print("Количество a: ",s)
print("Количество c: ",d)
print("Количество f: ",v)
'''
#2.1 Либо
'''
a = "aaawwwcccwwwfffffwww"
print("Количество a: ",a.count("a"))
print("Количество c: ",a.count("c"))
print("Количество f: ",a.count("f"))
'''
#3 Вывести таблицу умножения.
'''
for i in range(1,10):
    for j in range(1,10):
        print(i * j, end= "\t") #\t Красивая таблица
    print()
'''
#4 Заменить в строке буквы «а» на «о»
'''
a = "aaaxxxaaa"
a = a.replace("a","o") #Буквы английские
print(a)
'''
#5 Удалить лишние пробелы
'''
a = "ооо  дааа       ааааа    ееееееее"
a = a.replace(" ","")
a = a.replace(""," ")
print(a)
'''