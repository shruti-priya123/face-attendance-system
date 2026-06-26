# Face Attendance System

A Python-based face attendance system using webcam and face recognition.

## Features
- Register faces via webcam
- Mark attendance automatically using face recognition
- Saves daily attendance logs as CSV files
- GUI built with Tkinter

## Installation

```bash
pip install cmake
pip install dlib-bin
pip install face_recognition --no-deps
pip install face_recognition_models
pip install opencv-python numpy
```

## Run

### GUI App
```bash
python gui_app.py
```

### CLI App
```bash
python app.py
```

## Usage
1. Click **Register Person** → enter name → webcam opens → press `c` to capture
2. Click **Mark Attendance** → webcam opens → recognizes face → press `q` to stop
3. Attendance saved in `attendance_app/data/attendance/` as daily CSV files
