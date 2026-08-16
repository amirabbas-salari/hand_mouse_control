import cv2
import pyautogui


from src.camera.camera import Camera
from src.hand_tracking.detector import HandDetector
from src.gestures.gesture_detector import GestureDetector
from src.gestures.gesture_types import Gesture
from src.mouse.controller import MouseController
from src.gestures.gesture_state import GestureState


from config.settings import (
    MODEL_PATH,
    CAMERA_INDEX
)


gesture_state = GestureState()


# -------------------------
# Screen
# -------------------------

screen_w, screen_h = pyautogui.size()



# -------------------------
# Objects
# -------------------------

camera = Camera(
    CAMERA_INDEX
)


hand_detector = HandDetector(
    MODEL_PATH
)


gesture_detector = GestureDetector()


mouse = MouseController()



previous_x = 0
previous_y = 0


smooth = 0.25



# -------------------------
# Main Loop
# -------------------------

while True:


    frame = camera.read()


    if frame is None:

        break



    h,w,_ = frame.shape



    landmarks = hand_detector.detect(
        frame
    )



    if landmarks:



        gesture = gesture_detector.detect(
            landmarks,
            w,
            h
        )
        
        
        cv2.putText(
            frame,
            gesture.name,
            (30,50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,255,0),
            2
        )



        # --------------------
        # Move Mouse
        # --------------------

        if gesture == Gesture.MOVE:


            point = landmarks[8]


            x = int(
                point.x * w
            )

            y = int(
                point.y * h
            )



            screen_x = int(
                point.x
                *
                screen_w
            )


            screen_y = int(
                point.y
                *
                screen_h
            )



            # smoothing

            previous_x = int(
                previous_x
                +
                (
                    screen_x
                    -
                    previous_x
                )
                *
                smooth
            )


            previous_y = int(
                previous_y
                +
                (
                    screen_y
                    -
                    previous_y
                )
                *
                smooth
            )


            mouse.move(
                previous_x,
                previous_y
            )



        # --------------------
        # Left Click
        # --------------------

        elif gesture == Gesture.LEFT_CLICK:


            if gesture_state.can_execute(
                gesture
            ):

                mouse.left_click()


            cv2.putText(
                frame,
                "LEFT CLICK",
                (50,50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,0),
                2
            )



        # --------------------
        # Right Click
        # --------------------

        elif gesture == Gesture.RIGHT_CLICK:


            if gesture_state.can_execute(
                gesture
            ):

                mouse.right_click()


            cv2.putText(
                frame,
                "RIGHT CLICK",
                (50,50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (255,0,0),
                2
            )



        # --------------------
        # Scroll
        # --------------------

        elif gesture == Gesture.SCROLL_UP:


            mouse.scroll(3)



        elif gesture == Gesture.SCROLL_DOWN:


            mouse.scroll(-3)



    cv2.imshow(
        "AI Hand Mouse",
        frame
    )


    key = cv2.waitKey(1)


    if key == 27 or key == ord('q'):

        break



camera.release()

hand_detector.close()

cv2.destroyAllWindows()