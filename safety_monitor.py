import cv2
from ultralytics import YOLO
import requests
import time

# 1. Load your trained model
model = YOLO('best.pt') 

# 2. Telegram Settings (Replace with your actual data)
TOKEN = "8464717102:AAHw6rMh13HhT0Tz03Xq3_2Nl6Q2M3d8_aM"
CHAT_ID = "8233439617"
last_alert_time = 0

def send_alert(frame):
    global last_alert_time
    current_time = time.time()
    
    # Simple "Cool-down" logic: 1 alert per 30 seconds
    if current_time - last_alert_time > 30:
        cv2.imwrite("violation.jpg", frame)
        url = f"https://api.telegram.org/bot{TOKEN}/sendPhoto"
        files = {'photo': open('violation.jpg', 'rb')}
        data = {'chat_id': CHAT_ID, 'caption': "⚠️ SAFETY VIOLATION: No helmet detected in Danger Zone!"}
        requests.post(url, data=data, files=files)
        print("🚨 Alert Sent to Telegram!")
        last_alert_time = current_time

# 3. Start Video Stream
cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, frame = cap.read()
    if not success: break

    # Run Detection
    results = model(frame, conf=0.5) # Only show detections with >50% confidence

    for r in results:
        # Check if "No-Helmet" (class index might vary based on your dataset)
        # We will assume class 0 is person, class 1 is helmet, class 2 is no-helmet
        annotated_frame = r.plot() 
        
        # LOGIC: If a 'no-helmet' label is found in the results
        labels = [model.names[int(c)] for c in r.boxes.cls]
        if 'no-helmet' in labels: # Check the exact name in your data.yaml
            send_alert(frame)

    cv2.imshow("LPA Real-Time Monitor", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()