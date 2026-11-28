import cv2

from hand_tracking import HandTracker
from gesture_recognition import GestureRecognizer


def main():

    camera = cv2.VideoCapture(0)

    tracker = HandTracker()
    recognizer = GestureRecognizer()

    print("GestureFlow Gesture Recognition Started!")
    print("Press ESC to exit.")

    while camera.isOpened():

        success, frame = camera.read()

        if not success:
            break

        frame = cv2.flip(frame, 1)

        tracker.detect_hands(frame)
        frame = tracker.draw_landmarks(frame)

        landmarks = tracker.get_hand_landmarks()

        gesture = recognizer.recognize_gesture(landmarks)

        cv2.putText(
            frame,
            "Gesture: " + gesture,
            (20, 45),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        cv2.imshow("GestureFlow - Gesture Recognition", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    tracker.close()
    camera.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()