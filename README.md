# 🌳 Tree Detection, Counting & Canopy Coverage System
A complete **Streamlit Web Application** for detecting trees from aerial, drone, and satellite images using **YOLOv8**.  
This README provides a **full explanation** of how the system works internally, how to run it, and the purpose of each feature.

---

# 📌 1. Overview

This project uses a **YOLOv8 object detection model** to:

1. Detect each visible tree in an image  
2. Count the total number of trees  
3. Draw detection boxes on the image  
4. Process **single images, multiple images, and videos**  
5. Provide detection analytics (charts, history, metrics)  
6. Allow the user to download detected results  
7. Optionally compute canopy coverage percentage  

It is built using:

- **Streamlit** → Web interface  
- **Ultralytics YOLOv8** → Tree detection model  
- **OpenCV** → Image and video processing  
- **Plotly** → Analytics charts  
- **Pandas** → Handling detection history  

---

# 📌 2. Main Features Explained

## ✅ **2.1 Single Image Detection**
- Upload any JPG/PNG image
- System loads YOLOv8 model
- Model detects trees and draws bounding boxes
- App displays:
  - Detected image
  - Number of trees
  - Confidence score
  - Bounding box positions and size
- User can download detected result

---
<img width="1440" height="900" alt="Screenshot 2025-11-23 at 9 12 12 PM" src="https://github.com/user-attachments/assets/52d83605-aa88-4edf-9aa7-8f51deb85c3d" />

## ✅ **2.2 Batch Image Processing**
- Upload multiple images at once
- The app processes each image sequentially
- Shows:
  - Annotated images
  - Individual tree count
  - Average confidence
- Also generates:
  - Summary table
  - Total trees detected
  - Average trees per image

---
<img width="1440" height="900" alt="Screenshot 2025-11-23 at 9 14 21 PM" src="https://github.com/user-attachments/assets/87d038d6-d933-4e33-8688-04f15696f7aa" />

## ✅ **2.3 Video Processing**
- Upload any video (.mp4, .avi, .mov)
- The system processes frames using YOLO
- Shows:
  - Real-time detected frames
  - Tree count for each frame
- Computes:
  - Average trees per frame
  - Maximum trees found in any frame

---
<img width="1440" height="900" alt="Screenshot 2025-11-23 at 9 14 33 PM" src="https://github.com/user-attachments/assets/c10b7356-7eb2-431f-be59-6086644b48e3" />

## ✅ **2.4 Detection Analytics Dashboard**
The application automatically stores detection data such as:

- Filename  
- Number of trees detected  
- Model confidence threshold  
- Timestamp  

Using this history, the Analytics tab shows:

- Total number of detections  
- Total trees found  
- Average trees per image  
- A Plotly **bar chart**  
- A detailed history table  
- Ability to clear detection history  

---

## ✅ **2.5 Flexible Model Loading**
You can:

- Upload a `best_model.pt` file  
**or**
- Enter a local file path  

The model loads once and stays cached.

---

## ✅ **2.6 Configurable Detection Settings**
The sidebar allows changing:

- Confidence threshold  
- IoU (Intersection over Union) threshold  
- Test-time augmentation  
- Whether to show labels  
- Whether to show confidence scores  
- Bounding box thickness  

These settings directly influence YOLO detection quality.

---


model = YOLO(model_path)
