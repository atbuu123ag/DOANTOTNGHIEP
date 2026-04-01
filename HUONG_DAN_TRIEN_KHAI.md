# Hướng Dẫn Triển Khai Hệ Thống Phát Hiện Deepfake

## Giới Thiệu

Hệ thống MVP phát hiện ảnh deepfake sử dụng EfficientNet CNN.
Kiến trúc: Frontend (HTML/CSS/JS) + Backend (Flask) + AI Model (EfficientNet)

## Cấu Trúc Dự Án

```
deepfake_detector/
├── frontend/              # Giao diện web
│   ├── index.html        # Trang chính
│   ├── styles.css        # CSS styling
│   └── script.js         # JavaScript logic
│
├── backend/              # API Flask
│   ├── app.py           # Flask app chính
│   ├── model.py         # Model detection
│   ├── config.py        # Cấu hình
│   ├── requirements.txt  # Dependencies
│   ├── test_api.py      # Testing script
│   └── Dockerfile       # Docker config
│
├── models/              # Model training
│   └── train.py         # Training script
│
└── Dataset/             # Dữ liệu (cần tạo)
    ├── Train/
    ├── Validation/
    └── Test/
```

## Yêu Cầu Hệ Thống

- Python 3.8+
- pip (package manager)
- RAM: 8GB+ (cho training)
- GPU (tùy chọn, cho training nhanh)

## Bước 1: Chuẩn Bị Dữ Liệu

### Tạo cấu trúc thư mục

```
Dataset/
├── Train/
│   ├── Real/        # Ảnh thực tế
│   └── Fake/        # Ảnh deepfake
├── Validation/
│   ├── Real/
│   └── Fake/
└── Test/
    ├── Real/
    └── Fake/
```

### Copy ảnh vào thư mục tương ứng

- **Train/Real/**: 60-70% ảnh thực tế
- **Train/Fake/**: 60-70% ảnh deepfake
- **Validation/Real/**: 15-20% ảnh thực tế
- **Validation/Fake/**: 15-20% ảnh deepfake
- **Test/Real/**: 15-20% ảnh thực tế
- **Test/Fake/**: 15-20% ảnh deepfake

Yêu cầu tối thiểu: 100 ảnh cho mỗi thể loại

## Bước 2: Cài Đặt Backend

### 2.0 Kích Hoạt Virtual Environment (Quan Trọng!)

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux/macOS:**
```bash
source .venv/bin/activate
```

Sau khi kích hoạt, terminal sẽ hiển thị `(.venv)` ở đầu dòng.

### 2.1 Cài đặt Dependencies

```bash
cd deepfake_detector\backend
pip install -r requirements.txt
```

**Hoặc nếu chưa kích hoạt venv:**
```bash
E:/DOANTOTNGHIEP/.venv/Scripts/python.exe -m pip install -r requirements.txt
```

### 2.2 (Tùy chọn) Cải Thiện Performance

Cho training với GPU:
```bash
pip install tensorflow[and-cuda]
```

## Bước 3: Kiểm Tra Dependencies

Đảm bảo tất cả thư viện đã cài đặt:

```bash
# Kiểm tra sklearn
python -c "import sklearn; print('sklearn:', sklearn.__version__)"

# Kiểm tra tensorflow
python -c "import tensorflow; print('tensorflow:', tensorflow.__version__)"

# Kiểm tra flask
python -c "import flask; print('flask:', flask.__version__)"
```

Nếu có lỗi "No module named", chạy lại:
```bash
pip install -r requirements.txt
```

## Bước 4: Training Model

### 3.1 Chạy Training

**Windows:**
```bash
train_model.bat
```

**Linux/macOS:**
```bash
bash train_model.sh
```

Hoặc chạy trực tiếp:
```bash
cd deepfake_detector\models
python train.py
```

### 3.2 Quá Trình Training

Quá trình này sẽ:
1. Load training dataset
2. Build EfficientNetB0 model
3. Train model với 20 epochs
4. Validate trên validation set
5. Evaluate trên test set
6. Save model thành `efficientnet_model.h5`

**Thời gian training:**
- Với CPU: 2-4 giờ
- Với GPU: 30 phút - 1 giờ

### 3.3 Đầu Ra Training

Model sẽ được lưu tại:
```
deepfake_detector/models/efficientnet_model.h5
```

## Bước 5: Chạy Backend Server

### 4.1 Khởi Động Server

**Windows:**
```bash
start_backend.bat
```

**Linux/macOS:**
```bash
bash start_backend.sh
```

Hoặc chạy trực tiếp:
```bash
cd deepfake_detector\backend
python app.py
```

### 4.2 Xác Nhận Server Chạy

Terminal sẽ hiển thị:
```
 * Running on http://localhost:5000
```

## Bước 6: Sử Dụng Frontend

### 5.1 Mở Giao Diện

**Cách 1: Mở trực tiếp file**
```
File > Open File > deepfake_detector/frontend/index.html
```

**Cách 2: Dùng Live Server (VSCode)**
1. Cài extension "Live Server"
2. Right-click trên `index.html`
3. Chọn "Open with Live Server"

**Cách 3: Chạy local server**
```bash
cd deepfake_detector\frontend
python -m http.server 8000
```
Sau đó vào `http://localhost:8000`

### 5.2 Sử Dụng Hệ Thống

1. Chọn ảnh (JPG/PNG)
2. Nhấn "Analyze Image"
3. Xem kết quả
   - **Real**: Ảnh thực tế
   - **Deepfake**: Ảnh giả mạo
   - **Confidence**: Độ tin cậy (0-100%)

## Bước 7: Testing

### 6.1 Test API

```bash
cd deepfake_detector\backend
python test_api.py
```

Script sẽ:
1. Kiểm tra server health
2. Tìm ảnh mẫu trong Dataset
3. Gửi request prediction
4. Hiển thị kết quả

### 6.2 Test Manual

1. Mở frontend
2. Upload ảnh từ Test folder
3. So sánh kết quả với label thực tế

## Bước 8: Deployment (Tùy chọn)

### 7.1 Sử Dụng Docker

```bash
cd deepfake_detector
docker-compose up
```

Hệ thống sẽ chạy tại:
- Frontend: http://localhost
- Backend API: http://localhost/api/

### 7.2 Production Deployment

```bash
cd deepfake_detector\backend
pip install gunicorn
gunicorn --bind 0.0.0.0:5000 app:app
```

## API Reference

### Endpoint: POST /api/predict

**Request:**
```bash
curl -X POST http://localhost:5000/api/predict \
  -F "image=@/path/to/image.jpg"
```

**Response (Success):**
```json
{
  "label": "Real",
  "confidence": 0.95
}
```

**Response (Error):**
```json
{
  "error": "Invalid or corrupted image"
}
```

### Endpoint: GET /api/health

**Response:**
```json
{
  "status": "ok"
}
```

## Troubleshooting

### Lỗi: "No module named 'sklearn'"

**Nguyên Nhân:** Chưa cài đặt scikit-learn hoặc không dùng venv
**Giải Pháp:**
1. Kích hoạt virtual environment:
```bash
# Windows
.venv\Scripts\activate

# Linux/macOS
source .venv/bin/activate
```

2. Reinstall scikit-learn:
```bash
pip install --upgrade scikit-learn
```

3. Hoặc sử dụng python từ venv:
```bash
E:/DOANTOTNGHIEP/.venv/Scripts/python.exe your_script.py
```

### Lỗi: Model không tải

**Nguyên Nhân:** File model không tìm thấy
**Giải Pháp:**
```bash
cd deepfake_detector\models
python train.py
```

### Lỗi: Không kết nối được server

**Nguyên Nhân:** Backend không chạy
**Giải Pháp:**
```bash
cd deepfake_detector\backend
python app.py
```

### Lỗi: "No module named tensorflow"

**Nguyên Nhân:** Dependencies chưa cài
**Giải Pháp:**
```bash
cd deepfake_detector\backend
pip install -r requirements.txt
```

### Lỗi: CORS error

**Nguyên Nhân:** Frontend/Backend port không match
**Giải Pháp:**
- Đảm bảo backend chạy trên port 5000
- Đảm bảo frontend được serve từ port 8000 hoặc mở trực tiếp

### Lỗi: Out of Memory

**Nguyên Nhân:** RAM không đủ cho training
**Giải Pháp:**
- Giảm BATCH_SIZE trong `train.py`
- Đóng các ứng dụng khác
- Thêm RAM hoặc dùng GPU

## Performance

### Inference Time
- CPU: ~500ms per image
- GPU: ~50ms per image

### Accuracy (Ví dụ)
- Real Detection: ~94%
- Deepfake Detection: ~92%
- Overall Accuracy: ~93%

## File Quan Trọng

| File | Mục Đích |
|------|---------|
| `frontend/index.html` | Giao diện chính |
| `frontend/script.js` | Frontend logic |
| `backend/app.py` | Flask server |
| `backend/model.py` | Model wrapper |
| `models/train.py` | Training script |
| `models/efficientnet_model.h5` | Trained model |

## Hỗ Trợ

Nếu gặp vấn đề:
1. Kiểm tra logs trong terminal
2. Xem error message trong browser console
3. Chạy test_api.py để debug API

## Next Steps

Sau khi hoàn thành MVP:
1. Thu thập thêm dữ liệu
2. Finetune model
3. Thêm authentication
4. Deploy lên cloud
5. Thêm advanced features
