import cv2
import mediapipe as mp
import pyautogui
import math
import time

# Screen size
screen_w, screen_h = pyautogui.size()

#smoothenig variables
smoothening = 8   # higher = smoother (try 5–10)
prev_x, prev_y = 0, 0

pyautogui.FAILSAFE = False  # prevents accidental corner crash

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

pinch_threshold = 40     # distance in pixels
is_dragging = False
pinch_start_time = None
CLICK_TIME = 0.2         # seconds

while True:
    success, img = cap.read()
    if not success:
        break

    img = cv2.flip(img, 1)
    h, w, _ = img.shape

    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    if results.multi_hand_landmarks:
        hand = results.multi_hand_landmarks[0]

        # Index finger tip (8)
        ix = int(hand.landmark[8].x * w)
        iy = int(hand.landmark[8].y * h)

        # Thumb tip (4)
        tx = int(hand.landmark[4].x * w)
        ty = int(hand.landmark[4].y * h)

        # Move mouse with index finger
        screen_x = int(hand.landmark[8].x * screen_w)
        screen_y = int(hand.landmark[8].y * screen_h)
        curr_x = prev_x + (screen_x - prev_x) / smoothening
        curr_y = prev_y + (screen_y - prev_y) / smoothening

        pyautogui.moveTo(curr_x, curr_y)

        prev_x, prev_y = curr_x, curr_y


        # Distance between thumb & index
        distance = math.hypot(ix - tx, iy - ty)

        # Pinch detection
        if distance < pinch_threshold:
            if pinch_start_time is None:
                pinch_start_time = time.time()

            elif time.time() - pinch_start_time > CLICK_TIME and not is_dragging:
                pyautogui.mouseDown()
                is_dragging = True

        else:
            if pinch_start_time is not None:
                if not is_dragging:
                    pyautogui.click()
                else:
                    pyautogui.mouseUp()
                    is_dragging = False

            pinch_start_time = None

        # Draw visuals
        mp_draw.draw_landmarks(img, hand, mp_hands.HAND_CONNECTIONS)
        cv2.circle(img, (ix, iy), 8, (0, 255, 0), -1)
        cv2.circle(img, (tx, ty), 8, (0, 0, 255), -1)

        cv2.line(img, (ix, iy), (tx, ty), (255, 0, 0), 2)

    cv2.imshow("Hand Mouse Control", img)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
