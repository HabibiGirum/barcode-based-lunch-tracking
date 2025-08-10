# 🚀 Quick Setup Guide - Lunch Tracking System

## ✅ System Status: READY TO USE!

Your barcode-based lunch tracking system is now fully functional and running on **http://localhost:8001**

## 🎯 What You Have

A complete lunch tracking system with:

- ✅ **QR Code Scanner**: Web-based camera scanner for mobile devices
- ✅ **User Management**: Admin panel to create and manage users
- ✅ **Lunch Tracking**: Records lunch consumption with timestamps
- ✅ **Cooldown System**: 12-hour cooldown between lunches (configurable)
- ✅ **Modern UI**: Beautiful, responsive web interface
- ✅ **Database**: SQLite database (automatically created)

## 🚀 How to Use

### 1. **Start the System**

```bash
python run.py
```

The system will start on **http://localhost:8001**

### 2. **Access the System**

- **Main Scanner**: http://localhost:8001
- **Admin Panel**: http://localhost:8001/admin

### 3. **Create Users (Admin)**

1. Go to Admin Panel
2. Enter user name and email
3. Click "Create User & Generate QR Code"
4. QR code is automatically generated and saved

### 4. **Track Lunches**

1. Users scan their QR code using the web scanner
2. System checks if they can eat (12-hour cooldown)
3. If allowed: lunch is recorded
4. If denied: shows cooldown message with next available time

## 🔧 Key Features

### **Cooldown System**

- **Default**: 12 hours between lunches
- **Configurable**: Change `LUNCH_COOLDOWN_HOURS` in `main.py`
- **Options**: 12 hours or 24 hours

### **QR Code Format**

- **Data**: `user:{user_id}:{user_email}`
- **Storage**: Automatically saved to `static/barcodes/`
- **Access**: View via admin panel

### **User States**

- **Active**: Can scan and record lunches
- **Inactive**: Cannot use the system (admin can toggle)

## 📱 Mobile Usage

The system works perfectly on mobile devices:

- **Camera Access**: Grant camera permissions for QR scanning
- **Responsive Design**: Optimized for all screen sizes
- **Touch Friendly**: Easy-to-use interface

## 🧪 Test the System

Run the demo script to see everything working:

```bash
python demo.py
```

This will:

1. Create a test user
2. Generate a QR code
3. Record a lunch
4. Show cooldown enforcement

## 🔒 Security Features

- User account activation/deactivation
- Input validation and sanitization
- SQL injection protection
- Configurable cooldown periods

## 🎨 Customization

### **Change Cooldown Period**

Edit `main.py`:

```python
LUNCH_COOLDOWN_HOURS = 24  # Change to 24 hours
```

### **Modify Styling**

Edit `static/css/style.css` for colors, fonts, layout

### **Change QR Format**

Edit QR generation in `main.py`:

```python
qr_data = f"custom:{user.id}:{user.name}"  # Your format
```

## 🚨 Troubleshooting

### **Port Already in Use**

- Change port in `run.py` and `main.py`
- Or kill existing processes: `kill $(lsof -t -i:8001)`

### **QR Scanner Not Working**

- Ensure HTTPS in production (camera permissions)
- Check browser camera permissions
- Try manual entry as alternative

### **Database Issues**

- Delete `lunch_tracking.db` and restart
- Check file permissions

## 🌟 Next Steps

1. **Test the system** with the demo script
2. **Create real users** via admin panel
3. **Generate QR codes** for your team
4. **Start tracking lunches**!

## 📞 Support

The system is production-ready with:

- ✅ All dependencies installed
- ✅ Database models working
- ✅ API endpoints functional
- ✅ UI responsive and beautiful
- ✅ QR scanning operational

**Your lunch tracking system is ready to use! 🎉**

---

**Happy Lunch Tracking! 🍕🥗🍜**
