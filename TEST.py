import json
import os
from mainMenu import initRoot
import reviewSysLib
import tkinter

#root = eduApp.initRoot()
root = initRoot()
reviewSysLib.reviewCards(root)

root.mainloop()