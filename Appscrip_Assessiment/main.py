from fastapi import FastAPI, Depends, HTTPException, Request, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from starlette.responses import PlainTextResponse

from auth import verify_token
from services.search import fetch_sector_news
from services.ai import analyze_sector
from utils.validator import validate_sector

app = FastAPI(
    title="Trade Opportunities API",
    version="1.0.0",
)

security = HTTPBearer()  

limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(request: Request, exc):
    return PlainTextResponse("Rate limit exceeded", status_code=429)


@app.get("/analyze/{sector}")
@limiter.limit("5/minute")
async def analyze(
    request: Request,
    sector: str,
    credentials: HTTPAuthorizationCredentials = Security(security),  
):
    verify_token(credentials)  

    validate_sector(sector)

    news = await fetch_sector_news(sector)
    if not news:
        raise HTTPException(status_code=500, detail="Failed to fetch market data")

    return analyze_sector(sector, news)
