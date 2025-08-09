# task 1
text = input("Введите текст: ")
if len(text) <= 140:
    print(text)
else:
    print(text[0:140])