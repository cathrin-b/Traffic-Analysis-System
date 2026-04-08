import cv2
import numpy as np
import streamlit as st
from ultralytics import YOLO
import time
import os
from datetime import datetime

# 🔴 IMPORTANT: CHANGE THIS PATH (NO ONEDRIVE)
SNAPSHOT_DIR = r"C:\Users\catha\Desktop\snapshots"

# Create folder if not exists
if not os.path.exists(SNAPSHOT_DIR):
    os.makedirs(SNAPSHOT_DIR)

# ---------------- SNAPSHOT FUNCTION ----------------
def save_snapshot(frame, prefix):
    try:
        if frame is None:
            return False

        filename = os.path.join(
            SNAPSHOT_DIR,
            f"{prefix}_{datetime.now().strftime('%H%M%S_%f')}.jpg"
        )

        success = cv2.imwrite(filename, frame.copy())
        return success

    except Exception as e:
        st.error(f"Error: {e}")
        return False

# ---------------- STREAMLIT UI ----------------
st.set_page_config(layout="wide")
st.title("🚦 Traffic Analysis System")

col1, col2 = st.columns([3,1])

frame_placeholder = col1.empty()
snapshot_display = col2.empty()

with col2:
    total_text = st.empty()
    two_text = st.empty()
    four_text = st.empty()
    density_text = st.empty()

alert_box = st.empty()

# ---------------- LOAD MODEL ----------------
model = YOLO("yolov8n.pt")

# ---------------- VIDEO ----------------
cap = cv2.VideoCapture("video.mp4.mp4")

total_count = 0
two_wheeler = 0
four_wheeler = 0

prev_positions = {}
counted_ids = set()

line_y = 300

# ---------------- MAIN LOOP ----------------
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame)
    current_positions = {}
    alert_message = ""

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            label = model.names[cls]

            if label in ["car", "motorcycle", "bus", "truck"]:

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                center_x = (x1 + x2) // 2
                center_y = (y1 + y2) // 2

                vehicle_id = f"{center_x//10}-{center_y//10}"
                current_positions[vehicle_id] = (center_x, center_y)

                # Draw box
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)

                # Label
                vehicle_type = "2-Wheeler" if label == "motorcycle" else "4-Wheeler"
                cv2.putText(frame, vehicle_type, (x1, y1-10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,0), 2)

                # ✅ COUNT ONCE
                if center_y > line_y and vehicle_id not in counted_ids:
                    counted_ids.add(vehicle_id)
                    total_count += 1

                    if label == "motorcycle":
                        two_wheeler += 1
                    else:
                        four_wheeler += 1
                
            
                # 🚨 WRONG DIRECTION
                if vehicle_id in prev_positions:
                    prev_y = prev_positions[vehicle_id][1]

                    if center_y < prev_y:
                        alert_message = "🚨 Wrong Direction Detected!"

                        cv2.putText(frame, "Wrong Direction!",
                                    (x1, y2+20),
                                    cv2.FONT_HERSHEY_SIMPLEX,
                                    0.6, (0,0,255), 2)

                        if save_snapshot(frame, "wrong"):
                            snapshot_display.image(frame, channels="BGR",
                                                   caption="🚨 Wrong Direction")
                        else:
                            st.error("❌ Snapshot failed")

                # 🪖 HELMET (DEMO)
                if label == "motorcycle":
                    if np.random.rand() < 0.2:
                        alert_message = "⚠️ No Helmet Detected!"

                        cv2.putText(frame, "No Helmet!",
                                    (x1, y2+40),
                                    cv2.FONT_HERSHEY_SIMPLEX,
                                    0.6, (0,165,255), 2)

                        if save_snapshot(frame, "helmet"):
                            snapshot_display.image(frame, channels="BGR",
                                                   caption="⚠️ No Helmet")
                        else:
                            st.error("❌ Snapshot failed")

    prev_positions = current_positions

    # Draw line
    cv2.line(frame, (0, line_y), (frame.shape[1], line_y), (255,0,0), 2)

    # Traffic density
    if total_count < 20:
        density = "Low Traffic"
    elif total_count < 50:
        density = "Medium Traffic"
    else:
        density = "High Traffic"

    # Dashboard
    total_text.markdown(f"### 🚗 Total: {total_count}")
    two_text.markdown(f"### 🏍️ 2W: {two_wheeler}")
    four_text.markdown(f"### 🚙 4W: {four_wheeler}")
    density_text.markdown(f"### 🚦 {density}")

    # Alert
    if alert_message:
        alert_box.error(alert_message)
    else:
        alert_box.empty()

    # Show video
    frame_placeholder.image(frame, channels="BGR")

    time.sleep(0.03)

cap.release()

# ---------------- SHOW SAVED SNAPSHOTS ----------------
st.subheader("📂 Recent Snapshots")

if os.path.exists(SNAPSHOT_DIR):
    files = sorted(os.listdir(SNAPSHOT_DIR), reverse=True)

    for file in files[:5]:
        img_path = os.path.join(SNAPSHOT_DIR, file)
        st.image(img_path, caption=file)

        import cv2

# Load pre-trained vehicle classifier (basic)
car_cascade = cv2.CascadeClassifier('cars.xml')

# Open video
video = cv2.VideoCapture('traffic.mp4')

while True:
    ret, frame = video.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    cars = car_cascade.detectMultiScale(gray, 1.1, 3)

    emergency_detected = False

    for (x, y, w, h) in cars:
        cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)

        # Simple logic (you can improve later)
        if w > 100:  # assume large vehicle = ambulance
            emergency_detected = True

    if emergency_detected:
        cv2.putText(frame, "EMERGENCY VEHICLE - GREEN SIGNAL",
                    (50,50), cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0,0,255), 3)
    else:
        cv2.putText(frame, "NORMAL TRAFFIC",
                    (50,50), cv2.FONT_HERSHEY_SIMPLEX,
                    1, (255,255,255), 2)

    cv2.imshow("Traffic System", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

video.release()
cv2.destroyAllWindows()