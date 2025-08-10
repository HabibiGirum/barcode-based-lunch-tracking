# 🍽️ Lunch Tracking System

A barcode-based lunch tracking system built with Python, FastAPI, and a modern web UI. Users can scan QR codes to track their lunch consumption with a configurable cooldown period.

## ✨ Features

- **QR Code Generation**: Automatically generates unique QR codes for each user
- **Lunch Tracking**: Records lunch consumption with timestamp
- **Cooldown System**: Configurable 12-hour (or 24-hour) cooldown between lunches
- **User Management**: Admin panel to create, activate, and deactivate users
- **Real-time Status**: Check if a user can eat lunch or if they're in cooldown
- **Modern UI**: Beautiful, responsive web interface with QR scanner
- **Manual Entry**: Alternative to QR scanning for manual user ID entry

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone or download the project files**

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**

   ```bash
   python main.py
   ```

4. **Open your browser**
   Navigate to `http://localhost:8000`

## 📱 How It Works

### For Users

1. **Get Your QR Code**: Admin creates your account and generates a unique QR code
2. **Scan at Lunch**: Use the web scanner to scan your QR code when eating lunch
3. **Status Check**: System tells you if you can eat or if you're in cooldown
4. **Wait Period**: After eating, you must wait 12 hours before your next lunch

### For Admins

1. **Create Users**: Add new users with name and email
2. **Generate QR Codes**: System automatically creates QR codes for each user
3. **Manage Users**: Activate/deactivate user accounts
4. **Monitor Usage**: View lunch records and user statistics

## 🔧 Configuration

### Cooldown Period

The lunch cooldown period is configurable in `main.py`:

```python
LUNCH_COOLDOWN_HOURS = 12  # Change to 24 for 24-hour cooldown
```

### Database

The system uses SQLite by default. To use PostgreSQL or MySQL, modify `database.py`:

```python
# For PostgreSQL
SQLALCHEMY_DATABASE_URL = "postgresql://user:password@localhost/dbname"

# For MySQL
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://user:password@localhost/dbname"
```

## 📁 Project Structure

```
lunch-tracking-system/
├── main.py              # FastAPI application
├── database.py          # Database configuration
├── models.py            # SQLAlchemy models
├── schemas.py           # Pydantic schemas
├── auth.py              # Authentication utilities
├── requirements.txt     # Python dependencies
├── README.md           # This file
├── templates/          # HTML templates
│   ├── index.html      # Main scanner page
│   └── admin.html      # Admin panel
├── static/             # Static files
│   ├── css/            # Stylesheets
│   │   └── style.css   # Main CSS
│   ├── js/             # JavaScript files
│   └── barcodes/       # Generated QR codes
└── lunch_tracking.db   # SQLite database (created automatically)
```

## 🎯 API Endpoints

### Public Endpoints

- `GET /` - Main scanner page
- `GET /admin` - Admin panel
- `POST /scan_lunch` - Process lunch scan
- `GET /lunch_status/{user_id}` - Check user's lunch status

### Admin Endpoints

- `POST /create_user` - Create new user and generate QR code
- `POST /toggle_user_status` - Activate/deactivate user
- `GET /user/{user_id}/qr` - Get user's QR code

## 🔒 Security Features

- User account activation/deactivation
- Configurable cooldown periods
- Input validation and sanitization
- SQL injection protection via SQLAlchemy

## 🎨 Customization

### Styling

Modify `static/css/style.css` to customize the appearance:

- Color scheme
- Layout spacing
- Typography
- Responsive breakpoints

### QR Code Format

The QR code data format is: `user:{user_id}:{user_email}`

To change this format, modify the QR generation in `main.py`:

```python
qr_data = f"user:{user.id}:{user.email}"  # Customize this format
```

## 🚀 Deployment

### Production Considerations

1. **Database**: Use PostgreSQL or MySQL instead of SQLite
2. **Security**: Change the JWT secret key in `auth.py`
3. **HTTPS**: Enable SSL/TLS for production
4. **Environment Variables**: Use `.env` file for configuration
5. **Process Manager**: Use Gunicorn or uvicorn with a process manager

### Docker Deployment

```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 🐛 Troubleshooting

### Common Issues

1. **QR Scanner Not Working**

   - Ensure camera permissions are granted
   - Check if HTTPS is required (some browsers require it for camera access)

2. **Database Errors**

   - Delete `lunch_tracking.db` and restart the application
   - Check file permissions in the project directory

3. **Port Already in Use**
   - Change the port in `main.py` or kill the process using port 8000

### Logs

The application logs to the console. For production, consider adding proper logging configuration.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

If you encounter any issues or have questions:

1. Check the troubleshooting section
2. Review the code comments
3. Create an issue in the repository

---

**Happy Lunch Tracking! 🍕🥗🍜**
