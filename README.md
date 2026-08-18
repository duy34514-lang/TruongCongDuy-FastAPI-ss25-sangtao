# FlashMove RBAC + CORS API

FastAPI demo implementing:
- 3 roles: DISPATCHER, DRIVER, CUSTOMER_SUPPORT
- Custom middleware using `X-Role-Identity`
- Central endpoint permission map
- 403 JSON response for unauthorized roles
- SQLAlchemy + MySQL
- CORS whitelist for exactly:
  - https://driver.flashmove.io
  - https://hub.flashmove.io
- Methods: GET, POST, PATCH
- Allowed CORS headers: Content-Type, X-Role-Identity

## 1. Create database

In MySQL Workbench:

```sql
CREATE DATABASE flashmove_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

## 2. Configure environment

Copy `.env.example` to `.env` and set your MySQL password.

Example:
`DATABASE_URL=mysql+pymysql://root:password@localhost:3306/flashmove_db`

## 3. Install

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## 4. Run

```bash
uvicorn app.main:app --reload
```

Swagger:
`http://127.0.0.1:8000/docs`

## Important security note

This assignment explicitly requires the role to come from `X-Role-Identity`, so the middleware follows that requirement.

In a production system, **do not trust a client-controlled role header**. A real system should authenticate the user with a signed JWT/session and derive the role from trusted server-side claims/database data. CORS is also not an authorization mechanism; RBAC must remain enforced on the backend.

## Test examples

Dispatcher:
```bash
curl -X POST http://127.0.0.1:8000/api/v1/orders/assign ^
  -H "Content-Type: application/json" ^
  -H "X-Role-Identity: DISPATCHER" ^
  -d "{\"order_id\":1,\"driver_id\":10}"
```

Driver can update status:
```bash
curl -X PATCH http://127.0.0.1:8000/api/v1/orders/status ^
  -H "Content-Type: application/json" ^
  -H "X-Role-Identity: DRIVER" ^
  -d "{\"order_id\":1,\"status\":\"DELIVERED\"}"
```

Customer support cannot update status:
```bash
curl -X PATCH http://127.0.0.1:8000/api/v1/orders/status ^
  -H "Content-Type: application/json" ^
  -H "X-Role-Identity: CUSTOMER_SUPPORT" ^
  -d "{\"order_id\":1,\"status\":\"DELIVERED\"}"
```

Expected:
```json
{"status":"Rejected","reason":"Unauthorized action for this role"}
```
