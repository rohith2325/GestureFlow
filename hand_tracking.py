import cv2
import mediapipe as mp


class HandTracker:

    def __init__(self, max_hands=2, detection_confidence=0.7,
                 tracking_confidence=0.7):

        self.mp_hands = mp.solutions.hands
        self.mp_draw = mp.solutions.drawing_utils

        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=max_hands,
            min_detection_confidence=detection_confidence,
            min_tracking_confidence=tracking_confidence
        )

        self.results = None

    def detect_hands(self, frame):

        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        self.results = self.hands.process(rgb_frame)

        return self.results

    def draw_landmarks(self, frame):

        if self.results and self.results.multi_hand_landmarks:

            for hand_landmarks in self.results.multi_hand_landmarks:

                self.mp_draw.draw_landmarks(
                    frame,
                    hand_landmarks,
                    self.mp_hands.HAND_CONNECTIONS
                )

        return frame

    def get_hand_landmarks(self):

        if self.results and self.results.multi_hand_landmarks:

            return self.results.multi_hand_landmarks[0]

        return None

    def get_all_hand_landmarks(self):

        if self.results and self.results.multi_hand_landmarks:
            return self.results.multi_hand_landmarks

        return []    

    def close(self):
        self.hands.close()


def main():

    camera = cv2.VideoCapture(0)

    tracker = HandTracker()

    print("GestureFlow AI Hand Tracking Started!")
    print("Press ESC to exit.")

    while camera.isOpened():

        success, frame = camera.read()

        if not success:
            break

        frame = cv2.flip(frame, 1)

        tracker.detect_hands(frame)

        frame = tracker.draw_landmarks(frame)

        landmarks = tracker.get_hand_landmarks()

        if landmarks:

            cv2.putText(
                frame,
                "Hand Detected",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

        else:

            cv2.putText(
                frame,
                "No Hand Detected",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 0, 255),
                2
            )

        cv2.imshow("GestureFlow - AI Hand Tracking", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    tracker.close()
    camera.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()