from tkinter.ttk import Frame, Label
import tkinter
#from eduApp import menu, BUTTON_MAP
def reviewCards(root):
    #start fresh
    for x in root.winfo_children():
        x.destroy()
    cardReview = Frame(
        root, border=2,
        borderwidth=4,
        height=3,
        relief='flat',
        width=2
        ).grid(
        column=1,
        columnspan=2,
        row=1,
        rowspan=3
        )
    #tkinter.Button(root, anchor='nw', command= lambda: menu(BUTTON_MAP, root, [0]), text="return to menu")