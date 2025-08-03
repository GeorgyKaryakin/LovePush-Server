#!/usr/bin/env python3
"""
LovePush - Telegram Bot for Personalized Love Messages

This bot helps couples stay connected by sending personalized messages
when one partner is busy and can't write frequently.

Usage:
    python main.py
"""

import asyncio
import logging
import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from bot.main import main

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nBot stopped by user")
    except Exception as e:
        print(f"Error running bot: {e}")
        sys.exit(1) 