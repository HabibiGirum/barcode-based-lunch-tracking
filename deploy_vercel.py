#!/usr/bin/env python3
"""
Vercel Deployment Script for Barcode App
This script helps automate the deployment process to Vercel.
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
    
    # Check if vercel CLI is available
    if not run_command("vercel --version", "Checking Vercel CLI"):
        print("⚠️  Vercel CLI not found. Installing...")
        if not run_command("npm install -g vercel", "Installing Vercel CLI"):
            print("❌ Failed to install Vercel CLI. Please install Node.js and npm first.")
            return False
    
    return True

def setup_git():
    """Set up git repository if not already done"""
    if not Path(".git").exists():
        print("📁 Initializing Git repository...")
        if not run_command("git init", "Initializing Git"):
            return False
        
        if not run_command("git add .", "Adding files to Git"):
            return False
        
        if not run_command('git commit -m "Initial commit"', "Making initial commit"):
            return False
        
        print("⚠️  Please add a remote origin and push to GitHub:")
        print("   git remote add origin <your-github-repo-url>")
        print("   git push -u origin main")
    else:
        print("✅ Git repository already exists")
    
    return True

def deploy_to_vercel():
    """Deploy to Vercel"""
    print("🚀 Deploying to Vercel...")
    
    # Check if already logged in
    if not run_command("vercel whoami", "Checking Vercel login status"):
        print("🔐 Please log in to Vercel:")
        if not run_command("vercel login", "Logging into Vercel"):
            return False
    
    # Deploy
    if not run_command("vercel --prod", "Deploying to Vercel"):
        return False
    
    print("✅ Deployment completed!")
    return True

def main():
    """Main deployment function"""
    print("🚀 Vercel Deployment Script for Barcode App")
    print("=" * 50)
    
    # Check prerequisites
    if not check_prerequisites():
        sys.exit(1)
    
    # Setup git
    if not setup_git():
        sys.exit(1)
    
    # Deploy to Vercel
    if not deploy_to_vercel():
        sys.exit(1)
    
    print("\n🎉 Deployment completed successfully!")
    print("\n📋 Next steps:")
    print("1. Go to your Vercel dashboard to get your app URL")
    print("2. Set up GitHub Actions for automatic deployment:")
    print("   - Add VERCEL_TOKEN, ORG_ID, and PROJECT_ID secrets")
    print("   - Push to main branch to trigger deployment")
    print("3. Your app will be available at: https://your-project.vercel.app")

if __name__ == "__main__":
    main() 