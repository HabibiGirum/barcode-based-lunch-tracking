#!/usr/bin/env python3
"""
Mobile-friendly startup script for the Lunch Tracking System
"""

import os
import sys

def check_ssl_certificates():
    """Check if SSL certificates exist"""
    return os.path.exists("key.pem") and os.path.exists("cert.pem")

def main():
    print("📱 MOBILE-FRIENDLY LUNCH TRACKING SYSTEM")
    print("=" * 50)
    
    # Check if we're on the same network
    print("🌐 Your computer's IP address: 192.168.0.100")
    print("📱 Make sure your phone is connected to the SAME WiFi network")
    print()
    
    if check_ssl_certificates():
        print("✅ SSL certificates found!")
        print("🚀 Starting HTTPS server...")
        print()
        print("📱 On your phone, open:")
        print("   https://192.168.0.100:8001")
        print()
        print("⚠️  You'll see a security warning:")
        print("   1. Click 'Advanced'")
        print("   2. Click 'Proceed to 192.168.0.100 (unsafe)'")
        print("   3. Camera access will work!")
        print()
        
        # Start the HTTPS server
        os.system("python main_https.py")
        
    else:
        print("❌ SSL certificates not found!")
        print("🔐 Please run the setup first:")
        print("   python setup_https.py")
        print()
        print("Or use the simple HTTP method:")
        print("   python main.py")
        print("   Then access from phone: http://192.168.0.100:8001")
        print("   (Note: Camera may not work on some devices)")

if __name__ == "__main__":
    main() 