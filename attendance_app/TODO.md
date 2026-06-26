# Face Attendance App - TODO

## Step 1: Create project structure
- [ ] Create `attendance_app/` folder
- [ ] Create subfolders `data/known/` and `data/attendance/` and `utils/`

## Step 2: Environment + dependencies
- [ ] Create and activate virtual environment
- [ ] Install packages: `opencv-python`, `face_recognition`, `numpy`

## Step 3: Implement face registration
- [ ] Create `register.py`
- [ ] Save embeddings for each person into `data/known/`

## Step 4: Implement recognition + attendance
- [ ] Create `recognize.py`
- [ ] Webcam loop
- [ ] Match faces, mark attendance once per day
- [ ] Save CSV attendance logs

## Step 5: Implement main entry point
- [ ] Create `app.py` CLI menu: Register / Mark Attendance / Exit

## Step 6: Smoke testing
- [ ] Run `python app.py`
- [ ] Register one person
- [ ] Try recognition and generate CSV

