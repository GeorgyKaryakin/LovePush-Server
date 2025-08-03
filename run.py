#!/usr/bin/env python3
"""
LovePush - Quick Start Script

This script helps you quickly set up and run the LovePush bot.
"""

import os
import sys
import subprocess
import shutil

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 9):
        print("❌ Error: Python 3.9 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'aiogram',
        'python-dotenv',
        'schedule'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package} is installed")
        except ImportError:
            missing_packages.append(package)
            print(f"❌ {package} is missing")
    
    if missing_packages:
        print(f"\nInstalling missing packages: {', '.join(missing_packages)}")
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install'] + missing_packages)
            print("✅ All packages installed successfully")
        except subprocess.CalledProcessError:
            print("❌ Failed to install packages")
            return False
    
    return True

def check_env_file():
    """Check if .env file exists and has required variables"""
    if not os.path.exists('.env'):
        print("❌ .env file not found")
        print("Creating .env file from template...")
        
        if os.path.exists('env_example.txt'):
            shutil.copy('env_example.txt', '.env')
            print("✅ .env file created from template")
            print("⚠️  Please edit .env file and add your bot token")
            return False
        else:
            print("❌ env_example.txt not found")
            return False
    
    # Check if BOT_TOKEN is set
    with open('.env', 'r') as f:
        content = f.read()
        if 'BOT_TOKEN=your_bot_token_here' in content or 'BOT_TOKEN=' not in content:
            print("⚠️  Please set your bot token in .env file")
            return False
    
    print("✅ .env file is configured")
    return True

def create_database():
    """Create database if it doesn't exist"""
    try:
        from bot.utils.database import Database
        db = Database()
        print("✅ Database initialized")
        return True
    except Exception as e:
        print(f"❌ Database initialization failed: {e}")
        return False

def main():
    """Main function"""
    print("🚀 LovePush Bot - Quick Start")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        return
    
    # Check dependencies
    if not check_dependencies():
        return
    
    # Check environment
    if not check_env_file():
        print("\n📝 Setup Instructions:")
        print("1. Edit .env file and add your bot token")
        print("2. Run this script again")
        return
    
    # Create database
    if not create_database():
        return
    
    print("\n✅ All checks passed!")
    print("🚀 Starting LovePush bot...")
    print("Press Ctrl+C to stop")
    
    # Start the bot
    try:
        from bot.main import main as bot_main
        import asyncio
        asyncio.run(bot_main())
    except KeyboardInterrupt:
        print("\n👋 Bot stopped by user")
    except Exception as e:
        print(f"\n❌ Error starting bot: {e}")

if __name__ == "__main__":
    main() 