# AI Study Planner

An intelligent, AI-powered study planning application that creates personalized learning schedules using Groq's LLaMA model. The backend implements a multi-step AI pipeline for generating comprehensive study plans, while the frontend provides an intuitive React interface for users to input their goals and view customized plans.

## 🚀 Features

- **AI-Powered Planning**: Utilizes Groq's LLaMA 3.1 model for intelligent study plan generation through a structured pipeline
- **Personalized Schedules**: Creates day-by-day study plans based on user goals, available time, and learning constraints
- **Multi-Step AI Pipeline**: Employs sequential AI processing for goal analysis, scheduling, planning, and refinement
- **User Profile Building**: Analyzes user descriptions to create personalized learning profiles
- **Flexible Scheduling**: Supports customizable study durations and daily time commitments
- **Modern Web Interface**: Clean React frontend for easy plan creation and visualization
- **RESTful API**: FastAPI backend with comprehensive endpoints for integration

## 🛠 Tech Stack

### Backend
- **FastAPI**: High-performance web framework for building APIs
- **LiteLLM**: Unified interface for LLM API calls
- **Groq API**: LLaMA 3.1-8B model for AI-powered content generation
- **Pydantic**: Data validation and serialization
- **Uvicorn**: ASGI server for FastAPI

### Frontend
- **React**: User interface library
- **Axios**: HTTP client for API communication
- **CSS**: Custom styling for responsive design

### Development Tools
- **Python 3.8+**: Backend runtime
- **Node.js 14+**: Frontend runtime
- **pip**: Python package management
- **npm**: JavaScript package management

## 📋 Prerequisites

- Python 3.8 or higher
- Node.js 14 or higher
- Groq API key (sign up at [groq.com](https://groq.com))

## 🔧 Installation

### Backend Setup

1. **Clone the repository** (if not already done):
   ```bash
   git clone <repository-url>
   cd agentic-study-planner-backend
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Python dependencies**:
   ```bash
   pip install fastapi uvicorn crewai litellm python-dotenv pydantic
   ```

4. **Set up environment variables**:
   Create a `.env` file in the root directory:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

5. **Run the backend server**:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

### Frontend Setup

1. **Navigate to the frontend directory**:
   ```bash
   cd study-planner-frontend
   ```

2. **Install Node.js dependencies**:
   ```bash
   npm install
   ```

3. **Start the React development server**:
   ```bash
   npm start
   ```

The frontend will be available at `http://localhost:3000` and the backend at `http://localhost:8000`.

## 📖 Usage

### Web Interface

1. Open your browser and navigate to `http://localhost:3000`
2. Enter your study goal in the text area (e.g., "Learn Python programming from scratch and build a web application")
3. Specify the number of days for your study plan (1-30)
4. Set your daily study hours (0.5-12 hours)
5. Click "Generate Study Plan"
6. View your personalized day-by-day schedule with topics, tasks, and notes

### API Usage

The backend provides RESTful endpoints for programmatic access:

#### Health Check
```bash
GET /health
```

#### Create Study Plan
```bash
POST /plan
Content-Type: application/json

{
  "goal": "Learn React development",
  "days": 14,
  "hours_per_day": 2.5
}
```

#### Build User Profile
```bash
POST /profile
Content-Type: application/json

{
  "description": "I'm a beginner programmer with basic HTML/CSS knowledge"
}
```

## 🏗 Project Structure

```
agentic-study-planner-backend/
├── main.py                 # FastAPI application and routes
├── agents.py               # CrewAI agent definitions
├── crew.py                 # Crew orchestration and task definitions
├── tools.py                # Utility functions (calendar scheduler)
├── .env                    # Environment variables (not in repo)
├── requirements.txt        # Python dependencies
├── study-planner-frontend/ # React frontend application
│   ├── public/
│   ├── src/
│   │   ├── App.js          # Main React component
│   │   ├── App.css         # Component styles
│   │   └── ...
│   ├── package.json
│   └── README.md
├── TODO.md                 # Development tasks
└── README.md              # This file
```

## 🤖 AI Pipeline Architecture

The system implements a structured multi-step AI pipeline using sequential LLM calls:

### 1. Goal Analysis Step
- Parses user study goals using targeted prompts
- Extracts skills to learn, prerequisites, difficulty level, and focus areas
- Determines estimated complexity on a 1-10 scale

### 2. Scheduling Step
- Creates a simple calendar-based schedule
- Distributes focus areas across available days
- Respects user-specified time constraints

### 3. Planning Step
- Generates detailed day-by-day study plans
- Creates topics, tasks, and time estimates for each day
- Balances theory and practical learning

### 4. Refinement Step
- Improves plan clarity and motivation
- Adds helpful notes and feasibility checks
- Ensures the plan remains practical and achievable

### Profile Building
- Analyzes user background descriptions
- Identifies learning styles, skills, and interests
- Provides personalized recommendations

## 🔒 Security & Error Handling

- **API Key Protection**: Sensitive credentials stored in environment variables
- **CORS Configuration**: Restricted to localhost origins for development
- **Error Recovery**: Graceful fallbacks when AI generation fails
- **Input Validation**: Pydantic models ensure data integrity
- **Logging**: Comprehensive error logging for debugging

## 🚀 Deployment

### Backend Deployment
```bash
# Production server
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Frontend Deployment
```bash
cd study-planner-frontend
npm run build
# Serve the build folder with any static server
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m 'Add amazing feature'`
4. Push to the branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

### Development Guidelines
- Follow PEP 8 for Python code
- Use meaningful commit messages
- Add tests for new features
- Update documentation as needed



## 🙏 Acknowledgments

- **CrewAI**: For the multi-agent orchestration framework
- **Groq**: For providing fast and efficient LLM inference
- **FastAPI**: For the excellent web framework
- **React**: For the powerful frontend library



**Happy Learning!** 🎓
