import cv2
import serial
from ultralytics import YOLO

PORT = "COM99"  # ganti sesuai port board
KODE = {"maju": "F", "mundur": "B", "kiri": "L", "kanan": "R", "stop": "S", "kosong": "S"}

model = YOLO("best_jari.pt")
try:
    board = serial.Serial(PORT, 9600, timeout=1)
    print("Board terhubung")
except serial.SerialException:
    board = None
    print("Board tidak terhubung, mode tes kamera saja")

kamera = cv2.VideoCapture(0)
while True:
    ok, frame = kamera.read()
    if not ok:
        break
    frame = cv2.flip(frame, 1)  # sama seperti saat ambil dataset
    t, l = frame.shape[:2]
    s = int(t * 0.6)
    x, y = l - s - 20, (t - s) // 2

    p = model(frame[y:y + s, x:x + s], imgsz=224, verbose=False)[0].probs
    nama = model.names[p.top1] if float(p.top1conf) > 0.7 else "kosong"

    if board:
        board.write(KODE[nama].encode())

    cv2.rectangle(frame, (x, y), (x + s, y + s), (0, 255, 0), 2)
    teks = "STOP" if KODE[nama] == "S" else nama.upper()
    cv2.putText(frame, teks, (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)
    cv2.imshow("Kendali Jari (q keluar)", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

if board:
    board.write(b"S")
    board.close()
kamera.release()
cv2.destroyAllWindows()
