# 🚀 Deployment Guide

This guide will help you deploy the AI/ML Quizzer app to Streamlit Cloud.

## Quick Deployment Checklist

- [ ] Code is pushed to GitHub
- [ ] Streamlit Cloud account created
- [ ] OpenAI API key ready
- [ ] App deployed and secrets configured

## Step-by-Step Deployment

### 1. Prepare Your Code

Make sure your code is ready:

```bash
# Check that all files are present
ls -la

# Verify requirements.txt exists
cat requirements.txt

# Test locally first
streamlit run app.py
```

### 2. Push to GitHub

If you haven't already:

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Ready for deployment"

# Add remote (replace with your repo URL)
git remote add origin https://github.com/yourusername/your-repo-name.git

# Push to GitHub
git push -u origin main
```

**Important**: Make sure `.env` and `saved_concepts.csv` are in `.gitignore` (they should be).

### 3. Deploy to Streamlit Cloud

1. **Go to Streamlit Cloud**: [share.streamlit.io](https://share.streamlit.io)

2. **Sign in** with your GitHub account

3. **Click "New app"**

4. **Fill in the details**:
   - **Repository**: Select your repository
   - **Branch**: `main` (or your default branch)
   - **Main file path**: `app.py`
   - **App URL**: Choose a custom subdomain (optional)

5. **Click "Deploy"**

### 4. Configure Secrets

After deployment, configure your OpenAI API key:

1. **Go to your app's settings**: Click the "⋮" menu → "Settings"

2. **Navigate to "Secrets"** tab

3. **Add your API key**:
   ```toml
   OPENAI_API_KEY = "sk-your-actual-key-here"
   ```

4. **Click "Save"**

5. **Wait for redeploy**: The app will automatically redeploy with your secrets

### 5. Verify Deployment

1. **Check the app loads**: Visit your app URL
2. **Test quiz generation**: Try generating a quiz
3. **Verify API key works**: If you see an error, double-check your secrets

## Environment Detection

The app automatically detects whether it's running:
- **Locally**: Uses `.env` file or environment variables
- **In Streamlit Cloud**: Uses `st.secrets`

No code changes needed! The app handles both environments automatically.

## Troubleshooting

### App Won't Deploy

- Check that `app.py` is in the root directory
- Verify `requirements.txt` is present and correct
- Check GitHub repository is public (or you have Streamlit Cloud Pro)

### API Key Not Working

- Verify the secret is named exactly `OPENAI_API_KEY`
- Check there are no extra spaces or quotes in the secret value
- Make sure the API key starts with `sk-`
- Try redeploying after saving secrets

### Import Errors

- Check `requirements.txt` includes all dependencies
- Verify Python version compatibility (Streamlit Cloud uses Python 3.9+)

### File Write Issues

- `saved_concepts.csv` may not persist in cloud (this is normal)
- The app will show a warning if file writes fail
- This doesn't affect quiz functionality

## Updating Your App

After making changes:

1. **Commit and push to GitHub**:
   ```bash
   git add .
   git commit -m "Your update message"
   git push
   ```

2. **Streamlit Cloud will automatically redeploy** (usually within 1-2 minutes)

3. **Check the deployment status** in your Streamlit Cloud dashboard

## Custom Domain (Optional)

Streamlit Cloud supports custom domains:

1. Go to your app's Settings
2. Click "Custom domain"
3. Follow the instructions to configure your domain

## Cost

- **Streamlit Cloud**: Free for public repos
- **OpenAI API**: Pay-as-you-go (very affordable for this use case)
- **Total**: Essentially free for personal/educational use

## Security Best Practices

- ✅ Never commit API keys to GitHub
- ✅ Use Streamlit secrets for cloud deployment
- ✅ Use `.env` files locally (already in `.gitignore`)
- ✅ Regularly rotate API keys
- ✅ Monitor API usage in OpenAI dashboard

## Support

If you encounter issues:

1. Check the [Streamlit Cloud docs](https://docs.streamlit.io/streamlit-community-cloud)
2. Review the troubleshooting section above
3. Check your app's logs in Streamlit Cloud dashboard

---

**Happy Deploying! 🎉**

