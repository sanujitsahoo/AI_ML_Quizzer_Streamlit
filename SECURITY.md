# 🔐 Securing Your OpenAI API Key

## Best Practices

**Never commit your API key to version control!** Always use environment variables or `.env` files.

## Method 1: Environment Variables (Recommended)

### macOS/Linux (Terminal)
```bash
export OPENAI_API_KEY="sk-your-actual-key-here"
```

To make it permanent, add to `~/.zshrc` or `~/.bashrc`:
```bash
echo 'export OPENAI_API_KEY="sk-your-actual-key-here"' >> ~/.zshrc
source ~/.zshrc
```

### Windows (Command Prompt)
```cmd
set OPENAI_API_KEY=sk-your-actual-key-here
```

### Windows (PowerShell)
```powershell
$env:OPENAI_API_KEY="sk-your-actual-key-here"
```

To make it permanent in PowerShell, add to your profile:
```powershell
[System.Environment]::SetEnvironmentVariable('OPENAI_API_KEY', 'sk-your-actual-key-here', 'User')
```

## Method 2: .env File (Easier for Development)

1. Create a `.env` file in the project root:
```bash
touch .env
```

2. Add your API key:
```
OPENAI_API_KEY=sk-your-actual-key-here
```

3. The app will automatically load it (requires `python-dotenv` package)

**Important:** The `.env` file is already in `.gitignore` and won't be committed to git.

## Method 3: Streamlit Secrets (For Streamlit Cloud)

If deploying to Streamlit Cloud, use Streamlit's secrets management:

1. Create `.streamlit/secrets.toml`:
```toml
OPENAI_API_KEY = "sk-your-actual-key-here"
```

2. Update `app.py` to check Streamlit secrets:
```python
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY") or st.secrets.get("OPENAI_API_KEY", "")
```

## Verify It's Working

Run the app and check if it can connect:
```bash
streamlit run app.py
```

If you see an error about the API key, the environment variable isn't set correctly.

## Security Checklist

- ✅ API key is in `.gitignore`
- ✅ No hardcoded keys in source code
- ✅ Using environment variables or `.env` file
- ✅ `.env` file is not committed to git
- ✅ Never share your API key publicly

