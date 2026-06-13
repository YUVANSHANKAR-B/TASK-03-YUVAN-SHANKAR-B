"""
AI Recommendation System - Main CLI Application
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from recommendation_engine import RecommendationEngine
from preference_handler import PreferenceHandler
from data_loader import DataLoader


class RecommendationApp:
    """
    Main application for AI Recommendation System
    """
    
    def __init__(self):
        """Initialize the application"""
        self.data_loader = DataLoader('data')
        self.preference_handler = PreferenceHandler()
        self.engine = None
        self.items = []
    
    def setup(self):
        """Setup the application by loading data"""
        print("=== AI Recommendation System ===\n")
        
        # Load items
        self.items = self.data_loader.load_items()
        if not self.items:
            print("Error: Could not load items. Exiting.")
            return False
        
        # Initialize recommendation engine
        self.engine = RecommendationEngine(self.items)
        print(f"Engine initialized with {len(self.items)} items\n")
        return True
    
    def display_menu(self):
        """Display main menu"""
        print("\n=== Main Menu ===")
        print("1. Set up preferences (interactive)")
        print("2. Get recommendations")
        print("3. Filter by genre")
        print("4. Search by name")
        print("5. View available genres and keywords")
        print("6. View system statistics")
        print("7. Exit")
        print("-" * 40)
    
    def handle_get_recommendations(self):
        """Handle recommendation request"""
        prefs = self.preference_handler.get_preferences()
        
        if not prefs['genres'] and not prefs['keywords']:
            print("\nNo preferences set. Please set up preferences first.")
            return
        
        print("\n=== Your Preferences ===")
        print(f"Genres: {', '.join(prefs['genres']) if prefs['genres'] else 'None'}")
        print(f"Keywords: {', '.join(prefs['keywords']) if prefs['keywords'] else 'None'}")
        
        try:
            top_n = int(input("\nHow many recommendations would you like? (default 5): ") or "5")
            top_n = max(1, min(top_n, len(self.items)))
        except ValueError:
            top_n = 5
        
        recommendations = self.engine.get_recommendations(prefs, top_n)
        
        self._display_recommendations(recommendations)
    
    def handle_filter_by_genre(self):
        """Handle genre filtering"""
        print("\nAvailable genres:")
        genres = self.data_loader.get_stats()['genres']
        for i, genre in enumerate(genres, 1):
            print(f"{i}. {genre}")
        
        try:
            idx = int(input("\nEnter genre number: "))
            if 1 <= idx <= len(genres):
                genre = genres[idx - 1]
                results = self.engine.filter_by_genre(genre)
                print(f"\n=== Items in '{genre}' genre ({len(results)} found) ===")
                self._display_items(results)
            else:
                print("Invalid selection")
        except ValueError:
            print("Invalid input")
    
    def handle_search_by_name(self):
        """Handle name search"""
        query = input("\nEnter search query: ").strip()
        
        if not query:
            print("Search query cannot be empty")
            return
        
        results = self.engine.search_by_name(query)
        
        if results:
            print(f"\n=== Search Results for '{query}' ({len(results)} found) ===")
            self._display_items(results)
        else:
            print(f"No items found matching '{query}'")
    
    def handle_view_stats(self):
        """Display system statistics"""
        stats = self.data_loader.get_stats()
        print("\n=== System Statistics ===")
        print(f"Total items: {stats['total_items']}")
        print(f"Total genres: {stats['total_genres']}")
        print(f"Total keywords: {stats['total_tags']}")
    
    def _display_recommendations(self, recommendations: list):
        """Display recommendations with scores"""
        print("\n=== Recommendations for You ===\n")
        
        for i, rec in enumerate(recommendations, 1):
            print(f"{i}. {rec['name']}")
            print(f"   Genres: {', '.join(rec['genres'])}")
            print(f"   Match Score: {rec['similarity_score'] * 100:.1f}%")
            print(f"   Description: {rec['description']}")
            print()
    
    def _display_items(self, items: list):
        """Display items"""
        print()
        for i, item in enumerate(items, 1):
            print(f"{i}. {item['name']}")
            print(f"   Genres: {', '.join(item['genres'])}")
            print(f"   Keywords: {', '.join(item['tags'])}")
            print(f"   {item.get('description', '')}")
            print()
    
    def run(self):
        """Main application loop"""
        if not self.setup():
            return
        
        while True:
            self.display_menu()
            choice = input("Enter your choice (1-7): ").strip()
            
            if choice == '1':
                self.preference_handler.interactive_preference_collection()
            elif choice == '2':
                self.handle_get_recommendations()
            elif choice == '3':
                self.handle_filter_by_genre()
            elif choice == '4':
                self.handle_search_by_name()
            elif choice == '5':
                self.preference_handler.display_available_options()
            elif choice == '6':
                self.handle_view_stats()
            elif choice == '7':
                print("\nThank you for using AI Recommendation System!")
                break
            else:
                print("Invalid choice. Please try again.")


def main():
    """Entry point"""
    app = RecommendationApp()
    app.run()


if __name__ == '__main__':
    main()
