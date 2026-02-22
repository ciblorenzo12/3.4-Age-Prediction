import cv2
import os
import numpy as np
from collections import deque


cascPath = os.path.dirname(cv2.__file__) + "/data/haarcascade_frontalface_default.xml"
faceCascade = cv2.CascadeClassifier(cascPath)

video_capture = cv2.VideoCapture(0)

AGE_PROTO = "./models/age_deploy.prototxt.txt"
AGE_MODEL = "./models/age_net.caffemodel"

ageNet = cv2.dnn.readNetFromCaffe(AGE_PROTO, AGE_MODEL)

AGE_BUCKETS = ['(0-2)','(4-6)','(8-12)','(15-20)','(25-32)','(38-43)','(48-53)','(60-100)']
MODEL_MEAN_VALUES = (78.4263377603, 87.7689143744, 114.895847746)

# Smoothing predictions over frames for better accuracy
prediction_buffer = deque(maxlen=5)


while True:

    ret, frame = video_capture.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    # Histogram equalization for better face detection
    gray = cv2.equalizeHist(gray)

    # Multi-scale face detection with relaxed parameters
    faces = faceCascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(40, 40),
        flags=cv2.CASCADE_SCALE_IMAGE
    )

    for (x, y, w, h) in faces:

        # Draw rectangle (same as before)
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0,255,0), 2)

        # Crop the face
        face_img = frame[y:y+h, x:x+w]

        if face_img.size == 0:
            continue

        # This Convert face to blob for neural network with proper normalization
        blob = cv2.dnn.blobFromImage(
            face_img,
            1.0/255,
            (227,227),
            MODEL_MEAN_VALUES,
            swapRB=True
        )

        # Predict age
        ageNet.setInput(blob)
        preds = ageNet.forward()

        # Get the index with highest confidence
        i = preds[0].argmax()
        confidence = preds[0][i]
        
        # Only accept predictions with reasonable confidence
        if confidence > 0.1:
            prediction_buffer.append(i)

        # Smooth predictions over multiple frames
        if prediction_buffer:
            smoothed_idx = int(np.mean(prediction_buffer))
            age = AGE_BUCKETS[smoothed_idx]
        else:
            age = AGE_BUCKETS[i]

        label = f"Age: {age} ({confidence:.2f})"

        # Display age above face
        yPos = y-10 if y-10 > 10 else y+20
        cv2.putText(frame, label, (x, yPos),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)

    cv2.imshow("Face Age Prediction", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video_capture.release()
cv2.destroyAllWindows()