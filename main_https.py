#!/usr/bin/env python3
"""
HTTPS version of the Lunch Tracking System for mobile camera access
"""

from fastapi import FastAPI, Request, HTTPException, Depends, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
import qrcode
import io
import base64
import os
import ssl
from typing import Optional

from database import get_db, engine
from models import Base, User, LunchRecord
from schemas import UserCreate, LunchRecordCreate
from auth import get_current_user, create_access_token, verify_password, get_password_hash

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Lunch Tracking System (HTTPS)", version="1.0.0")

# Mount static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Lunch tracking configuration
LUNCH_COOLDOWN_HOURS = 12  # Can be changed to 24 if needed

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Home page with QR scanner"""
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/admin", response_class=HTMLResponse)
async def admin_panel(request: Request, db: Session = Depends(get_db)):
    """Admin panel to manage users and view lunch records"""
    users = db.query(User).all()
    lunch_records = db.query(LunchRecord).order_by(LunchRecord.timestamp.desc()).limit(50).all()
    now = datetime.utcnow()
    return templates.TemplateResponse("admin.html", {
        "request": request, 
        "users": users, 
        "lunch_records": lunch_records,
        "now": now
    })

@app.post("/create_user")
async def create_user(
    name: str = Form(...),
    email: str = Form(...),
    db: Session = Depends(get_db)
):
    """Create a new user and generate QR code"""
    # Check if user already exists
    existing_user = db.query(User).filter(User.email == email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="User already exists")
    
    # Create user
    user = User(
        name=name,
        email=email,
        is_active=True
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    # Generate QR code
    qr_data = f"user:{user.id}:{user.email}"
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(qr_data)
    qr.make(fit=True)
    
    # Create QR code image
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Save QR code to static directory
    qr_filename = f"user_{user.id}_qr.png"
    qr_path = f"static/barcodes/{qr_filename}"
    img.save(qr_path)
    
    # Update user with QR code path
    user.qr_code_path = qr_filename
    db.commit()
    
    return {"message": "User created successfully", "user_id": user.id, "qr_code": qr_filename}

@app.post("/scan_lunch")
async def scan_lunch(
    user_id: int = Form(...),
    db: Session = Depends(get_db)
):
    """Process lunch scan for a user"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    if not user.is_active:
        raise HTTPException(status_code=400, detail="User account is deactivated")
    
    # Check if user has eaten lunch recently
    now = datetime.utcnow()
    cooldown_time = now - timedelta(hours=LUNCH_COOLDOWN_HOURS)
    
    recent_lunch = db.query(LunchRecord).filter(
        LunchRecord.user_id == user_id,
        LunchRecord.timestamp > cooldown_time
    ).first()
    
    if recent_lunch:
        # User has already eaten lunch within cooldown period
        return {
            "status": "already_eaten",
            "message": f"You already ate lunch at {recent_lunch.timestamp.strftime('%Y-%m-%d %H:%M')}",
            "next_available": (recent_lunch.timestamp + timedelta(hours=LUNCH_COOLDOWN_HOURS)).strftime('%Y-%m-%d %H:%M')
        }
    
    # Record lunch
    lunch_record = LunchRecord(
        user_id=user_id,
        timestamp=now
    )
    db.add(lunch_record)
    db.commit()
    
    return {
        "status": "success",
        "message": f"Lunch recorded successfully for {user.name}",
        "timestamp": now.strftime('%Y-%m-%d %H:%M'),
        "next_available": (now + timedelta(hours=LUNCH_COOLDOWN_HOURS)).strftime('%Y-%m-%d %H:%M')
    }

@app.get("/user/{user_id}/qr")
async def get_user_qr(user_id: int, db: Session = Depends(get_db)):
    """Get QR code for a specific user"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user or not user.qr_code_path:
        raise HTTPException(status_code=404, detail="QR code not found")
    
    return {"qr_code_path": f"/static/barcodes/{user.qr_code_path}"}

@app.post("/toggle_user_status")
async def toggle_user_status(
    user_id: int = Form(...),
    db: Session = Depends(get_db)
):
    """Toggle user active/inactive status"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    user.is_active = not user.is_active
    db.commit()
    
    return {"message": f"User {user.name} is now {'active' if user.is_active else 'inactive'}"}

@app.get("/lunch_status/{user_id}")
async def get_lunch_status(user_id: int, db: Session = Depends(get_db)):
    """Get current lunch status for a user"""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    now = datetime.utcnow()
    cooldown_time = now - timedelta(hours=LUNCH_COOLDOWN_HOURS)
    
    recent_lunch = db.query(LunchRecord).filter(
        LunchRecord.user_id == user_id,
        LunchRecord.timestamp > cooldown_time
    ).first()
    
    if recent_lunch:
        time_remaining = (recent_lunch.timestamp + timedelta(hours=LUNCH_COOLDOWN_HOURS)) - now
        hours = int(time_remaining.total_seconds() // 3600)
        minutes = int((time_remaining.total_seconds() % 3600) // 60)
        
        return {
            "can_eat": False,
            "last_lunch": recent_lunch.timestamp.strftime('%Y-%m-%d %H:%M'),
            "time_remaining": f"{hours}h {minutes}m",
            "next_available": (recent_lunch.timestamp + timedelta(hours=LUNCH_COOLDOWN_HOURS)).strftime('%Y-%m-%d %H:%M')
        }
    else:
        return {
            "can_eat": True,
            "message": "You can eat lunch now!"
        }

if __name__ == "__main__":
    import uvicorn
    print("🔒 Starting Lunch Tracking System with HTTPS...")
    print("📱 Mobile Access: https://192.168.0.100:8001")
    print("💻 Local Access: https://localhost:8001")
    print("⚠️  Note: You'll see a security warning - click 'Advanced' then 'Proceed'")
    print("-" * 60)
    
    uvicorn.run(
        "main_https:app",
        host="0.0.0.0",
        port=8001,
        ssl_keyfile="key.pem",
        ssl_certfile="cert.pem",
        reload=True
    ) 