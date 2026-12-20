import tkinter.ttk
import tkinter
#import init
#import mainMenu

class reviewSys:

    def __init__(self, root, reviewButtonMap):
        self.reviewFrame = tkinter.ttk.Frame(root, border=5, relief='ridge')
        self.reviewFrame.grid_columnconfigure(0, weight=1)
        self.reviewFrame.grid_rowconfigure(1, weight=1)
        self.reviewFrame.grid(column=1, row=0, sticky='nsew', rowspan=4, columnspan=10, padx=20)
        
        self.currentlyShowing = "contents"
        self.root = root
        from saveSysLib import loadCard
        try:
            self.cardContent = tkinter.ttk.Label(self.reviewFrame, justify='center', anchor='center', text=loadCard(0)["contents"])
        except KeyError:
            self.cardContent = tkinter.ttk.Label(self.reviewFrame, text="[ERROR]: no cards to review")


    def reviewCards(self, mainMenuButtons, reviewMenuButtons):
        #from init import mainMenuButtons, reviewMenuButtons
        
        reviewMenuButtons['frame'].grid(sticky='w', row=0, column=0)
        mainMenuButtons['frame'].grid_forget()
        
        from saveSysLib import loadCard
        try:
            cardName = tkinter.ttk.Label(
            self.reviewFrame,
            justify='center',
            anchor='center',
            text=loadCard(0)["name"],
            borderwidth=2,
            relief="solid",
            padding=5
            )
            cardName.grid(pady=10)
        except KeyError:
            return
        
        self.cardContent.grid(sticky='nsew', row=1)
        
    def swapCardContents(self):
        from saveSysLib import loadCard
        if self.currentlyShowing == "contents":
            self.cardContent.configure(justify='center', anchor='center', text=loadCard(0)["answer"])
        else:
            cardContent = tkinter.ttk.Label(self.reviewFrame, justify='center', anchor='center', text=loadCard(0)["contents"])
        self.cardContent.grid(sticky='nsew', row=1)