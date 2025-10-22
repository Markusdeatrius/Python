import tkinter as tk

txt = 40

def biggerTxt():
    global txt
    txt += 5
    label.config(font=("Arial", txt, "bold"))

def smallerTxt():
    global txt
    txt -= 5
    label.config(font=("Arial", txt, "bold"))

def clicked():
    label.config(text= "btn was clicked")

click = True

def click_me():
    global click
    if click:
        click = False
        frame.pack_forget()
        frame2.pack(fill="both", expand=1)
    else:
        click = True
        frame2.pack_forget()
        frame.pack(fill="both", expand=1)



window = tk.Tk()
window.title("My first GUI")
window.geometry("400x200")

frame = tk.Frame(window)
frame.pack(fill="both", expand=True)

frame2 = tk.Frame(window)
frame2.pack(fill="both", expand=True)

# Přidání textu (label)
label = tk.Label(frame, text="Frame", font=("Arial", txt, "bold"))
label.pack(pady=20, padx=20, expand=True)

label = tk.Label(frame2, text="Frame2", font=("Arial", txt, "bold"))
label.pack(pady=20, padx=20, expand=True)

# Přidání tlačítka
button = tk.Button(window, text="Bigger", command=biggerTxt)
button.pack()

button = tk.Button(window, text="Smaller", command=smallerTxt)
button.pack()

button = tk.Button(window, text="Bigger", command=click_me)
button.pack()



list_box = tk.Listbox(window, font=("Arial", txt, "bold"))
list_box.pack(pady=20, padx=20, fill="x")
list_box.insert(0, "Item 1")
list_box.insert(1, "Item 2")
list_box.insert(2, "Item 3")
list_box.insert(3, "Item 4")
list_box.insert(4, "Item 5")

def item_select(event):
    index = list_box.curselection()[0]
    print(index)

list_box.bind("<<ListboxSelect>>", item_select)

window.mainloop()
