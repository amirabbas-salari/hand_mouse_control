# AI Hand Mouse Control 🖐️🖱️

A real-time AI virtual mouse system that allows users to control their computer mouse using hand gestures through a webcam.

Built with **Python, OpenCV, MediaPipe, and PyAutoGUI**.

## ✨ Features

* Real-time hand tracking
* Index finger mouse movement
* Left click gesture
* Right click gesture
* Scroll control
* Modular and extensible architecture

## 🧠 How It Works

```
Webcam
  ↓
OpenCV
  ↓
MediaPipe Hand Tracking
  ↓
Hand Landmarks Detection
  ↓
Gesture Recognition
  ↓
Mouse Control
```

## 📂 Project Structure

```
hand_mouse_control/
│
├── models/
│   └── hand_landmarker.task
│
├── config/
│   └── settings.py
│
├── src/
│   ├── main.py
│   ├── camera/
│   ├── hand_tracking/
│   ├── gestures/
│   ├── mouse/
│   └── utils/
│
├── requirements.txt
└── README.md
```

## ⚙️ Installation

### 1. Clone repository

```bash
git clone https://github.com/USERNAME/hand_mouse_control.git
cd hand_mouse_control
```

### 2. Create virtual environment

```bash
python -m venv .venv
```

Activate:

**Windows**

```powershell
.venv\Scripts\activate
```

**Linux/macOS**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add MediaPipe Model

Download the Hand Landmarker model and place it here:

```
models/hand_landmarker.task
```

## ▶️ Run

From the project root:

```bash
python -m src.main
```

## 🎮 Controls

| Gesture           | Action      |
| ----------------- | ----------- |
| ☝️ Index finger   | Move cursor |
| 🤏 Thumb + Index  | Left click  |
| 🤏 Thumb + Middle | Right click |
| ✌️ Two fingers    | Scroll      |
| ESC / Q           | Exit        |

## 🛠️ Technologies

* Python
* OpenCV
* MediaPipe
* PyAutoGUI
* Computer Vision

## 🚀 Future Improvements

* Drag & Drop support
* Double click gesture
* Kalman filter smoothing
* Custom gesture training
* Multi-hand support

## 📄 License

MIT License
