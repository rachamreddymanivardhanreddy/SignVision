import cv2
import mediapipe as mp
import csv
import os

# MediaPipe setup
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7
)

cap = cv2.VideoCapture(0)

# Correct dataset folder path
folder_path = "C:/Users/M Nagavardhan/OneDrive/Desktop/hand_gestures_v2/data/dataset"

# Create folder only if it does not exist
os.makedirs(folder_path, exist_ok=True)

# CSV file path
file_path = folder_path + "/gestures.csv"

with open(file_path, mode="a", newline="") as f:
    writer = csv.writer(f)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb)

        row = []

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:

                # Draw landmarks
                mp_draw.draw_landmarks(
                    frame,
                    hand_landmarks,
                    mp_hands.HAND_CONNECTIONS
                )

                for lm in hand_landmarks.landmark:
                    row.append(lm.x)
                    row.append(lm.y)



        cv2.imshow("camera", frame)

        key = cv2.waitKey(1)

        if key == ord('a') and len(row) > 0:
            writer.writerow(['A'] + row)
            print("Saved gesture A")

        if key == ord('b') and len(row) > 0:
            writer.writerow(['B'] + row)
            print("Saved gesture B")

        if key == ord('c') and len(row) > 0:
            writer.writerow(['C'] + row)
            print("Saved gesture C")

        if key == ord('d') and len(row) > 0:
            writer.writerow(['D'] + row)
            print("Saved gesture D")

        if key == ord('e') and len(row) > 0:
            writer.writerow(['E'] + row)
            print("Saved gesture E")

        if key == ord('f') and len(row) > 0:
            writer.writerow(['F'] + row)
            print("Saved gesture F")

        if key == ord('g') and len(row) > 0:
            writer.writerow(['G'] + row)
            print("Saved gesture G")

        if key == ord('h') and len(row) > 0:
            writer.writerow(['H'] + row)
            print("Saved gesture H")

        if key == ord('i') and len(row) > 0:
            writer.writerow(['I'] + row)
            print("Saved gesture I")

        if key == ord('j') and len(row) > 0:
            writer.writerow(['J'] + row)
            print("Saved gesture J")

        if key == ord('k') and len(row) > 0:
            writer.writerow(['K'] + row)
            print("Saved gesture K")

        if key == ord('l') and len(row) > 0:
            writer.writerow(['L'] + row)
            print("Saved gesture L")

        if key == ord('m') and len(row) > 0:
            writer.writerow(['M'] + row)
            print("Saved gesture M")

        if key == ord('n') and len(row) > 0:
            writer.writerow(['N'] + row)
            print("Saved gesture N")

        if key == ord('o') and len(row) > 0:
            writer.writerow(['O'] + row)
            print("Saved gesture O")

        if key == ord('p') and len(row) > 0:
            writer.writerow(['P'] + row)
            print("Saved gesture P")

        if key == ord('q') and len(row) > 0:
            writer.writerow(['Q'] + row)
            print("Saved gesture Q")

        if key == ord('r') and len(row) > 0:
            writer.writerow(['R'] + row)
            print("Saved gesture R")

        if key == ord('s') and len(row) > 0:
            writer.writerow(['S'] + row)
            print("Saved gesture S")

        if key == ord('t') and len(row) > 0:
            writer.writerow(['T'] + row)
            print("Saved gesture T")

        if key == ord('u') and len(row) > 0:
            writer.writerow(['U'] + row)
            print("Saved gesture U")

        if key == ord('v') and len(row) > 0:
            writer.writerow(['V'] + row)
            print("Saved gesture V")

        if key == ord('w') and len(row) > 0:
            writer.writerow(['W'] + row)
            print("Saved gesture W")

        if key == ord('x') and len(row) > 0:
            writer.writerow(['X'] + row)
            print("Saved gesture X")

        if key == ord('y') and len(row) > 0:
            writer.writerow(['Y'] + row)
            print("Saved gesture Y")

        if key == ord('z') and len(row) > 0:
            writer.writerow(['Z'] + row)
            print("Saved gesture Z")

        # Press ESC to close camera
        if key == 27:
            print("Camera closed")
            break
cap.release()
cv2.destroyAllWindows()