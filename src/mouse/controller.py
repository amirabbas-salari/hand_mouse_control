import pyautogui


class MouseController:


    def __init__(self):

        pyautogui.PAUSE = 0.01



    def move(
            self,
            x,
            y
    ):

        pyautogui.moveTo(
            x,
            y
        )



    def left_click(self):

        pyautogui.click()



    def right_click(self):

        pyautogui.rightClick()



    def scroll(
            self,
            value
    ):

        pyautogui.scroll(
            value
        )