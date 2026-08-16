# 🖐️ AI Hand Mouse Control

A real-time AI-based virtual mouse controller that allows you to control
your computer mouse using hand gestures through a webcam.

The project uses **MediaPipe Hand Landmarker**, **OpenCV**, and
**PyAutoGUI** to detect hand landmarks and convert hand gestures into
mouse actions.

## ✨ Features

-   🎥 Real-time webcam hand tracking
-   🖐️ Detection of 21 hand landmarks
-   🖱️ Mouse movement using the index finger
-   👈 Left click using thumb + index finger
-   👉 Right click using thumb + middle finger
-   📜 Scroll using two-finger gestures
-   ⚙️ Modular project architecture
-   🐍 Python-based implementation
-   💻 Standard webcam support

## 🎯 Gesture Controls

  Gesture             Action
  ------------------- -------------
  ☝️ Index finger     Move mouse
  🤏 Thumb + Index    Left click
  🤏 Thumb + Middle   Right click
  ✌️ Index + Middle   Scroll
  `ESC`               Exit
  `Q`                 Exit

## 🧠 How It Works

``` text
Webcam
   │
   ▼
OpenCV Frame Capture
   │
   ▼
MediaPipe Hand Landmarker
   │
   ▼
21 Hand Landmarks
   │
   ▼
Gesture Detection
   │
   ▼
Mouse Controller
   │
   ▼
Operating System
```

## 📁 Project Structure

``` text
hand_mouse_control/
│
├── README.md
├── LICENSE
├── .gitignore
├── requirements.txt
│
├── models/
│   └── hand_landmarker.task
│
├── config/
│   ├── __init__.py
│   └── settings.py
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   │
│   ├── camera/
│   │   ├── __init__.py
│   │   └── camera.py
│   │
│   ├── hand_tracking/
│   │   ├── __init__.py
│   │   └── detector.py
│   │
│   ├── gestures/
│   │   ├── __init__.py
│   │   ├── gesture_detector.py
│   │   └── gesture_types.py
│   │
│   ├── mouse/
│   │   ├── __init__.py
│   │   └── controller.py
│   │
│   └── utils/
│       ├── __init__.py
│       └── math_utils.py
│
└── tests/
```

# 🚀 Installation

## 1. Requirements

-   Python **3.10 or newer**
-   Git
-   Working webcam
-   Internet connection

Check Python:

``` bash
python --version
```

If `python` is not available on Windows:

``` bash
py --version
```

## 2. Clone the Repository

``` bash
git clone https://github.com/amirabbas-salari/hand_mouse_control.git
cd hand_mouse_control
```

Replace `amirabbas-salari` with your GitHub username.

## 3. Create a Virtual Environment

### Windows

``` powershell
python -m venv .venv
```

### Linux / macOS

``` bash
python3 -m venv .venv
```

## 4. Activate the Virtual Environment

### Windows PowerShell

``` powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation:

``` powershell
.venv\Scripts\activate.bat
```

### Windows CMD

``` cmd
.venv\Scripts\activate.bat
```

### Linux / macOS

``` bash
source .venv/bin/activate
```

After activation you should see:

``` text
(.venv)
```

## 5. Upgrade pip

``` bash
python -m pip install --upgrade pip
```

## 6. Install Dependencies

``` bash
pip install -r requirements.txt
```

Verify MediaPipe:

``` bash
pip show mediapipe
```

## 7. Download the MediaPipe Model

The application requires:

``` text
hand_landmarker.task
```

Place it exactly here:

``` text
models/hand_landmarker.task
```

The final structure must be:

``` text
hand_mouse_control/
└── models/
    └── hand_landmarker.task
```

The filename must be exactly:

``` text
hand_landmarker.task
```

## 8. Configure the Application

Open:

``` text
config/settings.py
```

Make sure the model path is:

``` python
MODEL_PATH = "models/hand_landmarker.task"
```

Default camera:

``` python
CAMERA_INDEX = 0
```

If necessary, try:

``` python
CAMERA_INDEX = 1
```

or:

``` python
CAMERA_INDEX = 2
```

## 9. Test the Webcam

If `test_camera.py` exists in your local project:

``` bash
python test_camera.py
```

A camera window should appear.

If it does not:

1.  Check camera permissions.
2.  Close applications using the webcam.
3.  Try another `CAMERA_INDEX`.
4.  Check that the webcam is connected.

## 10. Run the Application

Run from the **project root**, the folder containing `README.md`:

``` bash
python -m src.main
```

Use:

``` bash
python -m src.main
```

instead of:

``` bash
python src/main.py
```

because the project uses package imports.

# 🖱️ Usage

Once the camera window opens, place your hand in front of the webcam.

### Move Mouse

Extend only the index finger:

``` text
☝️
```

Move the index finger to control the cursor.

### Left Click

Bring thumb and index finger together:

``` text
🤏
```

### Right Click

Bring thumb and middle finger together.

### Scroll

Raise the index and middle fingers:

``` text
✌️
```

Move the hand vertically to scroll.

### Exit

Press:

``` text
ESC
```

or:

``` text
Q
```

# 💡 Tips for Better Accuracy

-   Keep your hand approximately **30--70 cm** from the camera.
-   Use sufficient front lighting.
-   Avoid strong backlighting.
-   Keep the webcam stable.
-   Use a relatively simple background.
-   Keep the complete hand inside the camera frame.

# 🛠️ Troubleshooting

## `ModuleNotFoundError`

Activate the virtual environment and reinstall dependencies:

``` bash
pip install -r requirements.txt
```

## `hand_landmarker.task` Not Found

Check:

``` text
models/hand_landmarker.task
```

Make sure it is not named:

``` text
hand_landmarker (1).task
```

or:

``` text
hand_landmarker.task.task
```

## Camera Does Not Open

Try another camera index:

``` python
CAMERA_INDEX = 1
```

Also check camera permissions and close other applications using the
webcam.

## Camera Opens but Mouse Does Not Move

Check:

-   Your hand is visible.
-   Your index finger is extended.
-   Lighting is sufficient.
-   The MediaPipe model exists.
-   The correct camera is selected.
-   The application is started from the project root.

## MediaPipe Warnings

Messages such as:

``` text
INFO: Created TensorFlow Lite XNNPACK delegate for CPU.
```

or feedback-manager warnings can be informational. If the camera and
hand tracking work, these messages are normally not fatal errors.

# 🔧 Configuration

Basic settings are available in:

``` text
config/settings.py
```

Example:

``` python
MODEL_PATH = "models/hand_landmarker.task"

CAMERA_INDEX = 0

SMOOTHING = 0.25

FRAME_MARGIN = 80

LEFT_CLICK_DISTANCE = 35

RIGHT_CLICK_DISTANCE = 40

SCROLL_THRESHOLD = 30

SCROLL_SPEED = 3
```

# 🧪 Development

Run the application:

``` bash
python -m src.main
```

If tests are available:

``` bash
pytest
```

# 🔮 Future Improvements

-   [ ] Better mouse smoothing
-   [ ] Kalman Filter
-   [ ] One Euro Filter
-   [ ] Gesture State Manager
-   [ ] Double click
-   [ ] Drag & Drop
-   [ ] Better scroll stabilization
-   [ ] Multi-hand support
-   [ ] Custom gesture recognition
-   [ ] FPS monitoring
-   [ ] Performance optimization
-   [ ] GUI configuration
-   [ ] Voice command integration

# 🧰 Technologies

  Technology   Purpose
  ------------ -----------------------------
  Python       Main programming language
  OpenCV       Webcam and image processing
  MediaPipe    Hand landmark detection
  PyAutoGUI    Mouse control
  NumPy        Numerical operations

# 🤝 Contributing

Contributions are welcome.

1.  Fork the repository.
2.  Create a feature branch.
3.  Implement and test your changes.
4.  Commit your changes.
5.  Push your branch.
6.  Open a Pull Request.

Example:

``` bash
git checkout -b feature/new-gesture
git add .
git commit -m "Add new gesture"
git push origin feature/new-gesture
```

# 📄 License

This project is licensed under the MIT License.

See the `LICENSE` file for details.

# 👨‍💻 Author

**Amir Abbas Salari Nasab**

GitHub:

`https://github.com/amirabbas-salari`

# ⭐ Support

If you find this project useful, consider giving the repository a ⭐ on
GitHub.

------------------------------------------------------------------------

Made with ❤️ and Computer Vision.
