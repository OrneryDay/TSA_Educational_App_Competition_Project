import tkinter
from tkinter import ttk

def initRoot(VERSION_INFO: dict, WINDOW_SIZE: dict):
    root = tkinter.Tk()
    root.title(f"Educational Software v{VERSION_INFO["VERSION"]} ({VERSION_INFO["VERSION_STAGE"]})")
    root.geometry(f"{WINDOW_SIZE["WIDTH"]}x{WINDOW_SIZE["LENGTH"]}+0+0")
    root.minsize(WINDOW_SIZE["MINWIDTH"], WINDOW_SIZE["MINLENGTH"])
    root.maxsize(WINDOW_SIZE["MAXWIDTH"], WINDOW_SIZE["MAXLENGTH"])
    
    mainGroup = "group1"
    # num-1 because typical index rules; 0 = 1
    root.columnconfigure(8-1,pad=15, uniform=mainGroup, weight=1, minsize=250)
    root.rowconfigure(16-1, pad=5, uniform=mainGroup, weight=2, minsize=20)
    
    return root

def deleteAllBut(parent, targets: list):
    """obsolete, dysfunctional"""
    for child in parent.winfo_children():
        if child in targets:
            continue
        else:
            deleteAllBut(child, targets)
            child.destroy()
            