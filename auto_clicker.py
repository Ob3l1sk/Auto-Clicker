# Version 0.1
# Future plans include a listener to toggle the clicker, and value execptions
import pyautogui
import keyboard

def main():
    end = False
    while end == False:
        moveToX = int(input("Enter the x cordinates: "))
        moveToY = int(input("Enter the y cordinates"))
        if moveToX == 0:
            print(pyautogui.position())
        elif moveToY == 0:
            print(pyautogui.position())
        elif moveToX > 0:
            if moveToY > 0:
                num_of_clicks = 0
                while num_of_clicks >= 0:
                    num_of_clicks = num_of_clicks =+ 1
                    secs_between_clicks = 0.001
                    pyautogui.click(x=moveToX, y=moveToY, clicks=num_of_clicks, interval= secs_between_clicks, button="left")
                    if keyboard.is_pressed("q"):
                        end = True
                        break
            else:
                print(pyautogui.position())
main()
