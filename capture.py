import cv2
import os

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Error: Could not open video.")
    exit()
    
folder = "images"
os.makedirs(folder, exist_ok=True)

existing = [f for f in os.listdir(folder) if f.endswith(".jpg")]
serial = len(existing) + 1

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Could not read frame.")
        break
    
    cv2.imshow("Camera", frame)
    key = cv2.waitKey(1) & 0xFF
    
    if key == ord('s'):
        filename = f"{folder}/image_{serial}.jpg"
        cv2.imwrite(filename, frame)
        print(f"Image saved as {filename}")
        serial += 1
    elif key == 27:  # ESC key
        break

cap.release()
cv2.destroyAllWindows()
      
    
    
    