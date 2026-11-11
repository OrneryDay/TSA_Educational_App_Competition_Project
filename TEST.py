import orjson
import json
import os
from mainMenu import initRoot
import reviewSys
import tkinter

#root = eduApp.initRoot()
root = initRoot()
reviewSys.reviewCards(root)

root.mainloop()