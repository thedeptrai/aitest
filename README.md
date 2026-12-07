# Deepfake Video Detector

Ứng dụng Flask phân tích video và dự đoán khả năng video là AI/deepfake.

## Cài đặt

Tạo môi trường Python và cài các thư viện:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Mô hình và dữ liệu

File trọng số mô hình không được lưu trong Git. Để chạy phân tích đầy đủ, đặt
`deepfake_detector_model.h5` vào thư mục `model/`.

Nếu cần tự huấn luyện, đặt video vào `raw_video/FAKE/` và `raw_video/REAL/`,
sau đó chạy:

```powershell
python extract_frames.py
python train_model.py
```

Các video, dữ liệu huấn luyện, file tải lên, môi trường ảo và trọng số mô hình
được loại khỏi Git bằng `.gitignore`.

## Chạy ứng dụng

Trên Windows PowerShell:

```powershell
$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"
python app.py
```

Mở <http://127.0.0.1:5000> trong trình duyệt.
