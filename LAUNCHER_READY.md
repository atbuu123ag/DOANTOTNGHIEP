# ✅ One-Click Launcher Created!

## 🎯 What Was Created

Three launcher files to run your complete deepfake detection system with ONE click:

---

## 📁 Launcher Files

### **1. Windows - RUN_SYSTEM.bat** ⭐ (Recommended for Windows)
**File:** `e:\DOANTOTNGHIEP\RUN_SYSTEM.bat`

**How to use:**
1. Double-click the file
2. System starts automatically
3. Browser opens frontend

### **2. PowerShell - RUN_SYSTEM.ps1** (Alternative for Windows)
**File:** `e:\DOANTOTNGHIEP\RUN_SYSTEM.ps1`

**How to use:**
```powershell
.\RUN_SYSTEM.ps1
```

### **3. Linux/Mac - run_system.sh** (For Linux/Mac)
**File:** `e:\DOANTOTNGHIEP\run_system.sh`

**How to use:**
```bash
chmod +x run_system.sh
./run_system.sh
```

---

## 🚀 What Happens When You Click

The launcher automatically:

1. ✅ Checks Python is installed
2. ✅ Verifies trained model exists
3. ✅ Checks dataset structure
4. ✅ Starts backend server (port 5000)
5. ✅ Starts frontend server (port 8000)
6. ✅ Opens browser with frontend
7. ✅ Shows instructions

---

## 📊 Before vs After

### **Before:**
```
Manual steps needed:
1. Open terminal
2. Activate venv
3. Run backend
4. Open another terminal
5. Run frontend
6. Open browser manually
7. Navigate to URL
```

### **After:**
```
Just run the launcher file:
Double-click RUN_SYSTEM.bat
✓ Everything starts automatically
✓ Browser opens automatically
✓ Ready to use in seconds
```

---

## 🎯 Quick Usage

### **Windows Users (Easiest)**

**Option 1: File Explorer**
```
1. Open: e:\DOANTOTNGHIEP\
2. Double-click: RUN_SYSTEM.bat
3. Done! System starts automatically
```

**Option 2: Command Prompt**
```
cd e:\DOANTOTNGHIEP
RUN_SYSTEM.bat
```

**Option 3: Right-click > Send to Desktop (Create Shortcut)**
```
Then double-click shortcut anytime
```

---

## 🌐 What You'll See

**Two Terminal Windows:**
- Terminal 1: Backend server running
- Terminal 2: Frontend server running

**Browser Window:**
- Automatically opens with frontend
- Ready to upload images

---

## 📸 System is Ready to Use

Once started, you can:

1. **Upload an image** (JPG/PNG)
2. **Click "Analyze Image"**
3. **See prediction:** REAL or DEEPFAKE
4. **View confidence percentage**

---

## ⏹️ How to Stop

**Press Ctrl+C in each terminal** or **close the windows**

```
Ctrl+C → Stops backend/frontend
Close window → Closes the terminal
```

---

## 🔗 System URLs

| Service | URL |
|---------|-----|
| Frontend | http://localhost:8000 |
| Backend API | http://localhost:5000 |
| Upload Image | http://localhost:5000/api/predict |

---

## 📋 Files Summary

| File | Purpose | Location |
|------|---------|----------|
| **RUN_SYSTEM.bat** | Windows launcher | Root directory |
| **RUN_SYSTEM.ps1** | PowerShell launcher | Root directory |
| **run_system.sh** | Linux/Mac launcher | Root directory |
| Backend | Flask API | deepfake_detector/backend/ |
| Frontend | Web interface | deepfake_detector/frontend/ |
| Model | Trained AI model | deepfake_detector/models/ |

---

## ✨ Features

✅ **One-Click Startup** - No manual commands needed  
✅ **Health Checks** - Verifies everything is ready  
✅ **Auto Browser** - Opens frontend automatically  
✅ **Clear Instructions** - Shows what to do next  
✅ **Error Detection** - Warns if model missing  
✅ **Cross-Platform** - Works on Windows/Mac/Linux  
✅ **Color Output** - Easy to read status messages  

---

## 🎯 Next Steps

### **Step 1: Run the Launcher**
```
Double-click: RUN_SYSTEM.bat (Windows)
Or run: ./run_system.sh (Linux/Mac)
```

### **Step 2: Wait for System to Start**
- Backend server starts (3 seconds)
- Frontend server starts (2 seconds)
- Browser opens automatically

### **Step 3: Use the System**
- Upload image
- Click "Analyze Image"
- View result

### **Step 4: Done!**
- System is working with your trained model
- No additional setup needed

---

## 💡 Pro Tips

1. **Desktop Shortcut** - Create shortcut to RUN_SYSTEM.bat for quick access
2. **Taskbar Pin** - Pin to Windows taskbar for one-click access
3. **Keep Terminals Open** - Don't close windows while using system
4. **First Time Wait** - Takes 3-5 seconds to fully start
5. **Port Conflicts** - If error on startup, another app is using port 5000 or 8000

---

## 📚 Documentation

See detailed guide: [LAUNCHER_GUIDE.md](e:\DOANTOTNGHIEP\LAUNCHER_GUIDE.md)

---

**Everything is set up!** 🎉

**Just double-click RUN_SYSTEM.bat and your system launches instantly!**
