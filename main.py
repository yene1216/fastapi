from fastapi import FastAPI,Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
templates=Jinja2Templates(directory="templates")
app=FastAPI()

posts = [
    {
        "id": 1,
        "title": "Getting Started with FastAPI",
        "author": "Alex",
        "content": "FastAPI is modern and incredibly fast.",
        "published": True
    },
    {
        "id": 2,
        "title": "Django vs. FastAPI",
        "author": "Jordan",
        "content": "One is a toolbox, the other is a full workshop.",
        "published": True
    },
    {
        "id": 3,
        "title": "Future of Python in 2026",
        "author": "Taylor",
        "content": "Python continues to dominate the AI landscape.",
        "published": False
    }
]


@app.get("/")
async def home():
    return {"message":"hello world!"}

@app.get("/hello")
async def template_return(request:Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "name":"yenesew",
            "lastname":"kassie",
            "list":["apple","banana","mango","avocado"],
            "posts":posts
            }
        )

@app.get("/api/posts")
async def get_posts():
    return posts


# returns raw html and prevent displaying these url in docs using include_in_schema=False
@app.get("/html/response",response_class=HTMLResponse,include_in_schema=False)
@app.get("/posts",response_class=HTMLResponse,include_in_schema=False)
async def raW_html_response():
    return f"<h1>{posts[0]["title"]}</h1>"