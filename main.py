from rendervideo import PlayVideo
from renderimage import renderImage
import os
from getkeys import get_key

class Menu:
    def MenuOptions(path):
        files = os.listdir(path)
        current_index = 0

        def render(index):
            print("\033[2J\033[H", end="")
            print("Use Down and Up arrows to select the file\nAnd press enter to continue\n")
            for i, file in enumerate(files):
                if i == index:
                    print(f"<{file}>")
                else:
                    print(f" {file}")

        render(current_index)

        while True:
            key = get_key()  # get a NEW key every loop iteration

            if key == "down":
                current_index = (current_index + 1) % len(files)
                render(current_index)
            elif key == "up":
                current_index = (current_index - 1) % len(files)
                render(current_index)
            elif key == "enter":
                return files[current_index]

            
def BasicMenu():
    SelectedOption = input("Enter I to  render image and V to render video( I/V):  ")

    menu_ = Menu

        


    if SelectedOption.capitalize() == "I":
        file = menu_.MenuOptions("images")
            
        renderImage(file)
    else:
        if SelectedOption.capitalize() == "V":
            
            file = menu_.MenuOptions("videos")
            input("Before playing this video, be aware that this is just a simple viwer.\n So try adjust terminal's resolution, by pressing \n (CTRL  + SHIFT +  '+'), or (CTRL + '-'). A big resolution can cause slow framing issues.\n Press anything to continue   ")
            PlayVideo(file)


BasicMenu()


        
