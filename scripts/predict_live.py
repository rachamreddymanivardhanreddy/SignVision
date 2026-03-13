import cv2
import mediapipe as mp
import pickle
import time

# Load trained model
model = pickle.load(open("models/gesture_model.pkl", "rb"))

# MediaPipe setup
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# Start camera
cap = cv2.VideoCapture(0)

live_gesture = "-"
confirmed_gesture = "-"
last_gesture = "-"
start_time = 0
hand_detected = False

print("Press ESC to close the camera")

while True:

    ret, frame = cap.read()
    if not ret:
        break

    # Mirror image
    frame = cv2.flip(frame, 1)

    # Convert to RGB
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    result = hands.process(rgb)

    if result.multi_hand_landmarks:

        hand_detected = True

        for hand in result.multi_hand_landmarks:

            landmarks = []

            for lm in hand.landmark:
                landmarks.append(lm.x)
                landmarks.append(lm.y)

            # Predict gesture
            prediction = model.predict([landmarks])
            live_gesture = prediction[0]

            # Start timer if gesture changes
            if live_gesture != last_gesture:
                start_time = time.time()
                last_gesture = live_gesture

            # Confirm gesture after 0.5 seconds
            if time.time() - start_time > 0.5:
                confirmed_gesture = live_gesture

            # Draw hand landmarks
            mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

    else:
        live_gesture = "-"
        hand_detected = False

    # LIVE gesture text
    cv2.putText(
        frame,
        f"LIVE: {live_gesture}",
        (10, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    # CONFIRMED gesture text
    cv2.putText(
        frame,
        f"CONFIRMED: {confirmed_gesture}",
        (10, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 0, 255),
        2
    )

    # HAND STATUS
    if hand_detected:
        cv2.putText(
            frame,
            "HAND DETECTED",
            (10, 120),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )
    else:
        cv2.putText(
            frame,
            "NO HAND",
            (10, 120),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            2
        )

    # Show camera
    cv2.imshow("Gesture Recognition", frame)

    key = cv2.waitKey(1) & 0xFF

    # ESC to exit
    if key == 27:
        print("Closing camera...")
        break

cap.release()
cv2.destroyAllWindows()