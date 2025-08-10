#!/usr/bin/env python3
"""
Simple startup script for the Lunch Tracking System
"""

import uvicorn
from main import app

if __name__ == "__main__":
    print("🍽️  Starting Lunch Tracking System...")
    print("📱 Open your browser and go to: http://localhost:8001")
    print("🔧 Admin panel: http://localhost:8001/admin")
    print("⏹️  Press Ctrl+C to stop the server")
    print("-" * 50)
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8001,
        reload=True,
        log_level="info"
    ) 