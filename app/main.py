from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from app.query_processor import process_query_pipeline

app = FastAPI()

# Point to your templates directory
templates = Jinja2Templates(directory="app/templates")

# Mount static files for CSS/JS
app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/process_query", response_class=HTMLResponse)
async def query_post(request: Request, query: str = Form(...)):
    # Run your end-to-end pipeline
    result = process_query_pipeline(query)

    # Return HTML page with query + results
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "query": query,
            "result": result
        }
    )
