# 🚀 Quick Start Guide - AI System Design Interview Simulator

## 📋 Prerequisites Setup

### 1. Install Ollama (5 minutes)

```bash
# Download and install Ollama from: https://ollama.ai
# Or use these commands:

# Windows (PowerShell as Admin):
winget install Ollama.Ollama

# macOS:
brew install ollama

# Linux:
curl -fsSL https://ollama.ai/install.sh | sh
```

### 2. Start Ollama Service

```bash
# Start Ollama server (keep this running)
ollama serve
```

### 3. Download AI Model (one-time setup)

```bash
# Recommended model (4.7GB download)
ollama pull llama3:8b

# Or try alternatives:
# ollama pull mistral:7b     # Faster, smaller (4.1GB)
# ollama pull codellama:7b   # Good for technical discussions (3.8GB)
# ollama pull llama3:13b     # Higher quality (7.4GB)
```

## 🎯 Run the Application

### Option 1: Automated Setup (Recommended)

```bash
# Windows:
setup.bat

# macOS/Linux:
chmod +x setup.sh
./setup.sh
```

### Option 2: Manual Setup

```bash
# 1. Install Python dependencies
pip install -r requirements.txt

# 2. Copy environment config
copy .env.example .env

# 3. Run the application
streamlit run app.py
```

## 🧪 Test Before Using

### Quick Connection Test

```bash
python demo.py test
```

### Full Demo (See it in action)

```bash
python demo.py
```

### Quick Functionality Check

```bash
python demo.py quick
```

## 🌐 Access the App

1. **Open browser** to: http://localhost:8501
2. **Check Ollama status** in the sidebar (should show ✅ Connected)
3. **Start interviewing!**

## 🛠️ Troubleshooting

### ❌ "Ollama Not Connected" Error

```bash
# 1. Check if Ollama is running
curl http://localhost:11434/api/tags

# 2. If not running, start it:
ollama serve

# 3. Verify your model is downloaded:
ollama list

# 4. If no models, download one:
ollama pull llama3:8b
```

### ⚠️ Slow Responses

- **Use smaller model**: `ollama pull mistral:7b`
- **Check CPU usage**: Ollama uses CPU, not GPU by default
- **Close other applications** for better performance

### 🔧 Model Configuration

Edit `.env` file to change models:

```bash
# For faster responses:
OLLAMA_MODEL=mistral:7b

# For better quality:
OLLAMA_MODEL=llama3:13b

# For code-focused interviews:
OLLAMA_MODEL=codellama:7b
```

## 🎯 Usage Tips

### For Best Interview Experience:

1. **Start with beginner level** if new to system design
2. **Think out loud** - explain your reasoning
3. **Ask clarifying questions** first
4. **Consider trade-offs** in your solutions
5. **Use the timer** to practice real interview pressure

### Model Performance Comparison:

- **llama3:8b**: Best balance of speed and quality ⭐
- **mistral:7b**: Fastest, good for practice sessions
- **llama3:13b**: Highest quality, slower responses
- **codellama:7b**: Best for technical deep-dives

## 🎉 You're Ready!

Visit http://localhost:8501 and start your first AI system design interview!

**Remember**: Keep `ollama serve` running in a separate terminal while using the app.
