import cv2

def start_camera():

    camera = cv2.VideoCapture(0)

    if not camera.isOpened():
        print("Error: Unable to access webcam.")
        return

    print("GestureFlow: Webcam connected!")
    print("Press ESC to close the camera.")

    while True:
        success, frame = camera.read()

        if not success:
            print("Error: Unable to capture frame.")
            break

        # Mirror the webcam feed
        frame = cv2.flip(frame, 1)

        cv2.putText(
            frame,
            "GestureFlow - Camera Test",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        cv2.imshow("GestureFlow Webcam", frame)

        # Exit when ESC is pressed
        if cv2.waitKey(1) & 0xFF == 27:
            break

    camera.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    start_camera()