from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
import time
from app.core.logging_config import log_request
from app.core.jwt import decode_access_token

class RequestLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start = time.time()
        response = await call_next(request)
        duration = time.time() - start

        user_email = None
        auth_header = request.headers.get("Authorization")
        if auth_header:
            try:
                token = auth_header.replace("Bearer ", "")
                payload = decode_access_token(token)
                user_email = payload.get("email")
            except Exception:
                pass  # token invalid, just log as anonymous

        log_request(request, user_email=user_email, duration=duration)
        return response
