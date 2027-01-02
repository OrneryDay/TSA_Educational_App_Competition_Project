import tkinter.ttk
import tkinter
from typing import Literal
#import init
#import mainMenu


class reviewSys:

    def __init__(self, coreFrame):
        self.reviewFrame = tkinter.ttk.Frame(coreFrame, relief='raised', borderwidth=5, width=2)
        self.reviewFrame.grid(column=1, row=0, sticky='nsew', rowspan=3, columnspan=1, padx=20)
        
        #makes space horizontally
        self.spacer = tkinter.Label(self.reviewFrame, padx=150)
        self.spacer.grid()
        
        from saveSysLib import loadCard
        result = loadCard(0)
        if result != None:
            text = result["name"]
        else:
            print("[ERROR]: failed to load card, resorting to default")
            text="CARD"
        self.cardName = tkinter.ttk.Label(
        self.reviewFrame,
        justify='center',
        anchor='center',
        text=text,
        borderwidth=2,
        relief="solid",
        padding=5
        )
        self.cardName.grid(row=0)
        
        self.currentlyShowing = "contents"
        self.coreFrame = coreFrame
        
        self.currentCardID = 0
        from saveSysLib import loadCard
        if loadCard(0) != None:
            self.cardContent = tkinter.ttk.Label(self.reviewFrame, text=loadCard(0)["contents"], justify='center', anchor='center') # pyright: ignore[reportOptionalSubscript]
        else:
            self.cardContent = tkinter.ttk.Label(self.reviewFrame, text="[ERROR]: no cards to review")
        for child in coreFrame.winfo_children():
            child.grid_forget()


    def reviewCards(self, reviewMenuButtons):
        #from init import mainMenuButtons, reviewMenuButtons
        for child in self.coreFrame.winfo_children():
            child.grid_forget()
        
        reviewMenuButtons['frame'].grid(sticky='w', row=0, column=0, rowspan=3, columnspan=1)
        #tkinter.Button(self.coreFrame, text="lorem ipsum").grid(sticky='w', row=0, column=1, rowspan=3, columnspan=1)
        
        self.cardContent.grid(row=1, pady=15, padx=20)
        
        self.reviewFrame.grid(padx=10, row=0, column=3, columnspan=5, rowspan=4, sticky='n')
        
    def swapCardContents(self):
        from saveSysLib import loadCard
        if self.currentlyShowing == "contents":
            self.cardContent.configure(text=loadCard(self.currentCardID)["answer"])
            self.currentlyShowing = "answer"
        else:
            self.cardContent.configure(text=loadCard(self.currentCardID)["contents"])
            self.currentlyShowing = "contents"
        self.cardContent.grid(row=1, pady=15, padx=20)
    
    def swapCards(self, dir: Literal['forwards', 'backwards']):
        from saveSysLib import loadCard, cardCount
        if dir == 'forwards':
            self.currentCardID += 1
            if self.currentCardID > cardCount() - 1:
                self.currentCardID = 0
        else:
            if self.currentCardID < 0:
                self.currentCardID = cardCount()
            self.currentCardID -= 1
        
        try:
            text=loadCard(self.currentCardID)
            self.cardName.configure(text=text['name'])
            self.cardContent.configure(text=text['contents'])
        except:
            print("[ERROR]: failed to swap card")
        self.currentlyShowing = "contents"
        
    def currentCard(self):
        return self.currentCardID
    
    def deleteCard(self):
        from saveSysLib import deleteCard
        deleteCard(self.currentCardID)
        print(f"[log]: deleted card ID: {self.currentCardID}") #this isn't accurate, idc
        self.swapCards('forwards')