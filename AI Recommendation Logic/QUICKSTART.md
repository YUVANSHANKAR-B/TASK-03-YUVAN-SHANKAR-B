# Quick Start Guide - AI Recommendation System

## Prerequisites
- Python 3.6 or higher
- No external packages required

## Quick Setup (30 seconds)

### 1. Navigate to the project
```bash
cd "AI Recommendation Logic"
```

### 2. Run the application
```bash
python main.py
```

### 3. Try it out!

**Example workflow:**
1. Select option `1` to set up preferences interactively
2. Add some genres (e.g., sci-fi, action)
3. Add some keywords (e.g., fast-paced, visually-stunning)
4. Select option `2` to get recommendations
5. View your personalized recommendations!

## Testing the System

To verify everything is working:
```bash
python test.py
```

You should see output confirming:
- ✓ Data loading works
- ✓ Preference handling works
- ✓ Recommendation engine works
- ✓ Search and filtering work

## What You Can Do

### 📋 Set Up Preferences
- Choose multiple genres
- Choose multiple keywords/characteristics
- Preferences are used to find similar items

### 🎬 Get Recommendations
- Generate top-N recommendations
- Scores show how well items match your preferences
- Items are sorted by match percentage

### 🔍 Explore
- Filter items by genre
- Search items by name
- View system statistics

### 🎲 Sample Scenarios

**Movie Buff Scenario:**
- Genres: sci-fi, action
- Keywords: visually-stunning, thought-provoking
- Expected: Inception, The Matrix, Interstellar

**Drama Lover Scenario:**
- Genres: drama, romance
- Keywords: emotional, heartwarming
- Expected: Forrest Gump, The Pursuit of Happyness, Moonlight

**Thriller Fan Scenario:**
- Genres: thriller, action
- Keywords: suspenseful, dark
- Expected: The Dark Knight, Parasite, Pulp Fiction

## How It Works (Technical Overview)

The system uses **Jaccard Similarity Index** to calculate match scores:

```
Similarity Score = (Genre Match × 60%) + (Keyword Match × 40%)
```

Where:
- **Genre Match** = |User Genres ∩ Item Genres| / |User Genres ∪ Item Genres|
- **Keyword Match** = |User Keywords ∩ Item Keywords| / |User Keywords ∪ Item Keywords|

Example:
- User likes: sci-fi, action (genres) + fast-paced (keywords)
- Item: The Matrix - has sci-fi, action, thriller + fast-paced, visually-stunning
- Genre Match = 2/4 = 50%
- Keyword Match = 1/2 = 50%
- **Final Score = (50% × 60%) + (50% × 40%) = 50%**

## Files Overview

```
├── main.py                    # Launch this to run the app!
├── test.py                    # Run this to verify everything works
├── README.md                  # Detailed documentation
├── src/
│   ├── recommendation_engine.py    # Core algorithm logic
│   ├── preference_handler.py       # Manages user preferences
│   └── data_loader.py              # Loads items from JSON
└── data/
    └── items.json            # 15 sample movie items
```

## Common Tasks

### Adding a New Movie
1. Edit `data/items.json`
2. Add a new entry with: id, name, genres, tags, description
3. Restart the app to see it in recommendations

### Adding a New Genre
1. Edit `src/preference_handler.py`
2. Add to `VALID_GENRES` list
3. Restart the app

### Adjusting Algorithm Weights
1. Edit `src/recommendation_engine.py`
2. Change `genre_weight` and `keyword_weight`
3. Restart the app

## Troubleshooting

**"Module not found" error?**
- Make sure you're in the `AI Recommendation Logic` directory
- Run: `python main.py`

**No data loading?**
- Check that `data/items.json` exists
- Run: `python test.py` to diagnose

**No recommendations showing?**
- Set up at least one preference (genre or keyword)
- Then select "Get recommendations"

## Next Steps

- ✅ Run `python main.py` and explore the menus
- ✅ Try the test script: `python test.py`
- ✅ Modify `data/items.json` to add your own items
- ✅ Read `README.md` for advanced features
- ✅ Study the code in `src/` to understand the algorithms

## Key Concepts Demonstrated

1. **Logic Building** - If-else logic, preference validation
2. **Pattern Matching** - Similarity algorithms, set intersection
3. **Data Structures** - Lists, dictionaries, JSON handling
4. **Algorithms** - Jaccard index, weighted averaging
5. **Modularity** - Separation of concerns across files
6. **User Input** - Interactive CLI interface

Enjoy! 🎬
