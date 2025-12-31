# 🧠 AI/ML Interview Revision Tool

An interactive Streamlit application for practicing AI/ML interview questions with AI-generated quizzes.

## Features

- 🎯 **Multiple Difficulty Levels**: Easy, Medium, Hard
- 📚 **Various Topics**: Statistics, ML Concepts, Unsupervised, Supervised, Generative AI, Transformers, and Mixed
- ✅ **Real-time Scoring**: Track your progress as you answer questions
- 💡 **Detailed Explanations**: Learn from each answer with comprehensive explanations
- 💾 **Save Concepts**: Save important concepts for later review
- 📊 **Performance Analysis**: Identify weak areas with Google search links
- 🎨 **Modern UI**: Clean, vibrant design with excellent readability

## Quick Start

### Local Development

1. **Clone or download this repository**

2. **Create a virtual environment** (recommended):
   ```bash
   python3 -m venv ai_quizzer
   source ai_quizzer/bin/activate  # On Windows: ai_quizzer\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up your OpenAI API key**:

   **Option A: Using .env file (Recommended for local)**
   ```bash
   # Create a .env file in the project root
   echo "OPENAI_API_KEY=sk-your-actual-key-here" > .env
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

5. **Run the application**:
   ```bash
   streamlit run app.py
   ```

6. **Open your browser** to the URL shown (usually `http://localhost:8501`)

### Test Your API Key

Before running the app, you can test if your API key is configured correctly:

```bash
python quick_test.py
```

Or run the comprehensive test:

```bash
python test_api_key.py
```

## Deployment to Streamlit Cloud

### Prerequisites

1. A GitHub account
2. A Streamlit Cloud account (free at [streamlit.io/cloud](https://streamlit.io/cloud))
3. Your OpenAI API key

### Steps

1. **Push your code to GitHub**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```

2. **Deploy to Streamlit Cloud**:
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Select your repository and branch
   - Set the main file path to: `app.py`
   - Click "Deploy"

3. **Add your API key as a secret**:
   - In your Streamlit Cloud app, go to "Settings" → "Secrets"
   - Add the following:
     ```toml
     OPENAI_API_KEY = "sk-your-actual-key-here"
     ```
   - Click "Save"
   - The app will automatically redeploy

### Important Notes for Cloud Deployment

- ✅ The app automatically detects if it's running in Streamlit Cloud and uses secrets
- ✅ File writes (like `saved_concepts.csv`) may be restricted in cloud environments
- ✅ Your API key is securely stored in Streamlit's secrets management
- ✅ The app works the same way locally and in the cloud

## Project Structure

```
AI_ML_Quizzer_Streamlit/
├── app.py                 # Main Streamlit application
├── requirements.txt        # Python dependencies
├── .gitignore            # Git ignore rules
├── .env                   # Local API key (not committed to git)
├── README.md              # This file
├── SECURITY.md            # Security best practices
├── test_api_key.py        # Comprehensive API key test
└── quick_test.py          # Quick API key test
```

## Configuration

### Environment Variables

The app supports multiple ways to configure the API key (in priority order):

1. **Streamlit Cloud Secrets** (for cloud deployment)
2. **Environment Variable** (`OPENAI_API_KEY`)
3. **`.env` file** (for local development)

### Dependencies

- `streamlit>=1.28.0` - Web framework
- `openai>=1.0.0` - OpenAI API client
- `python-dotenv>=1.0.0` - Environment variable management

## Usage

1. **Select Settings**: Choose difficulty level and topic from the sidebar
2. **Generate Quiz**: Click "Generate New Quiz" to create 10 questions
3. **Answer Questions**: Select your answer and click "Submit"
4. **Review Feedback**: See if you're correct and read the explanation
5. **Save Concepts**: Click "Save Concept" to save important explanations
6. **View Results**: After completing all questions, see your score and weak areas

## Security

- ✅ Never commit API keys to version control
- ✅ Use environment variables or secrets management
- ✅ The `.env` file is automatically ignored by git
- ✅ See `SECURITY.md` for detailed security guidelines

## Troubleshooting

### API Key Issues

If you see an error about the API key:

1. **Check if it's set**:
   ```bash
   python quick_test.py
   ```

2. **Verify the format**: API keys should start with `sk-`

3. **For Streamlit Cloud**: Make sure you added it in Settings → Secrets

### Import Errors

If you get import errors:

```bash
pip install -r requirements.txt
```

### Port Already in Use

If port 8501 is busy:

```bash
streamlit run app.py --server.port 8502
```

## Contributing

Feel free to submit issues or pull requests!

## License

This project is open source and available for personal and educational use.

## Support

For issues or questions:
- Check the troubleshooting section above
- Review `SECURITY.md` for API key setup
- Test your API key with `test_api_key.py`

---

**Happy Learning! 🚀**

