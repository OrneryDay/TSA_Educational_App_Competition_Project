from tkinter import Text, ttk
import tkinter


def menu(mainMenuButtons: dict, reviewMenuButtons: dict):
    mainMenuButtons['frame'].grid()
    reviewMenuButtons['frame'].grid_forget()
    

class testEntry:
    """Handles the test entry stuff. Saves the contents AFTER deletion, I might want to change that later.
    Access these contents directly from the instance's 'contents' attribute."""

    root = None
    frame = None
    name = {}
    body = {}
    answer = {}
    sections = {}
    BUTTON_MAP = None
    BUTTON_MAP_REVIEWSYS = None

    def __init__(self, original, root, mainMenuButtons, reviewMenuButtons):
        """
        original:
            Accept button (main menu, first button)
        root:
            tkinter.root()
        """
        
        self.root = root
        self.frame = tkinter.Frame(root)
        self.name = {
            "label": tkinter.Label(self.frame, text="Enter your card name:"),
            "entry": Text(self.frame, height=1, wrap='word', width=25),
            "contents": str,
        }
        self.body = {
            "label": tkinter.Label(self.frame, height=2, text="Enter your card body:"),
            "entry": Text(self.frame, height=5, wrap='word', width=25, undo=True),
            "contents": str,
        }
        self.answer = {
            "label": tkinter.Label(self.frame, height=2, text="Enter your card answer:"),
            "entry": Text(self.frame, height=3, wrap='word', width=25, undo=True),
            "contents": str,
        }
        self.sections = {
            "name": self.name,
            "body": self.body,
            "answer": self.answer,
        }
        
        self.frame.grid(column=1, columnspan=2, row=0, rowspan=5, padx=5)
        
        self.sections["name"]["label"].grid(column = 0, row = 0)
        self.sections["name"]["entry"].grid(column = 0, row = 1)
        
        self.sections["body"]["label"].grid(column = 0, row = 2)
        self.sections["body"]["entry"].grid(column = 0, row = 3)
        
        self.sections["answer"]["label"].grid(column = 0, row = 4)
        self.sections["answer"]["entry"].grid(column = 0, row = 5)
        
        
        ttk.Button.configure(original, text="ACCEPT", command=lambda: self.testEntryEnd(original))
        self.mainMenuButtons = mainMenuButtons
        self.reviewMenuButtons = reviewMenuButtons
        menu(mainMenuButtons, reviewMenuButtons)

    def testEntryEnd(self, original):
        grabContents = lambda self: Text.get(self, "1.0", "end-1c")
        nameContents = (grabContents(self.sections["name"]["entry"])) 
        bodyContents = (grabContents(self.sections["body"]["entry"])) 
        answerContents = (grabContents(self.sections["answer"]["entry"])) 

        if nameContents != "" and bodyContents != "" and answerContents != "":
            #tried a for loop to destroy, just returned strings that I can't do anything with.
            #sue me. I can just obliterate the frame, anyway, now that I think about it.
            self.frame.destroy() # type: ignore
            
            tkinter.Button.configure(original, state='disabled', text="ACCEPTED")
            import saveSysLib
            saveSysLib.saveCard(nameContents, bodyContents, answerContents)
            #showinfo("NEW CARD", )
            tkinter.Button.configure(original, state='normal', text="Create New Card", command=lambda: testEntry(original, self.root, self.mainMenuButtons, self.reviewMenuButtons))
