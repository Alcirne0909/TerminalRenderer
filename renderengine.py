widgt = 200
height = 200   
import random
from PIL import Image
import os
import numpy as np


class renderer:

    def __init__(self):
        self.image = Image.open("images/images.png").convert("RGB")
        
        self.height = 200
        self.widgt = 200
        self.resizeToTerminalSize()

        self.typeOfPixel = "▀"
        
        if os.name == "nt":
            os.system("") 
        pass

    def renderImage(self):
        self.resizeToTerminalSize()
        self.DrawScreen()
    
    def PlayFrame(self,NewImagergb):
        self.image = Image.fromarray(NewImagergb)

        self.renderImage()

    def resizeToTerminalSize(self):
        self.term_size = os.get_terminal_size()
        self.widgt = self.term_size.columns
        self.height = self.term_size.lines - 1
        self.image = self.image.resize((self.widgt, self.height * 2), Image.BILINEAR)
        self.arr = np.asarray(self.image)


    def GetColorString(self,r,g,b):
            return f"\033[38;2;{r};{g};{b}m"

    def GetBgColorString(self,r, g, b):
        return f"\033[48;2;{r};{g};{b}m"      # background (bottom pixel)



    def DrawPixel(self,x,y):

        r,g,b = self.arr[y,x]
        r1,g1,b1 = self.arr[y + 1,x]
        baseColorString = self.GetColorString(r,g,b)
        bgColorString = self.GetBgColorString(r1,g1,b1)
        return f"{baseColorString}{bgColorString}{self.typeOfPixel}\033[0m"
        #return f"{self.getPixelColor(x,y)}{self.GetBgPixel(x,y)}{self.typeOfPixel}\033[0m"
        

    def DrawScreen(self):
        print("\033[H", end="")
        
        OUTPUT = ""
        lines=[]
        for y in range(0,self.height *2,2):
            finaLine = ""
            row = []
            for x in range(self.widgt):
                pixel =  self.DrawPixel(x,y)
                row.append(pixel)
                #finaLine = finaLine + pixel
            #finaLine = finaLin
            lines.append("".join(row))
            #OUTPUT = OUTPUT + finaLine + "\n"
        print("\033[H" + "\n".join(lines))
            #print(finaLine, flush=True)
        #print(OUTPUT)


    #rint(
    #    "\033[38;2;255;0;0m"   # foreground = red
    # "\033[48;2;0;0;255m"   # background = blue
    #  "▀"
    #    "\033[0m"              # reset
    #)

