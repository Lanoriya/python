#1 Создать файл 1.txt | Записать файл ФИО. Сохранить. | Считать из файл ФИО и вывести на экран.
'''
ggwpLanaya = open("1.txt", "w+")
ggwpLanaya.write("Шастин Андрей Александрович")
ggwpLanaya.close()
ggwpLanaya = open("1.txt")
ggwpLanaya1 = ggwpLanaya.read()
print(ggwpLanaya1)
'''