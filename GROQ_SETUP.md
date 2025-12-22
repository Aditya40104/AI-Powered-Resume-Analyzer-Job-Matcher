# 🚀 Groq API Setup Guide

## Why Groq Instead of Google Gemini?

✅ **FREE with generous limits**
- 14,400 requests per day (FREE tier)
- 30,000 tokens per minute
- No credit card required

✅ **Faster than Google Gemini**
- Ultra-fast inference
- Better for production apps

✅ **Perfect for deployment**
- Multiple users won't exhaust your quota quickly
- No billing surprises

## 🔑 Get Your FREE Groq API Key

### Step 1: Create Account
1. Go to: **https://console.groq.com/**
2. Click "Sign In" or "Sign Up"
3. Sign up with Google/GitHub (instant)

### Step 2: Create API Key
1. After login, go to: **https://console.groq.com/keys**
2. Click "Create API Key"
3. Give it a name (e.g., "Resume Analyzer")
4. Click "Submit"
5. **Copy the API key** (starts with `gsk_...`)

### Step 3: Add to Your Project
Open `.env` file and replace with your new key:
```
GROQ_API_KEY=gsk_your_actual_key_here
```

## 📊 Groq Free Tier Limits

| Metric | Free Tier |
|--------|-----------|
| Requests per day | 14,400 |
| Tokens per minute | 30,000 |
| Requests per minute | 30 |
| Cost | **$0** |

**This means:**
- ~600 resume analyses per day
- Perfect for personal projects
- Great for portfolio/demo apps

## 🆚 Comparison

| Feature | Google Gemini | Groq |
|---------|---------------|------|
| Free requests/day | ~1,500 | 14,400 |
| Speed | Medium | Very Fast |
| Cost | Free tier only | Always free |
| Credit card needed | Sometimes | No |
| Best for | Testing | Production |

## 🚀 Next Steps

1. **Get API Key:** https://console.groq.com/keys
2. **Update .env file** with your new key
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Run app:**
   ```bash
   streamlit run app.py
   ```

## 🌐 For Deployment

When deploying to Streamlit Cloud:
1. Add `GROQ_API_KEY` in Secrets (not `GOOGLE_API_KEY`)
2. Keep the same format:
   ```toml
   GROQ_API_KEY = "gsk_your_key_here"
   ```

---

**Need help?** Groq documentation: https://console.groq.com/docs/
