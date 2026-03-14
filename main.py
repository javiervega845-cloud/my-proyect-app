from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse, FileResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
app = FastAPI()
# Templates
templates = Jinja2Templates(directory="templates")
# Usuario fijo
USERNAME = "admin"
PASSWORD = "1234"
# Servir carpetas tal como están (SIN cambiar tu HTML)
app.mount("/css", StaticFiles(directory="css"), name="css")
app.mount("/js", StaticFiles(directory="js"), name="js")
app.mount("/fonts", StaticFiles(directory="fonts"), name="fonts")
app.mount("/img", StaticFiles(directory="img"), name="img")
# Login page
@app.get("/", response_class=HTMLResponse)
def login_form(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})
# Procesar login
@app.post("/login")
def login(username: str = Form(...), password: str = Form(...)):
    if username == USERNAME and password == PASSWORD:
        return RedirectResponse(url="/dashboard", status_code=303)
    return templates.TemplateResponse("login.html", {
        "request": {},
        "error": "Credenciales incorrectas"
    })
# Dashboard (tu HTML grande)
@app.get("/dashboard")
def dashboard():
    return FileResponse("dashboard.html")