"""
Pulse — Competitive Intelligence SaaS for FinTech
Main FastAPI application entry point.
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from app.core.database import Base, engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


# Create FastAPI application instance
app = FastAPI(
    title="Pulse",
    description="Competitive intelligence for FinTech companies",
    version="0.1.0",
    lifespan=lifespan,
)


@app.get("/", response_class=HTMLResponse)
async def root() -> str:
    """Landing page — temporary placeholder."""
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="utf-8">
        <title>Pulse</title>
        <style>
            body {
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
                background: #0a0a0a;
                color: #f5f5f5;
                display: flex;
                align-items: center;
                justify-content: center;
                min-height: 100vh;
                margin: 0;
            }
            .container {
                text-align: center;
                max-width: 600px;
                padding: 2rem;
            }
            h1 {
                font-size: 3rem;
                font-weight: 600;
                margin: 0 0 1rem;
                background: linear-gradient(135deg, #6366f1 0%, #a855f7 100%);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                background-clip: text;
            }
            p {
                font-size: 1.1rem;
                color: #a1a1aa;
                line-height: 1.6;
            }
            .status {
                display: inline-block;
                margin-top: 2rem;
                padding: 0.5rem 1rem;
                background: rgba(99, 102, 241, 0.15);
                border: 1px solid rgba(99, 102, 241, 0.3);
                border-radius: 999px;
                font-size: 0.85rem;
                color: #818cf8;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Pulse 🚀</h1>
            <p>Competitive intelligence for FinTech companies.<br>Coming soon.</p>
            <div class="status">● Server is running</div>
        </div>
    </body>
    </html>
    """


@app.get("/health")
async def health_check() -> dict:
    """Health check endpoint — used by uptime monitors and tests."""
    return {"status": "ok", "service": "pulse", "version": "0.1.0"}