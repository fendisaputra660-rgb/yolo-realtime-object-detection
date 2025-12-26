# Source code untuk aplikasi deteksi objek real-time menggunakan model YOLOv8
# https://dipankarmedh1.medium.com/real-time-object-detection-with-yolo-and-webcam-enhancing-your-computer-vision-skills-861b97c78993
from ultralytics import YOLO
import cv2
import time
from collections import defaultdict


# KONFIGURASI APLIKASI

MODEL_PATH = "yolov8n.pt"
CAMERA_INDEX = 0  # Ubah ke 1, 2, dll jika kamera eksternal di index berbeda
CONFIDENCE_THRESHOLD = 0.5  # Minimal kepercayaan deteksi (0.0 - 1.0)
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720

# Objek yang akan dideteksi
TARGET_CLASSES = [
    "person", "bottle", "glass", "phone", "backpack", "hat", "book", "laptop", "keyboard", "mouse", "smartphone", "ballpoint", "scissors"]


# INISIALISASI

print("=" * 60)
print("REAL-TIME OBJECT DETECTION WITH YOLO")
print("=" * 60)
print(f"Loading model: {MODEL_PATH}")

try:
    model = YOLO(MODEL_PATH)
    print("Model loaded successfully!")
except Exception as e:
    print(f"Error loading model: {e}")
    exit(1)

# Membuka kamera
print(f"\nAttempting to open camera (index: {CAMERA_INDEX})...")
cap = cv2.VideoCapture(CAMERA_INDEX)

if not cap.isOpened():
    print(f"Failed to open camera at index {CAMERA_INDEX}")
    print("  Coba jalankan 'python cek_kamera.py' untuk mencari index kamera")
    exit(1)

print("Camera opened successfully!")

# Set kamera properties untuk performa lebih baik
cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)
cap.set(cv2.CAP_PROP_FPS, 30)


# TRACKING STATISTIK

frame_count = 0
detected_objects = defaultdict(int)
start_time = time.time()
fps = 0


# LOOP DETEKSI

print("\n" + "=" * 60)
print("KONTROL APLIKASI:")
print("=" * 60)
print("• Tekan 'Q'      -> Tutup aplikasi")
print("• Tekan 'S'      -> Simpan screenshot")
print("• Tekan 'R'      -> Reset statistik")
print("=" * 60 + "\n")

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("✗ Error reading frame from camera")
            break

        frame_count += 1
        
        # Resize frame untuk performa lebih baik
        frame = cv2.resize(frame, (FRAME_WIDTH, FRAME_HEIGHT))
        
        # Jalankan deteksi
        results = model(frame, conf=CONFIDENCE_THRESHOLD, verbose=False)
        
        # Hitung FPS
        elapsed_time = time.time() - start_time
        if elapsed_time > 0:
            fps = frame_count / elapsed_time
        
        
        # VISUALISASI HASIL DETEKSI
        
        object_count = 0
        
        for box in results[0].boxes:
            cls_id = int(box.cls[0])
            label = model.names[cls_id]
            
            # Filter berdasarkan target classes
            if label in TARGET_CLASSES:
                object_count += 1
                detected_objects[label] += 1
                
                # Ambil koordinat bounding box
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                conf = float(box.conf[0])
                
                # Gambar bounding box (warna hijau)
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 3)
                
                # Label dengan background untuk readability
                text = f"{label.upper()} ({conf:.0%})"
                font = cv2.FONT_HERSHEY_SIMPLEX
                font_scale = 0.7
                thickness = 2
                
                # Text size untuk background
                text_size = cv2.getTextSize(text, font, font_scale, thickness)[0]
                text_x = x1
                text_y = y1 - 10
                
                # Background rectangle untuk text
                cv2.rectangle(
                    frame,
                    (text_x, text_y - text_size[1] - 5),
                    (text_x + text_size[0] + 5, text_y + 5),
                    (0, 255, 0),
                    -1  # filled
                )
                
                # Text
                cv2.putText(
                    frame,
                    text,
                    (text_x, text_y),
                    font,
                    font_scale,
                    (0, 0, 0),  # Black text
                    thickness
                )

        # INFORMASI DI LAYAR (TOP-LEFT)
        info_y = 30
        line_height = 30
        
        # Background untuk info
        cv2.rectangle(frame, (10, 10), (400, info_y + line_height * 5), (0, 0, 0), -1)
        cv2.rectangle(frame, (10, 10), (400, info_y + line_height * 5), (0, 255, 0), 2)
        
        # Teks informasi
        cv2.putText(frame, f"FPS: {fps:.1f}", (20, info_y), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.putText(frame, f"Frame: {frame_count}", (20, info_y + line_height), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.putText(frame, f"Objects: {object_count}", (20, info_y + line_height * 2), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.putText(frame, f"Confidence: {CONFIDENCE_THRESHOLD:.1%}", (20, info_y + line_height * 3), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.putText(frame, f"Camera: {CAMERA_INDEX}", (20, info_y + line_height * 4), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        
        # STATISTIK DETEKSI (BOTTOM-LEFT)
        
        if detected_objects:
            stats_y = FRAME_HEIGHT - 20 - len(detected_objects) * 25
            cv2.rectangle(frame, (10, stats_y - 20), (300, FRAME_HEIGHT - 10), (50, 50, 50), -1)
            cv2.rectangle(frame, (10, stats_y - 20), (300, FRAME_HEIGHT - 10), (255, 255, 0), 2)
            
            cv2.putText(frame, "DETEKSI TOTAL:", (20, stats_y), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 1)
            
            y_offset = stats_y + 25
            for obj_name, count in sorted(detected_objects.items(), key=lambda x: x[1], reverse=True):
                text = f"• {obj_name}: {count}"
                cv2.putText(frame, text, (20, y_offset), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
                y_offset += 25
        
        
        # INSTRUKSI (BOTTOM-RIGHT)
        
        cv2.putText(frame, "Press 'Q' to quit | 'S' to save | 'R' to reset", 
                   (FRAME_WIDTH - 550, FRAME_HEIGHT - 20), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 1)
        
        # Tampilkan frame
        cv2.imshow("Real-Time Object Detection (YOLO)", frame)
        
        
        # HANDLE INPUT KEYBOARD
        key = cv2.waitKey(1) & 0xFF
        
        if key == ord("q") or key == ord("Q"):
            print("\n" + "=" * 60)
            print("Menutup aplikasi...")
            break
            
        elif key == ord("s") or key == ord("S"):
            filename = f"screenshot_{int(time.time())}.jpg"
            cv2.imwrite(filename, frame)
            print(f"Screenshot saved: {filename}")
            
        elif key == ord("r") or key == ord("R"):
            detected_objects.clear()
            frame_count = 0
            start_time = time.time()
            print("Statistik direset")

except KeyboardInterrupt:
    print("\nAplikasi dihentikan oleh user (Ctrl+C)")

finally:
    
    # CLEANUP & STATISTIK AKHIR
    
    print("=" * 60)
    print("STATISTIK AKHIR:")
    print("=" * 60)
    print(f"Total frames: {frame_count}")
    print(f"Total objects detected: {sum(detected_objects.values())}")
    if detected_objects:
        print("\nObject breakdown:")
        for obj_name, count in sorted(detected_objects.items(), key=lambda x: x[1], reverse=True):
            print(f"  • {obj_name}: {count}")
    
    cap.release()
    cv2.destroyAllWindows()
    print("\nCamera released")
    print("All windows closed")
    print("Aplikasi selesai!\n")
