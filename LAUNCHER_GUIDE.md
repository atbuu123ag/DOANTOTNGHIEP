# 🚀 One-Click System Launch Guide

## Quick Start Files Created

Three launcher files have been created to run the complete system with one click:

### **Windows Users**
- **RUN_SYSTEM.bat** - Double-click this file to start everything

### **PowerShell Users** 
- **RUN_SYSTEM.ps1** - Run in PowerShell to start everything

### **Linux/Mac Users**
- **run_system.sh** - Run in terminal to start everything

---

## 🎯 What Each File Does

When you click/run the launcher, it will:

1. ✅ **Check Python Installation** - Verify venv is set up
2. ✅ **Check Trained Model** - Verify model exists (~19 MB)
3. ✅ **Check Dataset** - Verify dataset structure
4. ✅ **Start Backend Server** - Runs on `http://localhost:5000`
5. ✅ **Start Frontend Server** - Runs on `http://localhost:8000`
6. ✅ **Open Browser** - Opens frontend automatically
7. ✅ **Show Instructions** - Displays next steps

---

## 🚀 How to Use

### **Windows - Method 1 (Easiest)**

1. Open File Explorer
2. Navigate to: `e:\DOANTOTNGHIEP\`
3. **Double-click:** `RUN_SYSTEM.bat`
4. Two terminal windows will open
5. Browser will open automatically

### **Windows - Method 2 (PowerShell)**

1. Open PowerShell in the project folder
2. Run: `.\RUN_SYSTEM.ps1`
3. Follow the same process

### **Linux/Mac**

1. Open Terminal
2. Navigate to project: `cd e/DOANTOTNGHIEP/`
3. Make executable: `chmod +x run_system.sh`
4. Run: `./run_system.sh`

---

## 📊 System Startup Sequence

```
RUN_SYSTEM.bat
    ↓
[Check 1] Python Installation
    ↓
[Check 2] Trained Model (efficientnet_model.h5)
    ↓
[Check 3] Dataset Structure
    ↓
[Start] Backend Server (Port 5000)
    ↓ (wait 3 seconds)
[Start] Frontend Server (Port 8000)
    ↓ (wait 2 seconds)
[Open] Browser with Frontend
    ↓
Ready to use!
```

---

## 🌐 Once System is Running

### **What You'll See**

**Terminal 1 - Backend:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://localhost:5000
```

**Terminal 2 - Frontend:**
```
Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/)
```

**Browser:**
- Frontend interface opens automatically
- Ready to upload images

---

## 📸 Using the System

1. **Upload Image**
   - Click the upload box
   - Select JPG or PNG image
   - Or drag & drop image

2. **Analyze**
   - Click "Analyze Image" button
   - Wait for processing (~500ms on CPU)

3. **View Result**
   - See "REAL" or "DEEPFAKE"
   - Shows confidence percentage
   - Try more images

---

## ✨ Features of Launcher

✅ **Automatic Startup** - Start backend + frontend simultaneously  
✅ **Health Checks** - Verifies model and setup  
✅ **Error Detection** - Warns if model missing  
✅ **Auto-Browser** - Opens frontend automatically  
✅ **Information Display** - Shows URLs and instructions  
✅ **Cross-Platform** - Works on Windows, Mac, Linux  

---

## 🛑 How to Stop System

### **Method 1: Close Terminal Windows**
- Close both terminal windows
- This stops backend and frontend

### **Method 2: Keyboard Shortcut**
- Press `Ctrl+C` in each terminal
- Services will shut down gracefully

### **Method 3: Task Manager** (Windows)
- Open Task Manager
- Find python.exe processes
- Right-click > End Task

---

## 🔍 Available URLs

| Service | URL | Purpose |
|---------|-----|---------|
| Frontend | `http://localhost:8000` | Web interface |
| Backend API | `http://localhost:5000` | REST API |
| Prediction | `http://localhost:5000/api/predict` | Upload images |
| Health Check | `http://localhost:5000/api/health` | Server status |

---

## ⚠️ Important Notes

### **Keep Terminals Open**
- Do NOT close terminal windows while using system
- System needs both running

### **One Model Per Session**
- Only use one trained model at a time
- Restart system to switch models

### **Port Conflicts**
- If ports 5000 or 8000 are in use:
  - Edit `backend/app.py` for port 5000
  - Edit launcher for port 8000

### **First Run**
- Takes ~3-5 seconds to fully start
- Be patient for browser to open

---

## 🆘 Troubleshooting

### **Error: "Python not found"**
```
Solution: Check virtual environment is created
cd e:\DOANTOTNGHIEP
.venv\Scripts\activate
```

### **Error: "Model not found"**
```
Solution: Train the model first
python deepfake_detector/models/train.py
```

### **Ports Already in Use**
```
Solution 1: Close other applications using ports
Solution 2: Change ports in app.py and launcher
Solution 3: Restart computer
```

### **Browser Doesn't Open**
```
Solution: Manually open http://localhost:8000
```

---

## 📝 File Locations

| File | Purpose | Location |
|------|---------|----------|
| `RUN_SYSTEM.bat` | Windows launcher | `e:\DOANTOTNGHIEP\` |
| `RUN_SYSTEM.ps1` | PowerShell launcher | `e:\DOANTOTNGHIEP\` |
| `run_system.sh` | Linux/Mac launcher | `e:\DOANTOTNGHIEP\` |
| Backend | REST API | `deepfake_detector/backend/app.py` |
| Frontend | Web UI | `deepfake_detector/frontend/index.html` |
| Model | Trained model | `deepfake_detector/models/efficientnet_model.h5` |

---

## 🎯 Complete Workflow

```
1. Have images in Dataset/ folders (or use pre-trained model)
2. Double-click RUN_SYSTEM.bat
3. System starts automatically
4. Browser opens frontend
5. Upload image
6. Click "Analyze Image"
7. See prediction: REAL or DEEPFAKE
8. Try more images
9. Close terminals when done
```

---

## ✅ Ready to Launch!

Everything is set up. Just run:

**Windows:**
```
Double-click: RUN_SYSTEM.bat
```

**PowerShell:**
```powershell
.\RUN_SYSTEM.ps1
```

**Linux/Mac:**
```bash
./run_system.sh
```

---

## 💡 Pro Tips

1. **Pin to Taskbar** - Windows: Right-click bat file > Create shortcut
2. **Desktop Shortcut** - Create shortcut to launcher on desktop
3. **Quick Access** - Add to Windows Quick Access
4. **Keep Running** - Don't close terminals while using system
5. **Multiple Models** - Restart system to switch models

---

**System is ready to launch!** 🚀
