"""
Recommendation Engine
Matches user preferences with items using similarity algorithms
"""

from typing import List, Dict, Tuple
import json
import math


class RecommendationEngine:
    """
    Core recommendation engine that calculates similarity between
    user preferences and items
    """
    
    def __init__(self, items: List[Dict]):
        """
        Initialize the recommendation engine with a list of items
        
        Args:
            items: List of item dictionaries with 'id', 'name', 'tags', and 'genres'
        """
        self.items = items
        self.category_weights = {
            'action': 1.0,
            'comedy': 1.0,
            'drama': 1.0,
            'sci-fi': 1.0,
            'romance': 1.0,
            'thriller': 1.0,
            'animation': 1.0
        }
    
    def calculate_similarity(self, user_prefs: Dict, item: Dict) -> float:
        """
        Calculate similarity score between user preferences and an item
        using cosine similarity and tag matching
        
        Args:
            user_prefs: Dictionary with 'genres' and 'keywords' lists
            item: Item dictionary
            
        Returns:
            Similarity score between 0 and 1
        """
        similarity_score = 0.0
        total_weight = 0.0
        
        # Genre matching (60% weight)
        user_genres = set(pref.lower() for pref in user_prefs.get('genres', []))
        item_genres = set(genre.lower() for genre in item.get('genres', []))
        genre_overlap = len(user_genres.intersection(item_genres))
        genre_weight = 0.6
        
        if user_genres:
            genre_similarity = genre_overlap / len(user_genres.union(item_genres)) if user_genres.union(item_genres) else 0
            similarity_score += genre_similarity * genre_weight
        
        total_weight += genre_weight if user_genres else 0
        
        # Keyword/tag matching (40% weight)
        user_keywords = set(kw.lower() for kw in user_prefs.get('keywords', []))
        item_tags = set(tag.lower() for tag in item.get('tags', []))
        keyword_overlap = len(user_keywords.intersection(item_tags))
        keyword_weight = 0.4
        
        if user_keywords:
            keyword_similarity = keyword_overlap / len(user_keywords.union(item_tags)) if user_keywords.union(item_tags) else 0
            similarity_score += keyword_similarity * keyword_weight
        
        total_weight += keyword_weight if user_keywords else 0
        
        # Normalize score
        if total_weight == 0:
            return 0.0
        
        return similarity_score / total_weight
    
    def get_recommendations(self, user_prefs: Dict, top_n: int = 5) -> List[Dict]:
        """
        Get top N recommendations based on user preferences
        
        Args:
            user_prefs: User preferences dictionary
            top_n: Number of recommendations to return
            
        Returns:
            List of recommended items with similarity scores
        """
        scores = []
        
        for item in self.items:
            similarity = self.calculate_similarity(user_prefs, item)
            scores.append({
                'id': item['id'],
                'name': item['name'],
                'genres': item['genres'],
                'tags': item['tags'],
                'description': item.get('description', ''),
                'similarity_score': round(similarity, 3)
            })
        
        # Sort by similarity score (descending)
        scores.sort(key=lambda x: x['similarity_score'], reverse=True)
        
        # Return top N recommendations
        return scores[:top_n]
    
    def filter_by_genre(self, genre: str) -> List[Dict]:
        """
        Filter items by a specific genre
        
        Args:
            genre: Genre to filter by
            
        Returns:
            List of items matching the genre
        """
        return [item for item in self.items 
                if genre.lower() in [g.lower() for g in item.get('genres', [])]]
    
    def search_by_name(self, query: str) -> List[Dict]:
        """
        Search items by name or partial name match
        
        Args:
            query: Search query
            
        Returns:
            List of items matching the query
        """
        query_lower = query.lower()
        return [item for item in self.items 
                if query_lower in item['name'].lower()]
