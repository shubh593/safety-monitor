import cv2

# 0 is usually the ID for your built-in front camera
cap=cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # This is where we will later draw the "Danger Zones"
    cv2.imshow('LPA Safety Monitor-preview',frame)

    # Press 'q' to stop camera
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()