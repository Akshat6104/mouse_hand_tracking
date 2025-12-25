--Hand Tracking & Virtual Mouse Control--

This project demonstrates real-time hand tracking and mouse control using a webcam.
It uses OpenCV and MediaPipe to detect hand landmarks and maps hand gestures to mouse movements.

--Project Files--

>hand_tracking.py
Detects and tracks hand landmarks in real time using the webcam.

>mouse_tracking.py
Uses hand landmark data to control mouse movement and actions.

--Requirements--

This project uses the following key libraries:
opencv-contrib-python
mediapipe-silicon
numpy
All dependencies are listed in requirements.txt

--IMPORTANT--
This project is tested on macOS (Apple Silicon).
It uses mediapipe-silicon, which may not work on Windows or Intel-based systems without modification.
