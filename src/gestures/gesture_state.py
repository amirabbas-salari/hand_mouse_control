import time


class GestureState:


    def __init__(self):

        self.last_gesture = None

        self.last_action_time = 0

        self.cooldown = 0.5



    def can_execute(self, gesture):

        current_time = time.time()


        if gesture != self.last_gesture:

            self.last_gesture = gesture

            self.last_action_time = current_time

            return True



        if (
            current_time -
            self.last_action_time
            >
            self.cooldown
        ):

            self.last_action_time = current_time

            return True


        return False