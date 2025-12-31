# 🏠 Local Setup Guide

Quick guide to run the AI/ML Quizzer app locally on your machine.

## Prerequisites

- Python 3.8 or higher
- OpenAI API key

## Step 1: Activate Virtual Environment

If you created a virtual environment called `ai_quizzer`:

```bash
# macOS/Linux
source ai_quizzer/bin/activate

# Windows
ai_quizzer\Scripts\activate
```

If you haven't created one yet:

```bash
python3 -m venv ai_quizzer
source ai_quizzer/bin/activate  # On Windows: ai_quizzer\Scripts\activate
```

## Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- streamlit
- openai
- python-dotenv

## Step 3: Set Up Your API Key

**Option A: Using .env file (Recommended)**

Create a `.env` file in the project root:

```bash
echo "OPENAI_API_KEY=sk-your-actual-key-here" > .env
```

Or manually create `.env` with:
```
OPENAI_API_KEY=sk-your-actual-key-here
```

**Option B: Using environment variable**

```bash
# macOS/Linux
export OPENAI_API_KEY="sk-your-actual-key-here"

# Windows (PowerShell)
$env:OPENAI_API_KEY="sk-your-actual-key-here"

# Windows (CMD)
set OPENAI_API_KEY=sk-your-actual-key-here
```

## Step 4: Test Your API Key (Optional)

```bash
python quick_test.py
```

Or for a comprehensive test:

```bash
python test_api_key.py
```

## Step 5: Run the App

```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`

## Troubleshooting

### "Module not found" errors

Make sure you're in the virtual environment and dependencies are installed:

```bash
pip install -r requirements.txt
```

### API Key not found

1. Check if `.env` file exists: `ls -la .env`
2. Verify the format: `OPENAI_API_KEY=sk-...` (no spaces around `=`)
3. Test with: `python quick_test.py`

### Port already in use

If port 8501 is busy, use a different port:

```bash
streamlit run app.py --server.port 8502
```

### Virtual environment not activating

Make sure you're in the project directory:

```bash
cd /Users/sanujitsahoo/Documents/Experiments/AI_ML_Quizzer_Streamlit
source ai_quizzer/bin/activate
```

## Quick Start Commands

```bash
# 1. Activate venv
source ai_quizzer/bin/activate

# 2. Install dependencies (if not already done)
pip install -r requirements.txt

# 3. Create .env file with your API key
echo "OPENAI_API_KEY=sk-your-key-here" > .env

# 4. Run the app
streamlit run app.py
```

## Next Steps

Once running locally:
1. Select difficulty and topic from the sidebar
2. Click "Generate New Quiz"
3. Start answering questions!

---

**Happy coding! 🚀**

