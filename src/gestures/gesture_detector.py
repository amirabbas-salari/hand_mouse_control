from src.gestures.gesture_types import Gesture
from src.utils.math_utils import distance



class GestureDetector:


    def __init__(self):

        self.last_y = None



    def fingers_state(
            self,
            landmarks
    ):


        index = (
            landmarks[8].y
            <
            landmarks[6].y
        )


        middle = (
            landmarks[12].y
            <
            landmarks[10].y
        )


        ring = (
            landmarks[16].y
            <
            landmarks[14].y
        )


        pinky = (
            landmarks[20].y
            <
            landmarks[18].y
        )


        return (
            index,
            middle,
            ring,
            pinky
        )



    def detect(
            self,
            landmarks,
            width,
            height
    ):


        index,middle,ring,pinky = self.fingers_state(
            landmarks
        )


        thumb = landmarks[4]

        index_tip = landmarks[8]

        middle_tip = landmarks[12]



        # ---------------------
        # Left click
        # Thumb + Index
        # ---------------------

        if distance(
            thumb,
            index_tip,
            width,
            height
        ) < 35:

            return Gesture.LEFT_CLICK



        # ---------------------
        # Right click
        # Thumb + Middle
        # ---------------------

        if distance(
            thumb,
            middle_tip,
            width,
            height
        ) < 40:

            return Gesture.RIGHT_CLICK



        # ---------------------
        # Move mouse
        # فقط اشاره
        # ---------------------

        if (
            index
            and not middle
            and not ring
            and not pinky
        ):

            return Gesture.MOVE



        # ---------------------
        # Scroll
        # دو انگشت
        # ---------------------

        if index and middle:


            current_y = index_tip.y


            if self.last_y:

                diff = (
                    current_y
                    -
                    self.last_y
                )


                self.last_y = current_y


                if diff < -0.03:

                    return Gesture.SCROLL_UP


                if diff > 0.03:

                    return Gesture.SCROLL_DOWN


            self.last_y=current_y



        return Gesture.NONE