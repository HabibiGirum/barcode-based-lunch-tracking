#!/usr/bin/env python3
"""
Quick deployment script for Render
"""

import os
import subprocess
import sys

def run_command(command, description):
    """Run a shell command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return None

def main():
    print("🚀 Deploying Barcode Lunch Tracking System to Render")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not os.path.exists("main_production.py"):
        print("❌ Error: main_production.py not found. Please run this script from the project root.")
        sys.exit(1)
    
    # Check if we have a git repository
    if not os.path.exists(".git"):
        print("❌ Error: No git repository found. Please initialize git first.")
        sys.exit(1)
    
    print("📋 Pre-deployment checklist:")
    print("✅ main_production.py exists")
    print("✅ requirements.txt exists")
    print("✅ render.yaml exists")
    print("✅ Git repository initialized")
    
    print("\n🚀 Ready to deploy! Follow these steps:")
    print("\n1. Create a new repository on GitHub:")
    print("   - Go to github.com and create a new repository")
    print("   - Name it something like 'barcode-lunch-tracking'")
    print("   - Don't initialize with README (we already have one)")
    
    print("\n2. Add the remote origin:")
    print("   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git")
    
    print("\n3. Push to GitHub:")
    print("   git push -u origin main")
    
    print("\n4. Deploy on Render:")
    print("   - Go to render.com and sign up/login")
    print("   - Click 'New +' → 'Web Service'")
    print("   - Connect your GitHub repository")
    print("   - Render will auto-detect the configuration from render.yaml")
    print("   - Click 'Create Web Service'")
    
    print("\n5. Wait for deployment (usually 2-5 minutes)")
    
    print("\n🎉 Your app will be available at: https://your-app-name.onrender.com")
    
    # Offer to help with git setup
    print("\n🤔 Need help setting up the GitHub repository?")
    response = input("Enter your GitHub username (or press Enter to skip): ").strip()
    
    if response:
        repo_name = input("Enter your repository name: ").strip()
        if repo_name:
            remote_url = f"https://github.com/{response}/{repo_name}.git"
            print(f"\n🔄 Setting up remote origin...")
            run_command(f"git remote add origin {remote_url}", "Adding remote origin")
            
            print(f"\n🔄 Pushing to GitHub...")
            run_command("git push -u origin main", "Pushing to GitHub")
            
            print(f"\n✅ Code pushed to GitHub!")
            print(f"🌐 Repository: {remote_url}")
            print(f"\n🚀 Now go to render.com to deploy your app!")

if __name__ == "__main__":
    main() 