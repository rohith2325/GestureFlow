GestureFlow

GestureFlow is a Python-based hand gesture control system that lets you control your laptop without using a physical mouse. It uses your laptop's webcam to detect hand movements and perform different actions based on the gestures you make.

I built this project to explore computer vision and find a different way to interact with a computer.

Features

- Move the mouse pointer using your index finger.
- Perform left click and drag using a thumb-index finger pinch.
- Double click, right click, and middle click using hand gestures.
- Scroll vertically using an open palm.
- Swipe left and right to control media playback.
- Play or pause media.
- Mute audio.
- Take screenshots using a hand gesture.
- Recognize a two-hand heart gesture.

Supported Gestures

| Gesture | Action |
|---|---|
| Index finger | Move cursor |
| Thumb + index pinch | Left click / Drag |
| Two fingers | Right click |
| Open palm | Scroll |
| Swipe right | Next YouTube video |
| Swipe left | Previous YouTube video |
| Middle finger | Play / Pause |
| Two-hand heart | Capture selfie |

Technologies Used

- Python – Main programming language.
- OpenCV – Captures and processes webcam frames.
- MediaPipe – Detects hand landmarks.
- PyAutoGUI – Performs mouse and keyboard actions.

Requirements

- Python 3.x
- A laptop or computer with a webcam.
- Windows operating system.
- Internet connection for installing the required libraries.

Installation

1. Clone this repository:
   
   git clone YOUR_GITHUB_REPOSITORY_URL

2. Open the project folder:
   
   cd GestureFlow

3. Create a virtual environment:
   
   python -m venv venv

4. Activate the virtual environment:
   
   venv\Scripts\activate

5. Install the required packages:
   
   pip install -r requirements.txt

Run the Project

Run the following command:

python mouse_test.py

Allow access to your webcam if prompted. Show your hand in front of the camera and use the supported gestures to control your laptop.

How It Works

GestureFlow captures live video through the webcam. MediaPipe detects the hand and identifies its landmarks. Python uses these landmarks to recognize gestures, and PyAutoGUI performs the corresponding computer actions.

Project Structure

The project contains the Python files responsible for hand tracking, gesture recognition, and mouse control.

Author

Rohith

Developed as a personal project to learn and work with Python, computer vision, and gesture recognition.