<!-- Use this file to provide workspace-specific custom instructions to Copilot. For more details, visit https://code.visualstudio.com/docs/copilot/copilot-customization#_use-a-githubcopilotinstructionsmd-file -->

# AI Recommendation System - Project Guidelines

## Project Overview
A Python-based recommendation system that matches user preferences with items using similarity algorithms.

## Project Structure
- `main.py` - Main CLI application entry point
- `src/` - Source code with core modules
  - `recommendation_engine.py` - Similarity calculation and recommendations
  - `preference_handler.py` - User preference management
  - `data_loader.py` - Data file handling
- `data/items.json` - Sample dataset (15 movies)

## Key Features
- Interactive preference collection
- Jaccard similarity-based matching
- Top-N recommendations
- Genre filtering and search
- JSON-based data storage

## Development Guidelines

### Code Style
- Python 3.6+
- Use type hints for clarity
- Docstrings for all classes and methods
- 4-space indentation

### Module Responsibilities
1. **recommendation_engine.py**: Calculate similarity and provide recommendations
2. **preference_handler.py**: Validate and manage user preferences
3. **data_loader.py**: Handle JSON data I/O

### Adding Features
- Maintain modular architecture
- Add new genres/keywords to appropriate lists in `preference_handler.py`
- Update items through `data_loader.py`
- Adjust algorithm weights in `recommendation_engine.py` if needed

### Testing the Application
```bash
python main.py
```

## Algorithm Details
- **Similarity Formula**: (Genre_Similarity × 0.6) + (Keyword_Similarity × 0.4)
- **Jaccard Index**: |A ∩ B| / |A ∪ B|
- **Recommendation**: Top-N items sorted by similarity score

## Project Status
✅ Complete - Ready to use
