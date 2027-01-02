import tkinter
from tkinter import Grid, Text, ttk
import mainLib, mainMenu, saveSysLib, reviewSysLib
import typing

"""
Made by Trent Struve
For the 2026-27 TSA software development competition
Wish me luck!
V1.1
Inspired by Anki
Generative AI was used solely in an advisal capacity
"""

VERSION_INFO = {
    "VERSION":"1.1",
    "VERSION_STAGE":"beta"
}


WIDTH = 750
LENGTH = 520
WINDOW_SIZE = {
    "WIDTH":WIDTH,
    "LENGTH":LENGTH,
    "MINWIDTH":750,
    "MINLENGTH":520,
    "MAXWIDTH":int(WIDTH*1.5),
    "MAXLENGTH":int(LENGTH*1.5)
}

root = mainLib.initRoot(VERSION_INFO, WINDOW_SIZE)
#sideFrame = ttk.Frame(root, border=3, relief='ridge')
#sideFrame.grid(column=0, row=0, sticky='w', rowspan=3)

testButton = tkinter.Button(root, text="I em buton")
testButton.grid(row=0)

coreFrame = tkinter.Frame(root, borderwidth=3, relief='flat')
coreFrame.grid(row=1)

def listChildren(coreFrame):
    returnList = []
    for x in coreFrame.winfo_children():
        returnList.append(x)
        returnList.append(listChildren(x))
    return returnList

from mainMenu import testEntry
BUTTON_MAP ={
            1: ["Create New Card", lambda: testEntry(mainMenuButtons["Create New Card"],
                coreFrame, mainMenuButtons, reviewMenuButtons)],
            2: ["Card Mangement", lambda: reviewSystem.reviewCards(reviewMenuButtons)],  #reviewSys.reviewCards(coreFrame)
            3: ["listChildren", lambda: print(listChildren(coreFrame))],
            4: ["Delete All Cards", lambda: saveSysLib.clearCards()],
            5: ["QUIT", lambda: coreFrame.quit()]
            }
BUTTON_MAP_REVIEWSYS ={
            1: ["Reveal Answer", lambda: reviewSystem.swapCardContents()],
            2: ["Main Menu", lambda: mainMenu.menu(mainMenuButtons, coreFrame)], #card management
            3: ["Previous Card", lambda: reviewSysLib.reviewSys.swapCards(reviewSystem, 'backwards')],
            4: ["Next Card", lambda: reviewSysLib.reviewSys.swapCards(reviewSystem, 'forwards')],
            5: ["Delete card", lambda: reviewSystem.deleteCard()],
            6: BUTTON_MAP[4] #quit
            }

@typing.no_type_check  #A "class decorator", just affects the function below and ignores unbound variable errors
def createMenus(buttonMap: dict):
    returnDict = dict()
    mainFrame = ttk.Frame(coreFrame, border=3, relief='ridge')

    for x in coreFrame.winfo_children():
        x.grid_forget()
    
    #these arrays must all be the same length.
    for index in range(len(buttonMap)):#for [every option]
        index += 1
        #creates a column of buttons along the left hand side
        button = ttk.Button  (mainFrame,
                    text=buttonMap[index][0], #0 for the name
                    padding=25,
                    command=lambda entry=index: buttonMap[entry][1]() #1 for the command and arguments
        )
        returnDict[buttonMap[index][0]] = button #return dictionary's new entry = newly created button
        button.grid(column=0, row=index, sticky='ew')
    for widget in mainFrame.winfo_children():
        widget.grid(padx=2, pady=5)
    #return parent.winfo_children()
    mainFrame.grid_forget()
    returnDict['frame'] = mainFrame
    return returnDict
    
mainMenuButtons = createMenus(BUTTON_MAP)
reviewMenuButtons = createMenus(BUTTON_MAP_REVIEWSYS)
#reviewMenuButtons["frame"].grid()

reviewSystem = reviewSysLib.reviewSys(coreFrame)

mainMenuButtons['frame'].grid(columnspan = 2, rowspan = 5)


root.mainloop()