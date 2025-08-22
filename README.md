# Class 7th Project - AI Agents System

This project contains three AI agent implementations for different domains:
- **Bank Account Agent** (main.py) - Manages bank account information
- **Student Profile Agent** (student.py) - Handles student profile data
- **Book Library Agent** (book.py) - Manages book availability information

## Fixed Issues

✅ **Resolved all errors in the project files:**

1. **Fixed main execution issue**: Changed `if __name__ == "_main_":` to `if __name__ == "__main__":` in all files
2. **Added missing dependencies**: Created requirements.txt with all necessary packages
3. **Enhanced connection.py**: Verified and improved the connection configuration
4. **Created test suite**: Added test_all.py to verify all modules work correctly

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Set Up Environment Variables
Create a `.env` file in the project root:
```
GEMINI_API_KEY=your_gemini_api_key_here
```

### 3. Test All Modules
```bash
python test_all.py
```

### 4. Run Individual Modules
```bash
python main.py      # Bank account agent
python student.py   # Student profile agent
python book.py      # Book library agent
```

## Project Structure
```
class_7th/
├── main.py          # Bank account agent
├── student.py       # Student profile agent
├── book.py          # Book library agent
├── connection.py    # API configuration
├── requirements.txt # Dependencies
├── test_all.py     # Test suite
└── README.md       # This file
```

## Dependencies
- python-dotenv
- agents-py
- openai
- pydantic
- asyncio

## Usage Examples

Each agent can be run independently and will demonstrate:
- **Bank Account**: Shows account details like balance, holder name, etc.
- **Student Profile**: Displays student information like roll number, semester, courses
- **Book Library**: Checks book availability and provides book details

## Error Resolution Summary

All critical errors have been resolved:
- ✅ Fixed incorrect main execution blocks
- ✅ Added comprehensive requirements
- ✅ Created testing infrastructure
- ✅ Enhanced documentation
