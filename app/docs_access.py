from ipaddress import ip_address

from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import PlainTextResponse, Response


class LocalDocsMiddleware(BaseHTTPMiddleware):
    """Allow documentation requests only from loopback addresses."""

    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        """Reject documentation requests from non-local clients."""
        if request.url.path.rstrip("/") in {"/docs", "/redoc", "/openapi.json"}:
            try:
                local = request.client is not None and ip_address(request.client.host).is_loopback
            except ValueError:
                local = False
            if not local :
                return PlainTextResponse("Documentation is available only locally", status_code=403)
        return await call_next(request)