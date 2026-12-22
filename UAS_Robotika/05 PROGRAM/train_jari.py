import shutil
from ultralytics import YOLO

if __name__ == "__main__":
    model = YOLO("yolo11n-cls.pt")  # YOLO untuk klasifikasi
    model.train(data="dataset_jari", epochs=20, imgsz=224, batch=16,
                scale=0.2, erasing=0.0)  # supaya jari tidak terpotong
    shutil.copy(model.trainer.best, "best_jari.pt")
    hasil = YOLO("best_jari.pt").val(data="dataset_jari", imgsz=224)
    print(f"Akurasi top-1: {hasil.top1:.3f}")
