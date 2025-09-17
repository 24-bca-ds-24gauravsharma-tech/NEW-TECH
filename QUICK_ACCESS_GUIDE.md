# 🚀 SEC-PRO Portfolio - Quick Access Guide

## ✅ System Status: RUNNING
Both your frontend and backend servers are currently running!

## 🌐 Correct URLs to Access

### **Portfolio Website**
```
http://localhost:8000/index.html
```
OR
```
http://localhost:8000/
```

### **Admin Panel**
```
http://localhost:8000/admin.html
```

### **Projects Page**
```
http://localhost:8000/projects.html
```

### **Backend API**
```
http://localhost:5000/
```

## 🔍 Common 404 Error Causes & Solutions

### 1. **Wrong URL Format**
❌ **Don't use:**
- `http://localhost:8000` (without trailing slash or filename)
- `localhost:8000` (missing http://)
- `127.0.0.1:8000` (use localhost instead)

✅ **Use instead:**
- `http://localhost:8000/index.html`
- `http://localhost:8000/admin.html`
- `http://localhost:8000/projects.html`

### 2. **Server Not Running**
If you get 404 errors, make sure both servers are running:

**Check if servers are running:**
```bash
python diagnose.py
```

**Start servers manually:**
```bash
# Terminal 1 - Backend
cd backend
python app.py

# Terminal 2 - Frontend
python -m http.server 8000
```

**Or use the startup script:**
```bash
.\start.bat
```

### 3. **Port Conflicts**
If port 8000 or 5000 is busy:
- Close other applications using those ports
- Or use different ports:
```bash
python -m http.server 8080  # Use port 8080 instead
```

### 4. **File Path Issues**
Make sure you're in the correct directory:
```bash
cd C:\Users\GAURAV\WARP-AI\SEC-PRO
dir  # Should show index.html, admin.html, etc.
```

## 🛠 Quick Troubleshooting Steps

1. **Open Command Prompt/PowerShell**
2. **Navigate to project directory:**
   ```bash
   cd C:\Users\GAURAV\WARP-AI\SEC-PRO
   ```
3. **Run diagnostic:**
   ```bash
   python diagnose.py
   ```
4. **If servers aren't running, choose option 3 to start both**
5. **Access via browser:**
   - Portfolio: http://localhost:8000/index.html
   - Admin Panel: http://localhost:8000/admin.html

## 🖥 Browser Testing

Try opening these URLs in your browser:

1. **Main Portfolio:**
   - Copy: `http://localhost:8000/index.html`
   - Paste in browser address bar
   - Should show your portfolio homepage

2. **Admin Panel:**
   - Copy: `http://localhost:8000/admin.html`
   - Paste in browser address bar  
   - Should show login screen
   - Login: admin / admin123

3. **Projects Page:**
   - Copy: `http://localhost:8000/projects.html`
   - Paste in browser address bar
   - Should show projects showcase

## 🔄 If Still Getting 404 Errors

1. **Clear browser cache:**
   - Press Ctrl+F5 or Ctrl+Shift+R
   - Or try private/incognito mode

2. **Try a different browser:**
   - Chrome, Firefox, Edge, Safari

3. **Check Windows Firewall:**
   - Make sure Python is allowed through firewall

4. **Restart servers:**
   ```bash
   # Stop any running servers (Ctrl+C)
   # Then restart:
   python diagnose.py
   # Choose option 3 (Start Both Servers)
   ```

## 📱 Mobile Access

If testing on mobile device on same network:
1. Find your computer's IP address:
   ```bash
   ipconfig
   ```
2. Use your IP instead of localhost:
   ```
   http://192.168.1.XXX:8000/index.html
   ```

## ❓ Still Having Issues?

Run this command and share the output:
```bash
python diagnose.py
```

The diagnostic will show exactly what's running and what might be causing the 404 error.

---

**Quick Links:**
- 🏠 [Portfolio](http://localhost:8000/index.html)
- ⚙️ [Admin Panel](http://localhost:8000/admin.html)
- 📁 [Projects](http://localhost:8000/projects.html)
- 🔧 [API](http://localhost:5000/)

**Default Admin Login:**
- Username: `admin`
- Password: `admin123`