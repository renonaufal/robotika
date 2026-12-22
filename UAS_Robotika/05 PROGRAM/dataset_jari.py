"""Ambil foto tangan di dalam kotak, otomatis tersimpan per kelas."""
import time
from pathlib import Path
import cv2

KELAS = {"1": "maju", "2": "mundur", "3": "kiri", "4": "kanan", "5": "stop", "0": "kosong"}
JUMLAH = 150

kamera = cv2.VideoCapture(0)
kelas, tersimpan, mulai, terakhir = None, 0, 0.0, 0.0

while True:
    ok, frame = kamera.read()
    if not ok:
        break
    frame = cv2.flip(frame, 1)
    t, l = frame.shape[:2]
    s = int(t * 0.6)                       # sisi kotak
    x, y = l - s - 20, (t - s) // 2        # kotak di kanan layar
    roi = frame[y:y + s, x:x + s].copy()   # diambil sebelum kotak digambar
    teks = "Tekan 1 2 3 4 5 / 0=kosong | q keluar"

    if kelas:
        if time.time() < mulai:
            teks = f"Siap-siap {kelas.upper()}..."
        else:
            teks = f"{kelas.upper()} {tersimpan}/{JUMLAH}"
            if time.time() - terakhir > 0.1:
                bagian = "val" if tersimpan >= JUMLAH * 0.8 else "train"
                folder = Path("dataset_jari") / bagian / kelas
                folder.mkdir(parents=True, exist_ok=True)
                cv2.imwrite(str(folder / f"{int(time.time() * 1000)}.jpg"), roi)
                tersimpan += 1
                terakhir = time.time()
            if tersimpan >= JUMLAH:
                print("Selesai:", kelas)
                kelas = None

    cv2.rectangle(frame, (x, y), (x + s, y + s), (0, 255, 0), 2)
    cv2.putText(frame, teks, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    cv2.imshow("Dataset Jari", frame)

    tombol = chr(cv2.waitKey(1) & 0xFF)
    if tombol == "q":
        break
    if kelas is None and tombol in KELAS:
        kelas, tersimpan, mulai = KELAS[tombol], 0, time.time() + 3

kamera.release()
cv2.destroyAllWindows()
