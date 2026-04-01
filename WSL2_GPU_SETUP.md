# WSL2 GPU Setup Guide cho Deepfake Detection

## Bước 1: Chuẩn bị (Trước Restart)

Hiện tại đang chạy (KHÔNG tắt):
- Training full dataset trên CPU (`run_full_train.py`)
- Model sẽ lưu vào `efficientnet_full.h5`

## Bước 2: Restart Windows

Khi bạn chạy `wsl --install -d Ubuntu-22.04`, Windows sẽ yêu cầu restart.
- Cho phép restart
- Sau restart, WSL2 + Ubuntu 22.04 sẽ tự động cài

## Bước 3: Khởi tạo Ubuntu User (Lần đầu)

Sau restart, Ubuntu terminal sẽ mở. Bạn cần:
1. Nhập `username` (ví dụ: `deepfake`)
2. Nhập `password` (nhớ password!)
3. Chờ cài đặt hoàn tất

## Bước 4: Chạy Cài Đặt GPU (Từ PowerShell Admin)

```powershell
# Mở PowerShell as Administrator
# Chạy:
E:\DOANTOTNGHIEP\setup_wsl2_gpu.ps1
```

Script này sẽ:
- ✅ Cài CUDA 12.4 + cuDNN 9
- ✅ Cài Python 3.10 + TensorFlow GPU
- ✅ Tạo virtual environment tại `/mnt/e/DOANTOTNGHIEP/wsl2_venv`
- ✅ Kiểm tra GPU detection
- ⏱️ Mất ~10-15 phút

## Bước 5: Train với GPU (Từ WSL2 Ubuntu Terminal)

```bash
# Mở Ubuntu terminal (tìm "Ubuntu 22.04" trong Start Menu)

# Kích hoạt venv
source /mnt/e/DOANTOTNGHIEP/wsl2_venv/bin/activate

# Vào folder project
cd /mnt/e/DOANTOTNGHIEP

# Chạy training với GPU (sẽ nhanh hơn 5-10x!)
python deepfake_detector/models/run_full_train.py
```

## Bước 6: Theo Dõi Training

GPU sẽ:
- ✅ Phát hiện RTX 3050 (4GB VRAM)
- ✅ Train ~100-150ms/step (so với ~600-700ms/step trên CPU)
- ✅ 20 epochs sẽ xong trong ~1-2 giờ (thay vì 12-24 giờ)

## Kiến Thức Hữu Ích

**Truy cập Windows files từ WSL2:**
```bash
# Windows E:\ drive → /mnt/e/
ls /mnt/e/DOANTOTNGHIEP
```

**Quay lại Windows PowerShell từ WSL2:**
```bash
exit
```

**Đóng Ubuntu terminal mà không thoát WSL:**
```bash
exit
```

**Dừng WSL2 hoàn toàn (từ PowerShell):**
```powershell
wsl --shutdown
```

## Troubleshooting

**Nếu gặp lỗi "NVIDIA driver not detected":**
- Windows NVIDIA driver vẫn bình thường, WSL2 có driver riêng
- Chạy lại: `sudo apt install -y cuda-toolkit-12-4`

**Nếu GPU vẫn không detect:**
- Kiểm tra: `nvidia-smi` trong WSL2 terminal
- Nếu không thấy GPU, cần cài NVIDIA WSL2 driver từ https://developer.nvidia.com/cuda/wsl

**Nếu import errors khi train:**
- Chắc chắn venv được kích hoạt: `which python` (sẽ show `/mnt/e/.../bin/python`)

## Timeline Dự Kiến

| Bước | Thời gian |
|------|-----------|
| Restart + WSL2 cài | 5-10 phút |
| Ubuntu user setup | 2 phút |
| GPU setup (script) | 10-15 phút |
| **Total** | **20-30 phút** |
| Training (20 epochs) | **1-2 giờ** (with GPU) |

---

**Sẵn sàng start không?** 👍
