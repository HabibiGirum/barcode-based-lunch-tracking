#!/usr/bin/env python3
"""
Deployment helper script for the Lunch Tracking System
"""

import os
import sys

def check_deployment_files():
    """Check if all required files for deployment are present"""
    required_files = [
        "main_production.py",
        "requirements.txt",
        "database.py",
        "models.py",
        "schemas.py",
        "auth.py",
        "render.yaml"
    ]
    
    required_dirs = [
        "templates",
        "static/css",
        "static/barcodes"
    ]
    
    print("🔍 Checking deployment files...")
    print("=" * 50)
    
    # Check required files
    missing_files = []
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - MISSING")
            missing_files.append(file)
    
    print()
    
    # Check required directories
    missing_dirs = []
    for dir_path in required_dirs:
        if os.path.exists(dir_path):
            print(f"✅ {dir_path}/")
        else:
            print(f"❌ {dir_path}/ - MISSING")
            missing_dirs.append(dir_path)
    
    print()
    
    return len(missing_files) == 0 and len(missing_dirs) == 0

def show_deployment_options():
    """Show available deployment options"""
    print("🚀 DEPLOYMENT OPTIONS")
    print("=" * 50)
    
    print("1. 🚀 Render (Recommended - Easiest)")
    print("   - Free: 750 hours/month")
    print("   - Automatic deployments")
    print("   - Custom domains")
    print("   - Go to: https://render.com")
    print()
    
    print("2. 🌐 Railway (Alternative)")
    print("   - Free: 500 hours/month")
    print("   - Easy deployment")
    print("   - Go to: https://railway.app")
    print()
    
    print("3. ☁️ Heroku (Legacy)")
    print("   - Free tier discontinued")
    print("   - Student accounts available")
    print("   - Go to: https://heroku.com")
    print()

def show_quick_start():
    """Show quick start for Render deployment"""
    print("⚡ QUICK START FOR RENDER")
    print("=" * 50)
    
    print("1. 📁 Push your code to GitHub:")
    print("   git add .")
    print("   git commit -m 'Ready for deployment'")
    print("   git push origin main")
    print()
    
    print("2. 🌐 Go to Render.com and sign up")
    print("3. 🔗 Connect your GitHub repository")
    print("4. ⚙️  Configure service:")
    print("   - Name: lunch-tracking-system")
    print("   - Environment: Python 3")
    print("   - Build: pip install -r requirements.txt")
    print("   - Start: uvicorn main_production:app --host 0.0.0.0 --port $PORT")
    print("5. 🚀 Deploy!")
    print()
    
    print("📱 Your app will be available at:")
    print("   https://your-app-name.onrender.com")
    print()
    
    print("🔒 HTTPS is automatic - camera will work on mobile!")

def main():
    print("🚀 LUNCH TRACKING SYSTEM - DEPLOYMENT HELPER")
    print("=" * 60)
    
    # Check files
    if check_deployment_files():
        print("🎉 All deployment files are ready!")
        print()
        show_deployment_options()
        print()
        show_quick_start()
    else:
        print("❌ Some files are missing. Please fix before deploying.")
        print()
        print("💡 Run this script again after adding missing files.")
        print("📖 See DEPLOYMENT_GUIDE.md for detailed instructions.")

if __name__ == "__main__":
    main() 