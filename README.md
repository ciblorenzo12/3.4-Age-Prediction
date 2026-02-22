# Real-Time Face Age Prediction 

## What this project is

In this project I built a small computer vision application that uses my webcam to detect a face and estimate the person’s age range in real time.

This project is based on the face detection exercise from Week 1 and a little bit from week 2 , but I extended it by adding an artificial intelligence model that can analyze a face and predict how old the person appears to be.

When the program runs, a box appears around the face and the estimated age range is displayed above the head.

This runs locally on my computer and does not send any images to the internet.

---

## What the program does

The program performs these steps:

1. Turns on the webcam
2. Looks for a human face in each video frame
3. Draws a rectangle around the detected face
4. Crops the face image
5. Sends the face to a pretrained neural network
6. The model predicts an age range
7. The age is displayed on the screen

Press **Q** on the keyboard to close the webcam.

---

## Technologies used

* Python 3
* OpenCV
* NumPy
* Haar Cascade Face Detection
* Pretrained Deep Learning CNN (Caffe model)

---

## Age ranges the model predicts

The model does NOT predict an exact age.
Instead, it predicts one of these age groups:

* 0–2
* 4–6
* 8–12
* 15–20
* 25–32
* 38–43
* 48–53
* 60–100

---

## How to run the project

### Quick Start (Recommended) — Using Run Scripts

Two run scripts are provided for easy setup and execution:

#### Option 1: Batch Script (Windows) - `run.bat`

**Easiest method - Just double-click!**

```
run.bat
```

This is the simplest way to run the application. Just double-click `run.bat` and it will:
1. ✓ Check if Python is installed
2. ✓ Create a virtual environment (if needed)
3. ✓ Install all dependencies automatically
4. ✓ Launch the Face Age Detection application

#### Option 2: PowerShell Script - `run.ps1`

From PowerShell terminal:

```powershell
.\run.ps1
```

Or set execution policy and run:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\run.ps1
```

**What it does:**
- Validates Python installation
- Creates and activates virtual environment
- Installs `opencv-python` and `numpy` from requirements.txt
- Starts the age prediction application

### Manual Setup

If you prefer manual control:

#### Step 1 — Create Virtual Environment

```bash
python -m venv .venv
```

#### Step 2 — Activate Virtual Environment

**Windows (Command Prompt):**
```bash
.venv\Scripts\activate.bat
```

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

#### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

#### Step 4 — Run the Application

```bash
python face_age_detection.py
```

### Using the Application

Once the application is running:

- **View:** A window titled "Face Age Prediction" will open with your webcam feed
- **Detection:** Green boxes will appear around detected faces
- **Age Display:** Predicted age range appears above each detected face
- **Exit:** Press **Q** on your keyboard to close the application

---

## How it works (simple explanation)

The face is first detected using OpenCV.
After a face is found, the program sends the face image into a pretrained neural network.

The neural network was already trained on thousands of labeled face images. Because of this, it learned patterns such as:

* wrinkles
* face shape
* skin texture
* facial proportions

Using those patterns, it estimates the most likely age group.

---

## Limitations

This is not a medical or exact system.
The prediction can be wrong depending on:

* lighting
* camera angle
* glasses or hats
* facial hair
* ethnicity bias in training data

It predicts an **appearance age**, not the real age.

---

## Ethics

Age prediction technology should not be used for surveillance, discrimination, or identifying people without consent.
This project is only for learning computer vision and machine learning concepts.

---

