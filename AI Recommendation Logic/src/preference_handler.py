"""
User Preference Handler
Manages user input and preference collection
"""

from typing import Dict, List


class PreferenceHandler:
    """
    Handles collection and validation of user preferences
    """
    
    VALID_GENRES = [
        'action', 'comedy', 'drama', 'sci-fi', 
        'romance', 'thriller', 'animation', 'horror',
        'mystery', 'adventure'
    ]
    
    VALID_KEYWORDS = [
        'fast-paced', 'emotional', 'funny', 'suspenseful',
        'thought-provoking', 'visually-stunning', 'dark',
        'heartwarming', 'adventurous', 'philosophical'
    ]
    
    def __init__(self):
        """Initialize the preference handler"""
        self.user_preferences = {
            'genres': [],
            'keywords': []
        }
    
    def add_genre(self, genre: str) -> bool:
        """
        Add a genre to user preferences
        
        Args:
            genre: Genre to add
            
        Returns:
            True if successful, False if invalid
        """
        genre_lower = genre.lower()
        if genre_lower in self.VALID_GENRES and genre_lower not in self.user_preferences['genres']:
            self.user_preferences['genres'].append(genre_lower)
            return True
        return False
    
    def add_keyword(self, keyword: str) -> bool:
        """
        Add a keyword to user preferences
        
        Args:
            keyword: Keyword to add
            
        Returns:
            True if successful, False if invalid
        """
        keyword_lower = keyword.lower()
        if keyword_lower in self.VALID_KEYWORDS and keyword_lower not in self.user_preferences['keywords']:
            self.user_preferences['keywords'].append(keyword_lower)
            return True
        return False
    
    def remove_genre(self, genre: str) -> bool:
        """Remove a genre from preferences"""
        genre_lower = genre.lower()
        if genre_lower in self.user_preferences['genres']:
            self.user_preferences['genres'].remove(genre_lower)
            return True
        return False
    
    def remove_keyword(self, keyword: str) -> bool:
        """Remove a keyword from preferences"""
        keyword_lower = keyword.lower()
        if keyword_lower in self.user_preferences['keywords']:
            self.user_preferences['keywords'].remove(keyword_lower)
            return True
        return False
    
    def get_preferences(self) -> Dict:
        """Get current user preferences"""
        return self.user_preferences.copy()
    
    def reset_preferences(self):
        """Reset all preferences"""
        self.user_preferences = {
            'genres': [],
            'keywords': []
        }
    
    def display_available_options(self):
        """Display available genres and keywords"""
        print("\n=== Available Genres ===")
        for i, genre in enumerate(self.VALID_GENRES, 1):
            print(f"{i:2d}. {genre}")
        
        print("\n=== Available Keywords ===")
        for i, keyword in enumerate(self.VALID_KEYWORDS, 1):
            print(f"{i:2d}. {keyword}")
    
    def interactive_preference_collection(self) -> Dict:
        """
        Interactively collect preferences from user
        
        Returns:
            User preferences dictionary
        """
        print("\n=== Interactive Preference Collection ===\n")
        
        while True:
            print("\nOptions:")
            print("1. Add a genre")
            print("2. Add a keyword")
            print("3. View available options")
            print("4. Show current preferences")
            print("5. Remove a preference")
            print("6. Done")
            
            choice = input("\nEnter your choice (1-6): ").strip()
            
            if choice == '1':
                self._add_genre_interactive()
            elif choice == '2':
                self._add_keyword_interactive()
            elif choice == '3':
                self.display_available_options()
            elif choice == '4':
                self._show_current_preferences()
            elif choice == '5':
                self._remove_preference_interactive()
            elif choice == '6':
                break
            else:
                print("Invalid choice. Please try again.")
        
        return self.get_preferences()
    
    def _add_genre_interactive(self):
        """Interactive genre addition"""
        print("\nAvailable genres:")
        for i, genre in enumerate(self.VALID_GENRES, 1):
            print(f"{i}. {genre}")
        
        try:
            idx = int(input("Enter genre number: "))
            if 1 <= idx <= len(self.VALID_GENRES):
                genre = self.VALID_GENRES[idx - 1]
                if self.add_genre(genre):
                    print(f"✓ Added '{genre}' to preferences")
                else:
                    print(f"'{genre}' already in preferences")
            else:
                print("Invalid selection")
        except ValueError:
            print("Invalid input")
    
    def _add_keyword_interactive(self):
        """Interactive keyword addition"""
        print("\nAvailable keywords:")
        for i, keyword in enumerate(self.VALID_KEYWORDS, 1):
            print(f"{i}. {keyword}")
        
        try:
            idx = int(input("Enter keyword number: "))
            if 1 <= idx <= len(self.VALID_KEYWORDS):
                keyword = self.VALID_KEYWORDS[idx - 1]
                if self.add_keyword(keyword):
                    print(f"✓ Added '{keyword}' to preferences")
                else:
                    print(f"'{keyword}' already in preferences")
            else:
                print("Invalid selection")
        except ValueError:
            print("Invalid input")
    
    def _remove_preference_interactive(self):
        """Interactive preference removal"""
        prefs = self.get_preferences()
        all_prefs = prefs['genres'] + prefs['keywords']
        
        if not all_prefs:
            print("No preferences to remove")
            return
        
        print("\nCurrent preferences:")
        for i, pref in enumerate(all_prefs, 1):
            print(f"{i}. {pref}")
        
        try:
            idx = int(input("Enter preference number to remove: "))
            if 1 <= idx <= len(all_prefs):
                pref = all_prefs[idx - 1]
                if pref in prefs['genres']:
                    self.remove_genre(pref)
                else:
                    self.remove_keyword(pref)
                print(f"✓ Removed '{pref}'")
            else:
                print("Invalid selection")
        except ValueError:
            print("Invalid input")
    
    def _show_current_preferences(self):
        """Display current preferences"""
        prefs = self.get_preferences()
        print("\n=== Your Current Preferences ===")
        if prefs['genres']:
            print(f"Genres: {', '.join(prefs['genres'])}")
        else:
            print("Genres: None")
        
        if prefs['keywords']:
            print(f"Keywords: {', '.join(prefs['keywords'])}")
        else:
            print("Keywords: None")
