import cv2
from datetime import datetime
from pathlib import Path

from hand_tracking import HandTracker
from gesture_recognition import GestureRecognizer
from mouse_controller import MouseController


def main():

    selfie_folder = Path(__file__).resolve().parent / "selfies"
    selfie_folder.mkdir(parents=True, exist_ok=True)

    camera = cv2.VideoCapture(0)

    tracker = HandTracker()
    recognizer = GestureRecognizer()
    mouse = MouseController(smoothing=0.25)

    previous_gesture = "NO HAND"

    heart_frames = 0
    selfie_taken = False

    scroll_anchor_y = None
    scroll_direction = 0

    scroll_speed = 20
    scroll_trigger_distance = 0.025

    swipe_anchor_x = None
    swipe_cooldown = 0
    swipe_threshold = 0.06

    print("GestureFlow Mouse Control Started!")
    print("Index finger: Move cursor")
    print("Thumb + index pinch: Left click / Drag")
    print("Two fingers: Right click")
    print("Open palm: Scroll and swipe for media controls")
    print("Middle finger: Play / Pause")
    print("Press ESC to exit.")

    try:

        while camera.isOpened():

            success, frame = camera.read()

            if not success:
                break

            frame = cv2.flip(frame, 1)

            tracker.detect_hands(frame)
            frame = tracker.draw_landmarks(frame)

            landmarks = tracker.get_hand_landmarks()
            all_hands = tracker.get_all_hand_landmarks()

            two_hand_gesture = recognizer.recognize_two_hand_gesture(all_hands)

            if len(all_hands) == 2:
                if two_hand_gesture:
                    gesture = two_hand_gesture
                else:
                    gesture = "UNKNOWN GESTURE"
            else:
                gesture = recognizer.recognize_gesture(landmarks)

            if gesture == "TWO HAND HEART":

                heart_frames += 1

                if heart_frames >= 12 and not selfie_taken:

                    filename = (
                        f"GestureFlow_Selfie_"
                        f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
                    )

                    filepath = selfie_folder / filename

                    if cv2.imwrite(str(filepath), frame):
                        print("Selfie captured:", filepath)
                        selfie_taken = True

            else:
                heart_frames = 0
                selfie_taken = False

            if landmarks:

                # Horizontal swipe controls
                if gesture == "OPEN HAND":

                    palm_x = landmarks.landmark[9].x

                    if swipe_anchor_x is None:
                        swipe_anchor_x = palm_x

                    if swipe_cooldown > 0:
                        swipe_cooldown -= 1

                        if swipe_cooldown == 0:
                            swipe_anchor_x = palm_x

                    else:
                        movement_x = palm_x - swipe_anchor_x

                        if movement_x > swipe_threshold:
                            mouse.previous_track()
                            print("Swipe Left - Previous Track")

                            swipe_anchor_x = palm_x
                            swipe_cooldown = 20

                        elif movement_x < -swipe_threshold:
                            mouse.next_track()
                            print("Swipe Right - Next Track")

                            swipe_anchor_x = palm_x
                            swipe_cooldown = 20

                else:
                    swipe_anchor_x = None
                    swipe_cooldown = 0

                # Move cursor
                if gesture in ("INDEX FINGER", "LEFT CLICK"):
                    mouse.move_cursor(landmarks)

                if gesture == "LEFT CLICK":
                    mouse.press_left()
                else:
                    mouse.release_left()

                # Right click
                if gesture == "TWO FINGERS" and previous_gesture != "TWO FINGERS":
                    mouse.right_click()

                # Double click
                if gesture == "DOUBLE CLICK" and previous_gesture != "DOUBLE CLICK":
                    mouse.double_click()

                # Middle click
                if gesture == "MIDDLE CLICK" and previous_gesture != "MIDDLE CLICK":
                    mouse.middle_click()

                # Mute
                if gesture == "MUTE" and previous_gesture != "MUTE":
                    mouse.mute_toggle()

                # Play / Pause
                if gesture == "PLAY PAUSE" and previous_gesture != "PLAY PAUSE":
                    mouse.play_pause()

                # Continuous scrolling
                if gesture == "OPEN HAND":

                    palm_y = landmarks.landmark[9].y

                    if scroll_anchor_y is None:
                        scroll_anchor_y = palm_y

                    if scroll_direction == 0:

                        movement_y = scroll_anchor_y - palm_y

                        if movement_y > scroll_trigger_distance:
                            scroll_direction = 1

                        elif movement_y < -scroll_trigger_distance:
                            scroll_direction = -1

                    if scroll_direction != 0:
                        mouse.scroll(scroll_direction * scroll_speed)

                else:
                    scroll_direction = 0
                    scroll_anchor_y = None

            else:

                mouse.release_all()

                scroll_direction = 0
                scroll_anchor_y = None

                swipe_anchor_x = None
                swipe_cooldown = 0

            # Display current gesture and action

            if gesture == "TWO HAND HEART":
                status = "LOVE HEART"

            elif gesture == "OPEN HAND":

                if scroll_direction == 1:
                    status = "SCROLLING UP"

                elif scroll_direction == -1:
                    status = "SCROLLING DOWN"

                else:
                    status = "READY TO SCROLL / SWIPE"

            elif gesture == "FIST":
                status = "SCROLL STOPPED"

            elif gesture == "LEFT CLICK":
                status = "LEFT CLICK / DRAG"

            elif gesture == "TWO FINGERS":
                status = "RIGHT CLICK"

            elif gesture == "INDEX FINGER":
                status = "CURSOR MOVING"

            elif gesture == "MIDDLE CLICK":
                status = "MIDDLE CLICK"

            elif gesture == "MUTE":
                status = "MUTE / UNMUTE"

            elif gesture == "PLAY PAUSE":
                status = "PLAY / PAUSE"

            else:
                status = "Gesture: " + gesture

            cv2.putText(
                frame,
                status,
                (20, 45),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            cv2.imshow("GestureFlow - Mouse Controller", frame)

            previous_gesture = gesture

            if cv2.waitKey(1) & 0xFF == 27:
                break

    finally:

        mouse.release_all()

        tracker.close()
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()