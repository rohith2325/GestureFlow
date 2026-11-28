import pyautogui

class MouseController:

    def __init__(self, smoothing=0.25):

        self.screen_width, self.screen_height = pyautogui.size()

        self.smoothing = smoothing

        self.previous_x = None
        self.previous_y = None

        self.left_button_pressed = False

        pyautogui.PAUSE = 0

        # Keep emergency failsafe enabled
        pyautogui.FAILSAFE = True

        print("GestureFlow Mouse Controller Initialized")

    def move_cursor(self, hand_landmarks):

        if hand_landmarks is None:
            return

        landmarks = hand_landmarks.landmark

        index_tip = landmarks[8]

        x = max(0.1, min(0.9, index_tip.x))
        y = max(0.1, min(0.9, index_tip.y))

        target_x = int(
            ((x - 0.1) / 0.8) * (self.screen_width - 10) + 5
        )

        target_y = int(
            ((y - 0.1) / 0.8) * (self.screen_height - 10) + 5
        )

        if self.previous_x is None:
            self.previous_x = target_x
            self.previous_y = target_y

        smooth_x = (
            self.previous_x +
            self.smoothing * (target_x - self.previous_x)
        )

        smooth_y = (
            self.previous_y +
            self.smoothing * (target_y - self.previous_y)
        )

        self.previous_x = smooth_x
        self.previous_y = smooth_y

        pyautogui.moveTo(
            int(smooth_x),
            int(smooth_y),
            duration=0
        )

    def press_left(self):

        if not self.left_button_pressed:

            pyautogui.mouseDown(button="left")
            self.left_button_pressed = True

    def release_left(self):

        if self.left_button_pressed:

            pyautogui.mouseUp(button="left")
            self.left_button_pressed = False

    def right_click(self):

        self.release_left()

        pyautogui.click(button="right")

    def double_click(self):
        self.release_left()
        pyautogui.doubleClick(interval=0.15)    

    def middle_click(self):
        self.release_left()
        pyautogui.click(button="middle")             

    def scroll(self, amount):
        pyautogui.scroll(amount)  

    def mute_toggle(self):
        pyautogui.press("volumemute")   

    def play_pause(self):
        pyautogui.press("playpause")

    def next_track(self):
        pyautogui.hotkey("shift", "n")
        print("Next Track")

    def previous_track(self):
        pyautogui.hotkey("shift", "p")
        print("Previous Track")
        
    def release_all(self):

        self.release_left()