# Setup Instructions for AI Resume Analyzer with Ollama

## What Has Been Configured

Your project is now set up to use **Ollama API** with the Llama 3 model instead of OpenAI. Your API key has been saved in the `.env` file.

## Quick Start

### 1. Install Python Dependencies

Open PowerShell in your project directory and run:

```powershell
pip install -r requirements.txt
```

### 2. Your API Key is Already Configured

The `.env` file has been created with your Ollama API key:
```
OLLAMA_API_KEY=3eb82c541de44585b0c9c4ca34393f97.UXzW906e6kzEk8ieIUnLvjwj
```

### 3. Run the Application

```powershell
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## How It Works

### Ollama API Configuration

The application is configured to use Ollama's cloud API with your API key. The code automatically:

1. Loads your API key from the `.env` file
2. Connects to Ollama's API endpoint (`https://api.ollama.ai`)
3. Uses the Llama 3 model for all analysis tasks

### Code Changes Made

All three core modules have been updated:

1. **`core/analyzer.py`** - Resume analysis engine
2. **`core/ats_checker.py`** - ATS compatibility checker
3. **`core/job_matcher.py`** - Job matching system

Each module now uses:
```python
from langchain_community.llms import Ollama

self.llm = Ollama(
    model="llama3",
    temperature=0.3,
    base_url="https://api.ollama.ai",
    headers={"Authorization": f"Bearer {self.api_key}"}
)
```

## Alternative: Using Local Ollama (Optional)

If you want to use Ollama locally instead of the cloud API:

### 1. Install Ollama Desktop

Download from: https://ollama.com/download

### 2. Pull the Llama 3 Model

```powershell
ollama pull llama3
```

### 3. Remove API Key from .env

Edit your `.env` file and comment out or remove the API key:
```
# OLLAMA_API_KEY=3eb82c541de44585b0c9c4ca34393f97.UXzW906e6kzEk8ieIUnLvjwj
```

### 4. The App Will Auto-Connect to Local Ollama

The application will automatically detect that no API key is present and connect to your local Ollama instance at `http://localhost:11434`.

## Features

✅ **Resume Analysis** - Comprehensive AI-powered resume evaluation
✅ **ATS Checker** - Check compatibility with Applicant Tracking Systems
✅ **Job Matcher** - Match resumes to job descriptions with alignment scores
✅ **Career Roadmap** - Get personalized career development guidance

## Cost Comparison

### Ollama Cloud API (Current Setup)
- Uses your API key
- Charged per API call
- Faster response times
- No local installation needed

### Local Ollama (Alternative)
- **FREE** - No API costs
- Runs on your computer
- Requires good CPU/GPU
- Slower on older machines
- Full privacy (data stays local)

## Troubleshooting

### "Connection Error"
- Check your internet connection
- Verify your API key is correct in `.env`
- Ensure the `.env` file is in the project root directory

### "Model Not Found"
- The API uses Llama 3 by default
- If you want to use a different model, edit the model name in the code:
  ```python
  model="llama3"  # Change to "mistral", "phi3", etc.
  ```

### Slow Performance
- Cloud API should be fast
- If using local Ollama, ensure your computer has adequate resources
- Consider using a smaller model like "phi3" for faster responses

## Need Help?

- Check that all dependencies are installed: `pip list`
- Verify Python version: `python --version` (should be 3.8+)
- Make sure the `.env` file exists in the project root
- Check Streamlit is working: `streamlit hello`

## What's Different from OpenAI?

| Feature | OpenAI GPT-4 | Ollama Llama 3 |
|---------|--------------|----------------|
| Cost | Paid per token | Paid API or Free (local) |
| Quality | Excellent | Very Good |
| Speed | Fast | Good |
| Privacy | Data sent to OpenAI | Data sent to Ollama (or local) |
| Setup | API key only | API key or local install |

## Ready to Go!

Your application is fully configured and ready to use with Ollama. Just run:

```powershell
streamlit run app.py
```

Upload a resume PDF and start analyzing! 🚀
