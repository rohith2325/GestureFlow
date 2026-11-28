import math


class GestureRecognizer:

    def __init__(self, pinch_threshold=0.05):

        self.finger_tips = [8, 12, 16, 20]
        self.finger_pips = [6, 10, 14, 18]

        self.pinch_threshold = pinch_threshold

    def get_finger_states(self, hand_landmarks):

        if hand_landmarks is None:
            return None

        landmarks = hand_landmarks.landmark

        fingers = []

        for tip, pip in zip(self.finger_tips, self.finger_pips):

            if landmarks[tip].y < landmarks[pip].y:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers

    def is_left_pinch(self, hand_landmarks):

        landmarks = hand_landmarks.landmark

        thumb = landmarks[4]
        index = landmarks[8]

        distance = math.hypot(
            thumb.x - index.x,
            thumb.y - index.y
        )

        return distance < self.pinch_threshold

    def is_thumb_extended(self, hand_landmarks):

        landmarks = hand_landmarks.landmark

        thumb_tip = landmarks[4]
        thumb_ip = landmarks[3]
        thumb_mcp = landmarks[2]

        wrist = landmarks[0]

        tip_distance = math.hypot(
            thumb_tip.x - wrist.x,
            thumb_tip.y - wrist.y
        )

        ip_distance = math.hypot(
            thumb_ip.x - wrist.x,
            thumb_ip.y - wrist.y
        )

        mcp_distance = math.hypot(
            thumb_mcp.x - wrist.x,
            thumb_mcp.y - wrist.y
        )

        return (
            tip_distance > ip_distance * 1.10
            and tip_distance > mcp_distance * 1.35
        )


    def recognize_two_hand_gesture(self, hands):

        if len(hands) != 2:
            return None

        first = hands[0].landmark
        second = hands[1].landmark

        def distance(a, b):
            return math.hypot(a.x - b.x, a.y - b.y)

        # Two-hand heart detection
        index_distance = distance(first[8], second[8])
        thumb_distance = distance(first[4], second[4])

        index_y = (first[8].y + second[8].y) / 2
        thumb_y = (first[4].y + second[4].y) / 2

        index_x = (first[8].x + second[8].x) / 2
        thumb_x = (first[4].x + second[4].x) / 2

        vertical_gap = thumb_y - index_y
        horizontal_gap = abs(thumb_x - index_x)

        if (
            index_distance < 0.055
            and thumb_distance < 0.055
            and 0.06 < vertical_gap < 0.22
            and horizontal_gap < 0.05
        ):
            return "TWO HAND HEART"

        return None

    def recognize_gesture(self, hand_landmarks):

        if hand_landmarks is None:
            return "NO HAND"

        fingers = self.get_finger_states(hand_landmarks)

        index, middle, ring, pinky = fingers
    

        # Left click gesture
        if self.is_left_pinch(hand_landmarks):
            return "LEFT CLICK"

        landmarks = hand_landmarks.landmark

        # Open palm
        if fingers == [1, 1, 1, 1]:
            return "OPEN HAND"

        # Closed fist
        if fingers == [0, 0, 0, 0]:
            return "FIST"

        # Double click gesture
        if index == 1 and middle == 0 and ring == 1 and pinky == 0:
            return "DOUBLE CLICK"

        # Right click gesture
        if index == 1 and middle == 1 and ring == 0 and pinky == 0:
            return "TWO FINGERS"

        # Middle click gesture
        if index == 1 and middle == 1 and ring == 1 and pinky == 0:
            return "MIDDLE CLICK"

        # Cursor movement
        if index == 1 and middle == 0 and ring == 0 and pinky == 0:
            return "INDEX FINGER"      

        # Mute / Unmute gesture
        if fingers == [0, 0, 0, 1]:
            return "MUTE"

        # Play / Pause
        if fingers == [0, 1, 0, 0]:
            return "PLAY PAUSE"

        # Next track
        if fingers == [1, 1, 0, 1]:
            return "NEXT TRACK"

        return "UNKNOWN GESTURE"