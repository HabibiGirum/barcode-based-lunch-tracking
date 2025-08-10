#!/usr/bin/env python3
"""
Simple test version of the lunch tracking system
"""

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import uvicorn

app = FastAPI(title="Lunch Tracking System", version="1.0.0")

# Mount static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Home page with QR scanner"""
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/test")
async def test():
    return {"message": "Hello World!"}

if __name__ == "__main__":
    print("🍽️  Starting Simple Lunch Tracking System...")
    print("📱 Open your browser and go to: http://localhost:8001")
    print("🧪 Test endpoint: http://localhost:8001/test")
    print("-" * 50)
    
    uvicorn.run(
        "test_simple:app",
        host="0.0.0.0",
        port=8001,
        reload=True,
        log_level="info"
    ) 