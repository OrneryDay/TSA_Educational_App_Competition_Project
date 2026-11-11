import mainMenu
import tkinter
from tkinter import Grid, Text, ttk
import saveSys




root = mainMenu.initRoot()
sideFrame = ttk.Frame(root, border=3, relief='ridge')
sideFrame.grid(column=0, row=0, sticky='w', rowspan=3)

testEntries = []
BUTTON_MAP ={
            0: ["Create New Card", lambda: testEntries.append(mainMenu.testEntry(testEntryButton, root).answer)],
            1: ["Card Mangement", lambda: menuButtons.clear() and menuButtons.append(None)],  #reviewSys.reviewCards(root)
            2: ["null", lambda: NotImplemented],
            3: ["Delete All Cards", lambda: saveSys.clearCards()],
            4: ["QUIT", lambda: root.quit()]
            }
BUTTON_MAP_REVIEWSYS={
            0: ["Reveal Answer", lambda: NotImplemented],
            1: BUTTON_MAP[1], #card management
            2: ["Previous card", lambda: NotImplemented],
            3: ["Next Card", lambda: NotImplemented],
            4: BUTTON_MAP[4] #quit
            }

 #creates the side menu and returns the keepNums's corresponding buttons
menuButtons = mainMenu.menu(BUTTON_MAP, sideFrame, [0])
#menuButtons = menu(BUTTON_MAP_REVIEWSYS, sideFrame, [0])
testEntryButton = menuButtons[0]
            
root.mainloop()
