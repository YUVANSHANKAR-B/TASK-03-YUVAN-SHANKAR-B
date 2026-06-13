"""
Data Loader
Handles loading and management of item data
"""

import json
import os
from typing import List, Dict


class DataLoader:
    """
    Loads and manages item data from JSON files
    """
    
    def __init__(self, data_dir: str = 'data'):
        """
        Initialize data loader
        
        Args:
            data_dir: Directory containing data files
        """
        self.data_dir = data_dir
        self.items = []
    
    def load_items(self, filename: str = 'items.json') -> List[Dict]:
        """
        Load items from JSON file
        
        Args:
            filename: Name of the JSON file in data directory
            
        Returns:
            List of items
        """
        filepath = os.path.join(self.data_dir, filename)
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                self.items = json.load(f)
            print(f"✓ Loaded {len(self.items)} items from {filename}")
            return self.items
        except FileNotFoundError:
            print(f"Error: File {filepath} not found")
            return []
        except json.JSONDecodeError:
            print(f"Error: Invalid JSON in {filepath}")
            return []
    
    def get_items(self) -> List[Dict]:
        """Get loaded items"""
        return self.items
    
    def add_item(self, item: Dict) -> bool:
        """
        Add a new item to the collection
        
        Args:
            item: Item dictionary with required fields
            
        Returns:
            True if added successfully
        """
        required_fields = ['id', 'name', 'genres', 'tags']
        
        if all(field in item for field in required_fields):
            self.items.append(item)
            return True
        
        print("Error: Item missing required fields")
        return False
    
    def get_item_by_id(self, item_id: str) -> Dict:
        """Get item by ID"""
        for item in self.items:
            if item['id'] == item_id:
                return item
        return None
    
    def save_items(self, filename: str = 'items.json'):
        """
        Save items to JSON file
        
        Args:
            filename: Name of the file to save to
        """
        filepath = os.path.join(self.data_dir, filename)
        
        try:
            os.makedirs(self.data_dir, exist_ok=True)
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(self.items, f, indent=2, ensure_ascii=False)
            print(f"✓ Saved {len(self.items)} items to {filename}")
        except IOError as e:
            print(f"Error saving file: {e}")
    
    def get_stats(self) -> Dict:
        """Get statistics about loaded items"""
        genres = set()
        tags = set()
        
        for item in self.items:
            genres.update(item.get('genres', []))
            tags.update(item.get('tags', []))
        
        return {
            'total_items': len(self.items),
            'total_genres': len(genres),
            'total_tags': len(tags),
            'genres': sorted(list(genres)),
            'tags': sorted(list(tags))
        }
