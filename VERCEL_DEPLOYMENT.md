# Vercel Deployment Guide 🚀

This guide provides step-by-step instructions for deploying the Diet Recipe Generator to Vercel.

## Why This Configuration Works

### ✅ No Proxy Parameter Issues

The code explicitly configures `httpx` to avoid the common Vercel deployment error:

```python
http_client = httpx.Client(
    timeout=60.0,
    limits=httpx.Limits(max_keepalive_connections=5, max_connections=10)
)
client = OpenAI(
    api_key=request.api_key,
    http_client=http_client
)
```

**Key Points:**
- OpenAI SDK 1.x+ doesn't accept a `proxies` parameter directly
- We pass a configured `httpx.Client` instead
- This avoids dependency conflicts between `openai` and `httpx` on Vercel
- Explicit timeout and connection limits prevent hanging requests

### 📦 Pinned Dependencies

The `requirements.txt` includes pinned versions to ensure compatibility:

```
openai==1.51.0      # Latest stable with no proxies parameter
httpx==0.27.2       # Compatible with openai 1.51.0
h11==0.14.0         # HTTP/1.1 protocol support
anyio==4.6.2.post1  # Async I/O support
```

## Quick Deployment Steps

### Method 1: GitHub + Vercel Dashboard (Easiest)

1. **Push to GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Diet Recipe Generator"
   git remote add origin <your-repo-url>
   git push -u origin main
   ```

2. **Deploy on Vercel:**
   - Go to [vercel.com/new](https://vercel.com/new)
   - Click "Import Git Repository"
   - Select your repository
   - Vercel auto-detects settings from `vercel.json`
   - Click "Deploy"
   - Done! 🎉

### Method 2: Vercel CLI (For Developers)

1. **Install Vercel CLI:**
   ```bash
   npm install -g vercel
   ```

2. **Login:**
   ```bash
   vercel login
   ```

3. **Deploy:**
   ```bash
   cd /path/to/food-demo
   vercel
   ```

4. **Follow the prompts:**
   ```
   ? Set up and deploy "~/food-demo"? [Y/n] y
   ? Which scope do you want to deploy to? Your Name
   ? Link to existing project? [y/N] n
   ? What's your project's name? diet-recipe-generator
   ? In which directory is your code located? ./
   ```

5. **Production deployment:**
   ```bash
   vercel --prod
   ```

## Configuration Files Explained

### `vercel.json`

```json
{
  "version": 2,
  "builds": [
    {
      "src": "main.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "main.py"
    }
  ],
  "env": {
    "PYTHON_VERSION": "3.11"
  }
}
```

- **builds**: Tells Vercel to build the Python app from `main.py`
- **routes**: Routes all requests to the FastAPI app
- **env**: Uses Python 3.11 (Vercel's default, compatible with our deps)

### `main.py` Export

```python
# Export the app for Vercel
handler = app
```

This line exports the FastAPI app so Vercel can use it as a serverless function.

## Testing Your Deployment

1. **Visit your deployment URL** (e.g., `https://diet-recipe-generator.vercel.app`)

2. **Test the health endpoint:**
   ```bash
   curl https://your-app.vercel.app/health
   ```

3. **Test recipe generation:**
   - Open the web interface
   - Enter your OpenAI API key
   - Select a diet type
   - Generate a recipe!

## Common Issues & Solutions

### Issue: "Module not found" error

**Solution:** Check that all dependencies are in `requirements.txt`:
```bash
cat requirements.txt
```

### Issue: Timeout errors (>10 seconds on free tier)

**Solution:**
- GPT-4 responses can take time
- Upgrade to Vercel Pro for 60-second timeout
- Or optimize the prompt for faster responses

### Issue: "Invalid OpenAI API key"

**Solution:**
- This is user-side; they need a valid API key
- Check at [platform.openai.com/api-keys](https://platform.openai.com/api-keys)

### Issue: Cold start delays

**Solution:**
- First request after inactivity takes 5-10 seconds (normal)
- Subsequent requests are fast
- This is expected behavior for serverless functions

## Environment Variables (Optional)

If you want to store environment variables on Vercel:

1. Go to your project settings on Vercel
2. Navigate to "Environment Variables"
3. Add variables like:
   - `DEFAULT_MODEL=gpt-4`
   - `MAX_TOKENS=800`

Then access them in code:
```python
import os
model = os.getenv("DEFAULT_MODEL", "gpt-4")
```

## Monitoring & Logs

- **View logs:** Vercel Dashboard → Your Project → Deployments → Logs
- **Function metrics:** Monitor response times and errors
- **Usage:** Track bandwidth and function invocations

## Cost Considerations

### Vercel (Free Tier)
- ✅ 100GB bandwidth/month
- ✅ Unlimited deployments
- ✅ Custom domains
- ⚠️ 10-second execution limit
- ⚠️ Cold starts

### Vercel Pro ($20/month)
- ✅ 1TB bandwidth/month
- ✅ 60-second execution limit
- ✅ Faster edge network
- ✅ Priority support

### OpenAI API Costs
- GPT-4: ~$0.03 per recipe (varies)
- Users provide their own API keys
- No cost to you as the developer

## Security Best Practices

1. **Never store API keys server-side**
   - ✅ Users enter their own keys
   - ✅ Keys sent with each request
   - ✅ Keys never logged or stored

2. **Rate limiting** (optional)
   ```python
   from fastapi import FastAPI, Request
   from slowapi import Limiter, _rate_limit_exceeded_handler
   from slowapi.util import get_remote_address
   
   limiter = Limiter(key_func=get_remote_address)
   app.state.limiter = limiter
   
   @app.post("/generate-recipe")
   @limiter.limit("5/minute")
   async def generate_recipe(request: Request, ...):
       ...
   ```

3. **CORS** (if needed for API access)
   ```python
   from fastapi.middleware.cors import CORSMiddleware
   
   app.add_middleware(
       CORSMiddleware,
       allow_origins=["https://your-frontend.com"],
       allow_methods=["POST"],
       allow_headers=["*"],
   )
   ```

## Next Steps

- ✅ Deploy to Vercel
- 🎨 Customize the UI colors and styles
- 🔧 Add more dietary options (keto, paleo, etc.)
- 📊 Add analytics (Vercel Analytics)
- 🌍 Add custom domain
- 🔐 Add rate limiting
- 📱 Make it a PWA (Progressive Web App)

## Support

- Vercel Docs: [vercel.com/docs](https://vercel.com/docs)
- FastAPI Docs: [fastapi.tiangolo.com](https://fastapi.tiangolo.com)
- OpenAI API Docs: [platform.openai.com/docs](https://platform.openai.com/docs)

Happy deploying! 🚀✨

