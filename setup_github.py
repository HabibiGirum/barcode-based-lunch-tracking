#!/usr/bin/env python3
"""
GitHub setup script for deployment
"""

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
    print("🚀 Setting up GitHub repository for deployment")
    print("=" * 50)
    
    print("\n📋 Before running this script:")
    print("1. Create a new repository on GitHub named 'barcode-lunch-tracking'")
    print("2. Make it PUBLIC (required for free hosting)")
    print("3. Don't initialize with README")
    
    print("\n🤔 Ready to continue?")
    response = input("Enter your GitHub username: ").strip()
    
    if not response:
        print("❌ Username required. Exiting.")
        sys.exit(1)
    
    username = response
    repo_name = "barcode-lunch-tracking"
    remote_url = f"https://github.com/{username}/{repo_name}.git"
    
    print(f"\n🔗 Repository URL: {remote_url}")
    
    # Check if remote already exists
    result = subprocess.run("git remote -v", shell=True, capture_output=True, text=True)
    if "origin" in result.stdout:
        print("⚠️  Remote 'origin' already exists. Removing it...")
        run_command("git remote remove origin", "Removing existing origin")
    
    # Add new remote
    print(f"\n🔄 Adding remote origin...")
    if run_command(f"git remote add origin {remote_url}", "Adding remote origin"):
        print(f"✅ Remote origin added: {remote_url}")
        
        # Push to GitHub
        print(f"\n🔄 Pushing to GitHub...")
        if run_command("git push -u origin main", "Pushing to GitHub"):
            print(f"✅ Code pushed to GitHub successfully!")
            print(f"🌐 Repository: https://github.com/{username}/{repo_name}")
            
            print(f"\n🎉 Next steps:")
            print(f"1. Go to render.com")
            print(f"2. Sign up/Login with GitHub")
            print(f"3. Click 'New +' → 'Web Service'")
            print(f"4. Connect your repository: {repo_name}")
            print(f"5. Render will auto-detect configuration from render.yaml")
            print(f"6. Click 'Create Web Service'")
            print(f"7. Wait 2-5 minutes for deployment")
            print(f"8. Your app will be live at: https://{repo_name}.onrender.com")
        else:
            print("❌ Failed to push to GitHub. Please check your repository setup.")
    else:
        print("❌ Failed to add remote origin.")

if __name__ == "__main__":
    main() 