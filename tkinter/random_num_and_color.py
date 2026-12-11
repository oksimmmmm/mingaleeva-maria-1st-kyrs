import tkinter as tk
import random as rd
color_backroand = [ "red", "white", "black", "blue", "green", "purple"]
# color_random = rd.choice(color_backroand)
# random_num = rd.randint(1, 200)

color_list = []
num_list = []
window = tk.Tk()
window.title("туту")
window.geometry("800x600") 
window.config(  background= "black")
label =tk.Label(window,text= rd.randint(1, 200) , foreground= "#241f4e", font= ("Arial", 26, 'bold'))

label.pack( padx= 20, pady=20)

# label_1 = tk.Label(window,background= "orange", foreground= "red", font= ("Arial", 26))
# label_1.pack( padx= 20, pady=20)

def buton_click():
    color_random = rd.choice(color_backroand)
    random_num = rd.randint(1, 200)
    print(random_num)
    num_list.append(random_num)
    print(color_random)
    color_list.append(color_random)
    window.config(background= color_random)
    label.config(text= random_num)
button = tk.Button(window, text= "Рандомайзер", command=buton_click , border= 20, font=("Arial", 26))
button.pack(pady= 20, padx= 60)

def buton_click_1():
    button_1.config(text= "цвета в терминале")
    print(f"цвета: {color_list}, числа :{num_list}")
button_1 = tk.Button(window, text= "нажать", command=buton_click_1, border= 20, front= ("Arial", 26) )
button_1.pack(pady= 20, padx= 60)

def buton_2():
    print("сброшено")
    num_list.clear()
    color_list.clear()
button_2 = tk.Button(window, text= "сброс", command=buton_2, border= 20, font=("Arial", 26))
button_2.pack(pady= 20, padx= 60) 

window.mainloop()


