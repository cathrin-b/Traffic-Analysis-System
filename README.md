# 🚦 Smart Traffic Analysis System

## 📌 Overview

The **Smart Traffic Analysis System** is an AI-powered project that uses computer vision to monitor and manage traffic in real time.
It detects vehicles, analyzes traffic density, identifies violations, and dynamically controls traffic signals using intelligent logic.

---

## 🎯 Key Features

### 🚗 Vehicle Detection & Counting

* Detects vehicles using **YOLOv8**
* Counts vehicles crossing a virtual line
* Classifies:

  * 🏍️ 2-Wheelers (Motorcycles)
  * 🚙 4-Wheelers (Cars, Buses, Trucks)

---

### 🚦 Traffic Density Analysis

* 🟢 Low Traffic
* 🟡 Medium Traffic
* 🔴 High Traffic
* Based on real-time vehicle count

---

### 🔁 Smart 4-Way Signal Control (NEW 🔥)

* Divides traffic into 4 directions:

  * North, East, South, West
* Automatically selects **GREEN signal** based on:

  * Highest traffic density
  * Time-based switching
* Simulates real-world junction control

---

### 🚑 Emergency Vehicle Priority

* Detects large vehicles (demo: bus/truck)
* Overrides normal signal
* Gives immediate **GREEN signal**

---

### 🚨 Violation Detection

* Detects **Wrong Direction Movement**
* Detects **No Helmet (demo logic)**
* Captures violation snapshots automatically

---

### 📸 Snapshot System

* Saves images of violations
* Displays recent snapshots in dashboard

---

### 📊 Real-Time Dashboard (Streamlit)

* Total vehicle count
* 2W / 4W count
* Traffic density status
* Current signal direction
* Alert notifications

---

## 🛠️ Tech Stack

* Python
* OpenCV
* YOLOv8 (Ultralytics)
* NumPy
* Streamlit

---

## 📂 Project Structure

```
Traffic-Analysis-System/
│── app.py
│── video.mp4
│── yolov8n.pt
│── requirements.txt
│── README.md
│── snapshots/
```

---

## ▶️ How to Run

### 1️⃣ Install Dependencies

```
pip install -r requirements.txt
```

### 2️⃣ Run the Application

```
streamlit run app.py
```

### 3️⃣ Open in Browser

Streamlit will open automatically in your browser.

---

## 📌 Requirements

```
opencv-python
numpy
streamlit
ultralytics
```

---

## 💡 Future Enhancements

* Real ambulance detection using custom YOLO model
* Live CCTV / Webcam integration
* Google Maps traffic visualization
* Mobile app interface
* Arduino-based real signal control

---

## 🎯 Use Cases

* Smart City Traffic Management
* Road Safety Monitoring
* AI-Based Traffic Optimization
* Data Analytics Projects

---

## 🧠 Conclusion

This project demonstrates how AI and computer vision can be used to build an intelligent traffic system that improves efficiency, reduces congestion, and enhances road safety.

---

## 👩‍💻 Author

**Cathrin Prasalya**
B.Com (Computer Applications)