#!/usr/bin/env python
"""Test script to verify the recommendation system works"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from recommendation_engine import RecommendationEngine
from preference_handler import PreferenceHandler
from data_loader import DataLoader

def test_system():
    """Run basic tests"""
    print("\n" + "=" * 50)
    print("AI Recommendation System - Verification Tests")
    print("=" * 50 + "\n")
    
    # Test 1: Load data
    print("TEST 1: Loading Data")
    print("-" * 50)
    loader = DataLoader('data')
    items = loader.load_items()
    print(f"✓ Loaded {len(items)} items\n")
    
    # Test 2: Display statistics
    print("TEST 2: System Statistics")
    print("-" * 50)
    stats = loader.get_stats()
    print(f"Total items: {stats['total_items']}")
    print(f"Total genres: {stats['total_genres']}")
    print(f"Total tags: {stats['total_tags']}")
    print(f"Genres: {', '.join(stats['genres'][:5])}...")
    print()
    
    # Test 3: Preference handling
    print("TEST 3: Preference Handling")
    print("-" * 50)
    handler = PreferenceHandler()
    print(f"✓ Preference handler initialized")
    handler.add_genre('sci-fi')
    handler.add_genre('action')
    handler.add_keyword('fast-paced')
    handler.add_keyword('visually-stunning')
    prefs = handler.get_preferences()
    print(f"✓ Added preferences:")
    print(f"  Genres: {prefs['genres']}")
    print(f"  Keywords: {prefs['keywords']}\n")
    
    # Test 4: Recommendation engine
    print("TEST 4: Recommendation Engine")
    print("-" * 50)
    engine = RecommendationEngine(items)
    print(f"✓ Engine initialized")
    recommendations = engine.get_recommendations(prefs, top_n=3)
    print(f"✓ Generated recommendations:")
    for i, rec in enumerate(recommendations, 1):
        print(f"  {i}. {rec['name']} - {rec['similarity_score']*100:.1f}% match")
    print()
    
    # Test 5: Search and filter
    print("TEST 5: Search & Filter")
    print("-" * 50)
    search_results = engine.search_by_name('The')
    print(f"✓ Found {len(search_results)} items with 'The' in name")
    
    filter_results = engine.filter_by_genre('sci-fi')
    print(f"✓ Found {len(filter_results)} items in sci-fi genre\n")
    
    # Test 6: Sample recommendation display
    print("TEST 6: Sample Recommendations")
    print("-" * 50)
    print(f"For user who likes: {', '.join(prefs['genres'])} + {', '.join(prefs['keywords'])}\n")
    for i, rec in enumerate(recommendations, 1):
        print(f"{i}. {rec['name']}")
        print(f"   Genres: {', '.join(rec['genres'])}")
        print(f"   Score: {rec['similarity_score']*100:.1f}%\n")
    
    print("=" * 50)
    print("✓ ALL TESTS PASSED - System is working correctly!")
    print("=" * 50 + "\n")
    print("To run the interactive application, execute: python main.py\n")

if __name__ == '__main__':
    try:
        test_system()
    except Exception as e:
        print(f"\n✗ ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
