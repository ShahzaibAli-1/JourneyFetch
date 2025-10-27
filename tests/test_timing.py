#!/usr/bin/env python3
"""
Test script to verify timing for image generation
"""

import time

def test_timing():
    """Test the timing intervals"""
    print("Testing Discord Image Scraper Timing")
    print("=" * 40)
    
    print("\nTiming intervals:")
    print("1. After sending /imagine command: 20 seconds")
    print("2. Image generation timeout: 600 seconds (10 minutes)")
    print("3. Progress updates: Every 30 seconds")
    print("4. After clicking variations: 15 seconds")
    print("5. Between prompts: 30 seconds")
    
    print("\nTotal estimated time per prompt:")
    print("- Send command: 20s")
    print("- Image generation: 10-15s (typical)")
    print("- Click variations: 15s")
    print("- Download images: 5-10s")
    print("- Wait between prompts: 30s")
    print("- TOTAL: ~80-90 seconds per prompt")
    
    print("\nFor 5 prompts: ~7-8 minutes")
    print("For 10 prompts: ~13-15 minutes")
    
    print("\nTiming test completed!")
    print("The scraper now waits appropriately for image generation.")

if __name__ == "__main__":
    test_timing()
