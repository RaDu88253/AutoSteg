import tkinter as tk
from tkinter import ttk
import os

def show_files(window):
    content = sorted(os.listdir())
    content_buttons = []
    file_explorer_background_colors = ["#D9D9D9", "#B9B9B9"]
    if os.getcwd() != '/':
        content = [".."] + content
    for index, element in enumerate(content):
        button = tk.Button(master=window, text=element, 
                        relief=tk.FLAT, anchor="w", padx=10, 
                        background=file_explorer_background_colors[index % 2],
                        command= lambda element=element:cd(element, window=window)
                        )
        content_buttons.append(button)
        button.pack(padx=10, fill="x")

def cd(path: str, window: tk.Frame)->None:
    if(os.path.isdir(path)):
        os.chdir(path)
        for button in window.winfo_children():
            button.destroy()
        show_files(window)

mainwin = tk.Tk()
mainwin.geometry("1200x800")

show_files(window=mainwin)

# content = os.listdir()
# content_buttons = [tk.Button(master=mainwin, text=element, relief=tk.FLAT, anchor="w") 
#                    for element in content]
# file_explorer_background_colors = ["#D9D9D9", "#B9B9B9"]
# for index, element in enumerate(content):
#     button = tk.Button(master=mainwin, text=element, 
#                        relief=tk.FLAT, anchor="w", padx=10, 
#                        background=file_explorer_background_colors[index % 2],
#                        command= lambda element=element:cd(element))
#     content_buttons.append(button)
#     button.pack(padx=10, fill="x")

# hexval = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'A', 'B', 'C', 'D', 'E', 'F']

# for i in range(13, 16):
#     for j in range(5, 13):
#         color = "#" + hexval[i%16] + hexval[j%16] + hexval[i%16] + hexval[j%16] + hexval[i%16] + hexval[j%16]
#         l = tk.Label(text=color, background=color, borderwidth=30)
#         l.pack()
mainwin.mainloop()

