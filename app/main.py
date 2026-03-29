from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path

app = FastAPI(title="Zaheer AI", description="CCTV Analytics Dashboard for Restaurants")

BASE_DIR = Path(__file__).resolve().parent

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

templates = Jinja2Templates(directory=BASE_DIR / "templates")


@app.get("/", response_class=HTMLResponse)
async def overview(request: Request):
    return templates.TemplateResponse("overview.html", {"request": request, "active_page": "overview"})


@app.get("/operations", response_class=HTMLResponse)
async def operations(request: Request):
    return templates.TemplateResponse("operations.html", {"request": request, "active_page": "operations"})


@app.get("/safety-compliance", response_class=HTMLResponse)
async def safety_compliance_1(request: Request):
    return templates.TemplateResponse("safety_compliance_1.html", {"request": request, "active_page": "safety"})


@app.get("/safety-compliance/2", response_class=HTMLResponse)
async def safety_compliance_2(request: Request):
    return templates.TemplateResponse("safety_compliance_2.html", {"request": request, "active_page": "safety"})


@app.get("/customer-analytics", response_class=HTMLResponse)
async def customer_analytics(request: Request):
    return templates.TemplateResponse("customer_analytics.html", {"request": request, "active_page": "customer"})


@app.get("/security", response_class=HTMLResponse)
async def security_1(request: Request):
    return templates.TemplateResponse("security_1.html", {"request": request, "active_page": "security"})


@app.get("/security/2", response_class=HTMLResponse)
async def security_2(request: Request):
    return templates.TemplateResponse("security_2.html", {"request": request, "active_page": "security"})


@app.get("/cameras-zones", response_class=HTMLResponse)
async def cameras_zones(request: Request):
    return templates.TemplateResponse("cameras_zones.html", {"request": request, "active_page": "cameras"})


@app.get("/alerts", response_class=HTMLResponse)
async def alerts_1(request: Request):
    return templates.TemplateResponse("alerts_1.html", {"request": request, "active_page": "alerts"})


@app.get("/alert-detail", response_class=HTMLResponse)
async def alert_detail(request: Request):
    return templates.TemplateResponse("alert_detail.html", {"request": request, "active_page": "alerts"})


@app.get("/alerts/2", response_class=HTMLResponse)
async def alerts_2(request: Request):
    return templates.TemplateResponse("alerts_2.html", {"request": request, "active_page": "alerts"})


@app.get("/reports", response_class=HTMLResponse)
async def reports(request: Request):
    return templates.TemplateResponse("reports.html", {"request": request, "active_page": "reports"})


@app.get("/settings", response_class=HTMLResponse)
async def settings(request: Request):
    return templates.TemplateResponse("settings.html", {"request": request, "active_page": "settings"})
