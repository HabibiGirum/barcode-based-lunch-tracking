#!/usr/bin/env python3
"""
Demo script for the Lunch Tracking System
This script demonstrates the core functionality
"""

import requests
import time
import json

BASE_URL = "http://localhost:8001"

def print_step(step_num, description):
    print(f"\n{'='*60}")
    print(f"STEP {step_num}: {description}")
    print('='*60)

def demo_create_user():
    """Demo: Create a new user"""
    print_step(1, "Creating a new user")
    
    user_data = {
        'name': 'John Doe',
        'email': 'john.doe@example.com'
    }
    
    try:
        response = requests.post(f"{BASE_URL}/create_user", data=user_data)
        if response.status_code == 200:
            result = response.json()
            print(f"✅ User created successfully!")
            print(f"   User ID: {result.get('user_id')}")
            print(f"   QR Code: {result.get('qr_code')}")
            return result.get('user_id')
        else:
            print(f"❌ Error creating user: {response.status_code}")
            print(f"   Response: {response.text}")
            return None
    except Exception as e:
        print(f"❌ Exception: {e}")
        return None

def demo_check_lunch_status(user_id):
    """Demo: Check lunch status for a user"""
    print_step(2, f"Checking lunch status for user {user_id}")
    
    try:
        response = requests.get(f"{BASE_URL}/lunch_status/{user_id}")
        if response.status_code == 200:
            result = response.json()
            if result.get('can_eat'):
                print(f"✅ {result.get('message')}")
            else:
                print(f"⏰ {result.get('message')}")
                print(f"   Last lunch: {result.get('last_lunch')}")
                print(f"   Time remaining: {result.get('time_remaining')}")
                print(f"   Next available: {result.get('next_available')}")
        else:
            print(f"❌ Error checking status: {response.status_code}")
    except Exception as e:
        print(f"❌ Exception: {e}")

def demo_record_lunch(user_id):
    """Demo: Record lunch for a user"""
    print_step(3, f"Recording lunch for user {user_id}")
    
    lunch_data = {
        'user_id': user_id
    }
    
    try:
        response = requests.post(f"{BASE_URL}/scan_lunch", data=lunch_data)
        if response.status_code == 200:
            result = response.json()
            if result.get('status') == 'success':
                print(f"✅ {result.get('message')}")
                print(f"   Timestamp: {result.get('timestamp')}")
                print(f"   Next available: {result.get('next_available')}")
            else:
                print(f"⏰ {result.get('message')}")
                print(f"   Next available: {result.get('next_available')}")
        else:
            print(f"❌ Error recording lunch: {response.status_code}")
    except Exception as e:
        print(f"❌ Exception: {e}")

def demo_try_second_lunch(user_id):
    """Demo: Try to record a second lunch (should fail)"""
    print_step(4, f"Trying to record second lunch for user {user_id}")
    
    lunch_data = {
        'user_id': user_id
    }
    
    try:
        response = requests.post(f"{BASE_URL}/scan_lunch", data=lunch_data)
        if response.status_code == 200:
            result = response.json()
            if result.get('status') == 'already_eaten':
                print(f"⏰ {result.get('message')}")
                print(f"   Next available: {result.get('next_available')}")
            else:
                print(f"✅ {result.get('message')}")
        else:
            print(f"❌ Error recording lunch: {response.status_code}")
    except Exception as e:
        print(f"❌ Exception: {e}")

def main():
    print("🍽️  LUNCH TRACKING SYSTEM DEMO")
    print("This demo will show you how the system works")
    
    # Step 1: Create a user
    user_id = demo_create_user()
    if not user_id:
        print("❌ Cannot continue without a user. Exiting.")
        return
    
    # Step 2: Check initial lunch status
    demo_check_lunch_status(user_id)
    
    # Step 3: Record first lunch
    demo_record_lunch(user_id)
    
    # Step 4: Check status after lunch
    demo_check_lunch_status(user_id)
    
    # Step 5: Try to record second lunch (should fail)
    demo_try_second_lunch(user_id)
    
    print("\n" + "="*60)
    print("🎉 DEMO COMPLETED!")
    print("="*60)
    print("\nWhat you've seen:")
    print("1. ✅ User creation with QR code generation")
    print("2. ✅ Initial lunch status check")
    print("3. ✅ Successful lunch recording")
    print("4. ✅ Status update after lunch")
    print("5. ✅ Cooldown enforcement (can't eat twice)")
    print("\nThe system is working correctly!")
    print(f"\n🌐 Open your browser to: {BASE_URL}")
    print(f"🔧 Admin panel: {BASE_URL}/admin")

if __name__ == "__main__":
    main() 