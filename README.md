# 🍽️ Diet Recipe Generator

A beautiful and simple FastAPI application that generates personalized dinner recipes using GPT-4 based on your dietary preferences.

## Features

- 🌱 **Dietary Options**: Choose from Vegetarian, Vegan, or No Restrictions
- 🤖 **AI-Powered**: Uses GPT-4 to generate creative and delicious recipes
- 🎨 **Beautiful UI**: Modern, responsive design with smooth animations
- 🔒 **Secure**: Your OpenAI API key is sent securely and never stored

## Prerequisites

- Python 3.13 (or compatible version)
- OpenAI API Key ([Get one here](https://platform.openai.com/api-keys))

## Installation

1. Clone or download this repository

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

1. Start the FastAPI server:
```bash
python main.py
```

Or alternatively:
```bash
uvicorn main:app --reload
```

2. Open your browser and navigate to:
```
http://localhost:8000
```

3. Enter your OpenAI API key and select your dietary preference

4. Click "Generate Recipe" and enjoy your personalized dinner recipe!

## Deploying to Vercel 🚀

This application is ready to deploy to Vercel with zero configuration!

### Prerequisites
- A [Vercel account](https://vercel.com/signup) (free)
- [Vercel CLI](https://vercel.com/docs/cli) (optional, for command-line deployment)

### Option 1: Deploy via Vercel Dashboard (Recommended)

1. Push your code to a Git repository (GitHub, GitLab, or Bitbucket)

2. Go to [vercel.com](https://vercel.com) and sign in

3. Click "Add New" → "Project"

4. Import your repository

5. Vercel will automatically detect the configuration from `vercel.json`

6. Click "Deploy"

7. Your app will be live at `https://your-project-name.vercel.app`

### Option 2: Deploy via Vercel CLI

1. Install Vercel CLI:
```bash
npm install -g vercel
```

2. Login to Vercel:
```bash
vercel login
```

3. Deploy from your project directory:
```bash
vercel
```

4. Follow the prompts, and your app will be deployed!

### Important Notes for Vercel Deployment

- ✅ **No Proxy Issues**: The app uses explicit `httpx` configuration to avoid dependency conflicts with the OpenAI library on Vercel
- ✅ **Python 3.11**: Vercel uses Python 3.11 by default (compatible with our dependencies)
- ✅ **Serverless**: The app runs as a serverless function on Vercel
- ✅ **Auto-scaling**: Vercel automatically scales based on traffic
- ⚠️ **Cold Starts**: First request after inactivity may take 5-10 seconds
- ⚠️ **Timeouts**: Free tier has 10-second execution limit; Pro has 60 seconds

### Vercel Configuration

The project includes `vercel.json` which configures:
- Python runtime
- Build settings
- Route handling

No additional configuration needed!

### Testing Your Deployment

Once deployed:
1. Visit your Vercel URL
2. Enter your OpenAI API key (never stored on the server)
3. Select your diet preference
4. Generate a recipe!

### Updating Your Deployment

Any push to your connected Git branch will automatically trigger a new deployment on Vercel.

## API Endpoints

### `GET /`
Serves the main HTML interface

### `POST /generate-recipe`
Generates a recipe based on dietary preferences

**Request Body:**
```json
{
  "api_key": "your-openai-api-key",
  "diet_type": "vegetarian" | "vegan" | "no_restrictions"
}
```

**Response:**
```json
{
  "recipe": "Your generated recipe here..."
}
```

### `GET /health`
Health check endpoint

## Dependencies

- **fastapi==0.115.4** - Modern web framework
- **uvicorn==0.32.0** - ASGI server
- **openai==1.51.0** - OpenAI API client (no proxies parameter)
- **pydantic==2.9.2** - Data validation
- **python-multipart==0.0.12** - Form data parsing
- **httpx==0.27.2** - HTTP client (pinned to avoid conflicts)
- **h11==0.14.0** - HTTP/1.1 support
- **anyio==4.6.2.post1** - Async I/O

All dependencies are compatible with Python 3.13 and Vercel's Python 3.11 runtime.

## Security Notes

- Your API key is sent with each request and is never stored on the server
- Make sure to keep your OpenAI API key secure and never share it publicly
- The app runs locally by default (localhost:8000)

## Screenshots

The app features:
- A beautiful gradient background
- Interactive diet selection cards
- Smooth animations and transitions
- Clear recipe display with formatting
- Loading states and error handling

## Troubleshooting

**Port already in use:**
```bash
uvicorn main:app --host 0.0.0.0 --port 8001
```

**API Key errors:**
- Make sure your OpenAI API key is valid and active
- Check that you have sufficient credits in your OpenAI account

**Module not found:**
- Ensure all dependencies are installed: `pip install -r requirements.txt`

## License

Free to use and modify as needed!

Enjoy creating delicious recipes! 👨‍🍳✨

