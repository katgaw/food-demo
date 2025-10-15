from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel
from openai import OpenAI
import httpx
import os
from pathlib import Path

app = FastAPI(title="Diet Recipe Generator", version="1.0.0")

# Serve static files
static_dir = Path(__file__).parent / "static"
static_dir.mkdir(exist_ok=True)

# OpenAI client (will be initialized per request with user's API key)
class RecipeRequest(BaseModel):
    api_key: str
    diet_type: str

class RecipeResponse(BaseModel):
    recipe: str

@app.get("/", response_class=HTMLResponse)
async def read_root():
    """Serve the main HTML page"""
    html_file = Path(__file__).parent / "index.html"
    if html_file.exists():
        return FileResponse(html_file)
    return HTMLResponse(content="<h1>Welcome to Diet Recipe Generator</h1>")

@app.post("/generate-recipe", response_model=RecipeResponse)
async def generate_recipe(request: RecipeRequest):
    """Generate a recipe based on dietary preferences"""
    
    if not request.api_key:
        raise HTTPException(status_code=400, detail="API key is required")
    
    if request.diet_type not in ["vegetarian", "vegan", "no_restrictions"]:
        raise HTTPException(status_code=400, detail="Invalid diet type")
    
    try:
        # Initialize OpenAI client with user's API key
        # Using explicit httpx client to avoid Vercel proxy issues
        http_client = httpx.Client(
            timeout=60.0,
            limits=httpx.Limits(max_keepalive_connections=5, max_connections=10)
        )
        client = OpenAI(
            api_key=request.api_key,
            http_client=http_client
        )
        
        # Create appropriate prompt based on diet type
        diet_descriptions = {
            "vegetarian": "vegetarian (no meat or fish, but dairy and eggs are okay)",
            "vegan": "vegan (no animal products at all)",
            "no_restrictions": "with no dietary restrictions"
        }
        
        prompt = f"""Create a simple, delicious dinner recipe that is {diet_descriptions[request.diet_type]}.

Please format the recipe with:
- Recipe name
- Prep time and cook time
- List of ingredients
- Step-by-step instructions
- A brief description

Keep it simple and realistic for a weeknight dinner."""

        # Call GPT-4
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a helpful chef assistant who creates simple, delicious recipes."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.8,
            max_tokens=800
        )
        
        recipe = response.choices[0].message.content
        
        return RecipeResponse(recipe=recipe)
    
    except Exception as e:
        error_message = str(e)
        if "invalid_api_key" in error_message or "Incorrect API key" in error_message:
            raise HTTPException(status_code=401, detail="Invalid OpenAI API key")
        else:
            raise HTTPException(status_code=500, detail=f"Error generating recipe: {error_message}")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

# Export the app for Vercel
handler = app

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

