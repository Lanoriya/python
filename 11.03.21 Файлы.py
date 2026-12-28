#1 Чтение и запись файла
'''
f = open("123.txt")
d = f.read().split("\n")
for i in range(len(d)):
    if d[i] == "Give":
        d.pop(i) #pop удалить
        d.insert(i,"NeverMore") #insert Вставить
f.close()
f = open("123.txt","w")
for i in d:
    f.write(i+"\n")
f.close()
print(d)
'''
#2 Сколько раз запускалась программа
'''
f = open('321.txt')
s = f.read()
print(s)
g = int(s) + 1
f.close()
f = open("123.txt","w")
f.write(str(g))
f.close()
'''
#3 Запись в файл
f = open("123.txt","a")
f.write("Hello World")
f.close