# # task 1
# age = int(input("Введите ваш возраст: "))
# height = int(input("Введите ваш рост в сантиметрах: "))
# check = age > 13 and height  > 180
# print(f"Кататься {check}")

# # task 2
# children_count = int(input("Введите количество детей: "))
# name = input("Был ли Вова на аттракционе: ")
# check = children_count <= 200 and name == "не был"
# print(f"Зарплата {check}")

# # task 3
# pool = int(input("Введите объём бассейна: "))
# speed = int(input("Введите объём вытекаемых литров в секунду: "))
# nadya_speed = int(input("Сколько секунд Надя бежит до бассейна: "))
# time_pool = pool/speed
# check = nadya_speed < time_pool
# print(f"{check}")

# # task 4
# name = input("Ваше имя: ")
# surname = input("Ваша фамилия: ")
# if name == "Иван" and surname == "Иванов":
#     print("succes!")
# else:
#     print("no")

# # task 5
# name = input("Ваше имя: ")
# surname = input("Ваша фамилия: ")
# if "%" in name or "%" in surname:
#     print("запрещёный символ присутствует в имени или фамилии")
# else:
#     print("процедура прошла успешно")

# task 6
water = int(input("Введите литры воды: "))
floor = int(input("Введите этаж: "))
if (water == 5 and floor <= 53) or (water == 2 and floor <= 99) or (water == 1 and floor <= 100):
    print("Можно доставить воду")
else:
     print("Воду доставить нельзя")