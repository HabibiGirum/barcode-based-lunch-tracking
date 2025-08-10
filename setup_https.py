#!/usr/bin/env python3
"""
Setup script to generate SSL certificates for HTTPS mobile access
"""

import os
import subprocess
import sys

def generate_ssl_certificates():
    """Generate self-signed SSL certificates for HTTPS"""
    print("🔒 Generating SSL certificates for HTTPS access...")
    
    # Check if OpenSSL is available
    try:
        subprocess.run(["openssl", "version"], check=True, capture_output=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ OpenSSL not found. Please install OpenSSL first:")
        print("   macOS: brew install openssl")
        print("   Ubuntu/Debian: sudo apt-get install openssl")
        print("   Windows: Download from https://slproweb.com/products/Win32OpenSSL.html")
        return False
    
    # Generate private key
    print("📝 Generating private key...")
    key_cmd = [
        "openssl", "genrsa", "-out", "key.pem", "2048"
    ]
    subprocess.run(key_cmd, check=True)
    
    # Generate certificate
    print("📜 Generating SSL certificate...")
    cert_cmd = [
        "openssl", "req", "-new", "-x509", "-key", "key.pem", 
        "-out", "cert.pem", "-days", "365", "-subj",
        "/C=US/ST=State/L=City/O=Organization/CN=localhost"
    ]
    subprocess.run(cert_cmd, check=True)
    
    print("✅ SSL certificates generated successfully!")
    print("   - key.pem (private key)")
    print("   - cert.pem (certificate)")
    return True

def main():
    print("🔐 HTTPS Setup for Mobile Camera Access")
    print("=" * 50)
    
    if generate_ssl_certificates():
        print("\n🎉 Setup complete! Now you can:")
        print("1. Run: python main_https.py")
        print("2. Access from phone: https://192.168.0.100:8001")
        print("3. Camera will work on mobile devices!")
        print("\n⚠️  Note: You'll see a security warning on your phone")
        print("   Click 'Advanced' → 'Proceed to 192.168.0.100 (unsafe)'")
    else:
        print("\n❌ Setup failed. Please check the error messages above.")

if __name__ == "__main__":
    main() 