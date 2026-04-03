# ✋ SignVision
### Real-Time Sign Language Recognition System

SignVision is an AI-based project that detects and recognizes sign language gestures in real time using computer vision and machine learning.

---

## 🚀 Features

- 🔍 Real-time hand detection
- ✋ Sign language gesture recognition (A–Z)
- 🧠 Machine learning-based prediction
- 🎯 Gesture stabilization (confirmed output)
- 📷 Live webcam processing
- ⚡ Fast performance

---

## 🛠️ Technologies Used

- Python
- OpenCV
- MediaPipe
- Scikit-learn

---

## 🧠 How It Works

1. Webcam captures live video using OpenCV  
2. MediaPipe detects hand and extracts 21 landmarks  
3. Landmarks are converted into feature vectors  
4. Trained ML model predicts the gesture  
5. Output is displayed in real time  

---

## 📁 Project Structure

```
HAND_GESTURES_V2/
│
├── data/
├── models/
├── scripts/
│   ├── collect_data.py
│   ├── train_model.py
│   ├── predict_live.py
│   ├── check_hand.py
│   └── check_camera.py
└── README.md
```

---

## ▶️ How to Run

```
git clone https://github.com/yourusername/signvision.git
cd signvision
pip install opencv-python mediapipe scikit-learn
python scripts/predict_live.py
```

---

## 📌 Applications

- Communication for deaf and mute people  
- Education systems  
- Accessibility tools  
- Human-computer interaction  

---

## 🔮 Future Improvements

- 🔊 Text-to-Speech  
- 🧾 Sentence formation  
- 📱 Mobile app integration  
- 🌐 Multi-language support  

---

## 👨‍💻 Author

- R.MANIVARDHAN REDDY
- rachamreddymanivardhanreddy@gmail.com
