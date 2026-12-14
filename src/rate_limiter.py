import time
from fastapi import HTTPException
from src.config import settings


request_history: dict[str, list[float]] = {}

def check_rate_limit(client_id: str):
    current_time = time.time()
    if client_id not in request_history:
        request_history[client_id] = []
    
    request_history[client_id] = [
        timestamp
        for timestamp in request_history[client_id]
        if current_time - timestamp < settings.RATE_LIMIT_WINDOW
    ]
    
    if len(request_history[client_id]) >= settings.RATE_LIMIT:
        raise HTTPException(
            status_code=429,
            detail="Too many requests. Please try again later."
        )
    
    request_history[client_id].append(current_time)