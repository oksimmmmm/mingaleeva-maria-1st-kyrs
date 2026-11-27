import random

def select():
    total = 0
    random_num = random.randint(10,99)
    while True:
        num = int(input("введите число от 10 до 99:"))
        if num < 99 and num > 10:
            if num < random_num:
                print("ТЕПЛЕЕ")
                total += 1
            elif num > random_num:
                print("ХОЛОДНЕЕ")
                total += 1
            elif num == random_num:
                print(f"число отгадано! за {total} попытку")
                text_1 = input("сыграть? (да/нет):")
                if text_1 == "да":
                    return select()
                else:
                    print("игра окончена")
                    break
        else:
            print("введено не то число!")
select()    
