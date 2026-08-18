import json

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse


ROLE_PERMISSIONS = {
    "POST": {
        "/api/v1/orders/assign": {"DISPATCHER"},
    },
    "PATCH": {
        "/api/v1/orders/status": {"DISPATCHER", "DRIVER"},
    },
    "GET": {
        "/api/v1/orders/track": {
            "DISPATCHER",
            "DRIVER",
            "CUSTOMER_SUPPORT",
        },
    },
}


class RBACMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        method = request.method.upper()
        path = request.url.path

        # CORS preflight is handled by CORSMiddleware.
        # It must not be blocked by the role middleware.
        if method == "OPTIONS":
            return await call_next(request)

        # Only enforce RBAC for endpoints registered in the permission map.
        required_roles = ROLE_PERMISSIONS.get(method, {}).get(path)

        if required_roles is None:
            return await call_next(request)

        role = request.headers.get("X-Role-Identity", "").strip().upper()

        if role not in required_roles:
            return JSONResponse(
                status_code=403,
                content={
                    "status": "Rejected",
                    "reason": "Unauthorized action for this role",
                },
            )

        # Store the validated role for downstream handlers.
        request.state.role = role

        return await call_next(request)
