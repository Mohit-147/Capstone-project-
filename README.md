# SVSU Chatbot Backend Setup Guide

## Overview
This is a Flask-based REST API backend for the SVSU Chatbot that processes user queries about:
- University programmes and courses
- Eligibility criteria
- Admission procedures
- Placements and career information
- Campus facilities and amenities
- Fees and scholarships

## Features
✅ Natural Language Query Processing
✅ Keyword-based matching for better accuracy
✅ Comprehensive SVSU University Data
✅ Easy to extend with more information
✅ CORS enabled for frontend integration
✅ Health check endpoint

## Installation & Setup

### 1. Navigate to Backend Folder
```bash
cd chatbot-backend
```

### 2. Create Virtual Environment (Optional but Recommended)

**Windows (PowerShell):**
```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```bash
python -m venv venv
venv\Scripts\activate.bat
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Backend Server
```bash
python main.py
```

You should see output like:
```
 * Running on http://0.0.0.0:5000
 * Debug mode: on
```

## API Endpoints

### 1. Chat Endpoint
**POST** `/api/chat`
- **Description:** Send a query and get a response from the chatbot
- **Request:**
  ```json
  {
    "message": "What courses do you offer?"
  }
  ```
- **Response:**
  ```json
  {
    "response": "📚 **Available Programmes at SVSU:**...",
    "type": "programme",
    "status": "success",
    "timestamp": "2024-05-05T10:30:00"
  }
  ```

### 2. Get All Programmes
**GET** `/api/programmes`
- **Description:** Get list of all available programmes
- **Response:** Array of programme objects with details

### 3. Get General Information
**GET** `/api/general-info`
- **Description:** Get general campus information
- **Response:** Object with campus facilities, placement info, etc.

### 4. Get FAQs
**GET** `/api/faqs`
- **Description:** Get frequently asked questions and answers
- **Response:** Array of FAQ objects

### 5. Health Check
**GET** `/health`
- **Description:** Check if server is running
- **Response:**
  ```json
  {
    "status": "healthy",
    "service": "SVSU Chatbot Backend",
    "timestamp": "2024-05-05T10:30:00"
  }
  ```

## Frontend Integration

The chatbot frontend is automatically configured to communicate with the backend at:
```
http://localhost:5000/api/chat
```

Make sure the backend is running before opening the website.

## Supported Query Types

The chatbot can understand and respond to queries about:

1. **Programmes** - "What courses do you offer?", "Tell me about B.Tech"
2. **Eligibility** - "What's the eligibility?", "What marks do I need?"
3. **Admission** - "How to apply?", "Admission procedure?"
4. **Placement** - "What's the placement rate?", "Average salary?"
5. **Campus** - "Tell me about hostels", "Campus facilities?"
6. **Fees** - "What are the fees?", "Scholarship information?"
7. **General** - Greetings, FAQs, general information

## Customizing University Data

To add more information, edit the `university_data` dictionary in `main.py`:

```python
university_data = {
    "name": "Shri Vishwakarma Skill University",
    "programmes": [
        # Add/modify programmes here
    ],
    "general_info": {
        # Add/modify facilities here
    },
    "faqs": [
        # Add/modify FAQs here
    ]
}
```

## Troubleshooting

### Port Already in Use
If port 5000 is already in use, edit `main.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 to 5001
```

### CORS Error
Make sure Flask-CORS is installed:
```bash
pip install Flask-CORS
```

### Frontend Can't Connect to Backend
1. Ensure backend is running on `http://localhost:5000`
2. Check if port 5000 is accessible
3. Update `API_URL` in `chatbot/chatbot.js` if using different port

## Future Enhancements

- [ ] Add database integration (SQLite/PostgreSQL)
- [ ] Implement machine learning-based NLP
- [ ] Add sentiment analysis
- [ ] Create admin panel for updating data
- [ ] Add multi-language support
- [ ] Implement conversation history
- [ ] Add user feedback system
- [ ] Deploy to cloud (Heroku, AWS, etc.)

## Support

For issues or questions, contact the development team.
