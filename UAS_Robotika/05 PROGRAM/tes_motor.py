import serial, time

PORT = "COM3"  # ganti sesuai port di Arduino IDE

s = serial.Serial(PORT, 9600)
time.sleep(2)  # ESP32 reset saat port dibuka
for _ in range(20):
    s.write(b"F")  # maju
    time.sleep(0.1)
s.write(b"S")
s.close()
print("Selesai")