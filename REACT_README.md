# AI System Design Interview Simulator - React Version

This is the React.js version of the AI System Design Interview Simulator that was converted from the original Streamlit application.

## Architecture

- **Backend**: FastAPI (Python) with AI Engine (Ollama integration)
- **Frontend**: React.js with Bootstrap CSS
- **AI**: Ollama with various models (qwen2:0.5b, phi3:mini, llama3:8b)

## Setup Instructions

### 1. Setup Backend (FastAPI)

First, ensure your Python environment is set up and Ollama is running:

```bash
# Make sure Ollama is running
# Run the original setup script
setup.bat

# Install FastAPI dependencies (if not already installed)
pip install fastapi uvicorn

# Start the FastAPI backend
python backend_api.py
```

The backend will run on `http://localhost:8000`

### 2. Setup Frontend (React.js)

```bash
# Install React dependencies
install_react.bat

# Or manually:
cd react-app
npm install

# Start the React development server
npm start
```

The React app will run on `http://localhost:3000`

## Usage

1. Start the FastAPI backend (`python backend_api.py`)
2. Start the React frontend (`cd react-app && npm start`)
3. Open your browser to `http://localhost:3000`
4. Use the interview simulator with the new React interface!

## Features

✅ **All Original Features Ported**:

- Interview question generation with difficulty/domain settings
- Real-time timer with visual countdown
- AI feedback and evaluation
- Follow-up questions generation
- Session saving and history
- AI status monitoring

✅ **Enhanced UI/UX**:

- Modern Bootstrap-based design
- Responsive layout for desktop and mobile
- Improved component organization
- Better visual hierarchy and spacing
- Real-time timer updates

✅ **Technical Improvements**:

- Component-based React architecture
- RESTful API design with FastAPI
- Separation of frontend and backend
- Better error handling
- Type-safe API service layer

## Components Structure

```
react-app/src/
├── components/
│   ├── InterviewSetup.js      # Interview configuration
│   ├── QuestionSection.js     # Question display and generation
│   ├── ResponseSection.js     # User input for solutions
│   ├── TimerSection.js        # Real-time countdown timer
│   ├── AIStatus.js           # Ollama connection status
│   ├── FeedbackSection.js    # AI evaluation display
│   ├── SessionHistory.js     # Saved sessions management
│   └── InterviewTips.js      # Interview guidance
├── services/
│   └── apiService.js         # Backend API communication
├── App.js                    # Main application component
├── App.css                   # Application styling
└── index.js                  # React entry point
```

## API Endpoints

The FastAPI backend provides these endpoints:

- `GET /api/health` - Health check
- `GET /api/status` - AI/Ollama status
- `POST /api/test-ai` - Test AI response
- `POST /api/generate-question` - Generate interview question
- `POST /api/evaluate` - Get AI evaluation
- `POST /api/follow-up` - Get follow-up questions
- `GET /api/sessions` - Get all sessions
- `POST /api/sessions` - Save new session
- `DELETE /api/sessions/{id}` - Delete session

## Differences from Streamlit Version

### Advantages of React Version:

- Better performance and responsiveness
- More modern and professional UI
- Better mobile support
- Component reusability
- Easier to extend and maintain
- Cleaner separation of concerns
- Industry-standard web development stack

### Migration Notes:

- All functionality has been preserved
- Session data format is compatible
- AI engine integration unchanged
- Timer functionality improved with real-time updates

## Troubleshooting

### Backend Issues:

- Ensure Ollama is running: `ollama serve`
- Check if models are installed: `ollama list`
- Verify FastAPI is running on port 8000

### Frontend Issues:

- Ensure dependencies are installed: `npm install`
- Check if backend is accessible from frontend
- Verify CORS settings if needed

### Common Issues:

- **CORS errors**: The backend includes CORS middleware for localhost:3000
- **Connection timeouts**: Increase timeout values in apiService.js if needed
- **Model errors**: Ensure your preferred Ollama model is pulled and running

## Development

To extend the application:

1. **Add new components**: Create in `src/components/`
2. **Add new API endpoints**: Extend `backend_api.py` and `apiService.js`
3. **Styling changes**: Modify `App.css` or component-specific styles
4. **State management**: Currently uses React hooks, can be extended with Redux if needed

## Production Deployment

For production deployment:

1. **Frontend**: `npm run build` and serve the `build/` directory
2. **Backend**: Use a production ASGI server like Gunicorn with Uvicorn workers
3. **Environment**: Configure proper environment variables for API URLs
4. **Security**: Implement proper authentication and rate limiting

This React version provides a solid foundation for a modern, maintainable interview simulation platform!
