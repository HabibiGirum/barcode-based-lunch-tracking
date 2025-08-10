#!/usr/bin/env python3
"""
Simple Deployment Script for Barcode App
Deploy to Vercel, Railway, or Render with one command
"""

import os
import subprocess
import sys
from pathlib import Path

def run_command(command, description):
    """Run a shell command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed:")
        print(f"Error: {e.stderr}")
        return None

def check_prerequisites():
    """Check if required tools are installed"""
    print("🔍 Checking prerequisites...")
    
    # Check if git is available
    if not run_command("git --version", "Checking Git"):
        print("❌ Git is not installed. Please install Git first.")
        return False
    
    return True

def deploy_to_vercel():
    """Deploy to Vercel"""
    print("🚀 Deploying to Vercel...")
    
    # Check if Vercel CLI is available
    if not run_command("vercel --version", "Checking Vercel CLI"):
        print("📦 Installing Vercel CLI...")
        if not run_command("npm install -g vercel", "Installing Vercel CLI"):
            print("❌ Failed to install Vercel CLI. Please install Node.js and npm first.")
            return False
    
    # Check if already logged in
    if not run_command("vercel whoami", "Checking Vercel login status"):
        print("🔐 Please log in to Vercel:")
        if not run_command("vercel login", "Logging into Vercel"):
            return False
    
    # Deploy
    if not run_command("vercel --prod", "Deploying to Vercel"):
        return False
    
    print("✅ Vercel deployment completed!")
    return True

def deploy_to_railway():
    """Deploy to Railway"""
    print("🚂 Deploying to Railway...")
    
    # Check if Railway CLI is available
    if not run_command("railway --version", "Checking Railway CLI"):
        print("📦 Installing Railway CLI...")
        if not run_command("npm install -g @railway/cli", "Installing Railway CLI"):
            print("❌ Failed to install Railway CLI. Please install Node.js and npm first.")
            return False
    
    # Check if already logged in
    if not run_command("railway whoami", "Checking Railway login status"):
        print("🔐 Please log in to Railway:")
        if not run_command("railway login", "Logging into Railway"):
            return False
    
    # Deploy
    if not run_command("railway up", "Deploying to Railway"):
        return False
    
    print("✅ Railway deployment completed!")
    return True

def deploy_to_render():
    """Deploy to Render"""
    print("🎨 Deploying to Render...")
    print("📋 For Render deployment:")
    print("1. Go to https://render.com")
    print("2. Sign up and create a new Web Service")
    print("3. Connect your GitHub repository")
    print("4. Render will auto-deploy on every push")
    print("✅ Render setup completed!")
    return True

def main():
    """Main deployment function"""
    print("🚀 Simple Deployment Script for Barcode App")
    print("=" * 50)
    
    # Check prerequisites
    if not check_prerequisites():
        sys.exit(1)
    
    print("\n🌐 Choose your deployment platform:")
    print("1. Vercel (Recommended - Free, Fast)")
    print("2. Railway (Free, Database included)")
    print("3. Render (Free, Simple setup)")
    print("4. All platforms")
    
    choice = input("\nEnter your choice (1-4): ").strip()
    
    if choice == "1":
        deploy_to_vercel()
    elif choice == "2":
        deploy_to_railway()
    elif choice == "3":
        deploy_to_render()
    elif choice == "4":
        deploy_to_vercel()
        deploy_to_railway()
        deploy_to_render()
    else:
        print("❌ Invalid choice. Please run the script again.")
        sys.exit(1)
    
    print("\n🎉 Deployment process completed!")
    print("\n📋 Next steps:")
    print("1. Check your deployment platform dashboard")
    print("2. Your app will be available at the provided URL")
    print("3. Push to GitHub to trigger automatic deployments")

if __name__ == "__main__":
    main() 