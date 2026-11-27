import random
# num = random.randint(10,20)
# print(num)
# def cube():
#     dice = random.randint(1, 6)
#     print(dice)

# cube()

# prodict = ["ручки","арбуз","ластик","конфеты","сыр","чипсы","спрайт","мята", "и еще что то там"]
# while True:
#     num = int(input("введите число"))
#     if num == 1:
#         name = input("введите название товара:")
#         prodict.append(name)
#     elif num == 2:
#         print(random.choice(prodict))
#         print(f" всего товаров было: {len(prodict)}")
#         break


# many_1 = ["орёл","решка"]
# num = random.randint(1,2)

# def many():
#     if num == 1:
#         print(many_1[0])
#     elif num == 2:
#         print(many_1[1])
# many()

import random

def dise():
    cube_2 = random.randint(1,20)
    print(cube_2)
    cube_1 = random.randint(1,20)
    print(cube_1)
    total = cube_1 + cube_2
    if cube_2 == 20 and cube_1 == 20:
        print("кретический успех!дракон повержен!")
        return
    elif cube_2 == 1 and cube_1 == 1:
        print("кретический провал! вы падаете в ловушку!")
        return
    elif total == 40 or total == 3:
        print("легендарный бросок")
    text_1 = input("сыграть?")
    if text_1 == "да":
        return dise()
    else:
        print("игра окончена")
dise()

