import cv2
import mediapipe as mp
import webbrowser
import sys

try:
    import mediapipe.python.solutions.face_mesh as mp_face_mesh
except (ImportError, ModuleNotFoundError):
    try:
        from mediapipe.solutions import face_mesh as mp_face_mesh
    except:
        print("MediaPipe kütüphanesi düzgün yüklenmemiş veya uyumsuz.")
        sys.exit()


face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Kamera açılamadı! Eğer harici kamera varsa 0 yerine 1 deneyin.")
    sys.exit()

closed_counter = 0

print("Program aktif. Gözlerinizi yaklaşık 1 saniye kapalı tutun.")

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break
    
    frame = cv2.flip(frame, 1) 
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb_frame)
    
    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:
 
            p1 = face_landmarks.landmark[386] # Üst
            p2 = face_landmarks.landmark[374] # Alt
            dist = abs(p1.y - p2.y)
            
        
            cv2.putText(frame, f"Mesafe: {round(dist, 4)}", (30, 40), 
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

           
            if dist < 0.021: 
                closed_counter += 1
                cv2.putText(frame, "DURUM: KAPALI", (30, 80), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
            else:
                closed_counter = 0
            
       
            if closed_counter > 65:
                print("Gözler kapalı algılandı! Link açılıyor...")
                webbrowser.open("https://www.youtube.com/watch?v=PykZLy07v9s")
                cap.release()
                cv2.destroyAllWindows()
                sys.exit()

    cv2.imshow('Ezgi Dont Blink Project', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'): 
        break

cap.release()
cv2.destroyAllWindows()