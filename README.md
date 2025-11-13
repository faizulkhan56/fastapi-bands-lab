# FastAPI Fundamentals — Bands Lab (Complete Beginner Project)

A complete, beginner-friendly FastAPI project that teaches you how to:
- Define routes with decorators (`@app.get`, `@app.post`, etc.)
- Use Python **type hints** and **Pydantic models** for validation
- Handle **query parameters**, **request bodies**, and **nested schemas**
- Understand the difference between **raw returns** vs **`response_model`** (response validation)
- Run locally with **Uvicorn**, test via **Swagger UI**, and explore common pitfalls

> This lab is designed so an absolute beginner can read this README, follow the steps, and complete the experiment successfully.

---

## 📦 Project Structure

```
fastapi-bands-lab/
├── app.py                  # Main FastAPI app with endpoints and models
├── requirements.txt        # Python dependencies
├── tests/
│   └── quick_tests.http    # Ready-to-run HTTP tests (VSCode REST Client format)
└── README.md               # This guide
```

---

## 👩‍💻 Prerequisites

- Python 3.10+ recommended
- Terminal access
- (Optional) VSCode + REST Client extension (for `tests/quick_tests.http`)

---

## 🚀 Quickstart

1) **Create & activate a virtual environment**
```bash
python3 -m venv venv-fastapi
source venv-fastapi/bin/activate   # Windows: venv-fastapi\Scripts\activate
```

2) **Install dependencies**
```bash
pip install -r requirements.txt
```

3) **Run the server**
```bash
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

4) **Open the docs**
- Swagger UI: http://localhost:8000/docs  
- ReDoc: http://localhost:8000/redoc

> If you’re using Poridhi’s LoadBalancer, bind to `0.0.0.0` (as above), open port 8000 on the VM, and point the LB to your VM’s `wt0` IP:8000.

---

## 🧠 Theory — What you’re actually learning

### FastAPI in one paragraph
FastAPI is a high-performance Python web framework for building APIs. It uses **type hints** to auto-generate OpenAPI docs and **Pydantic** for data validation. It runs on **Starlette** (ASGI) and is typically served by **Uvicorn** (an ASGI server).

### Pydantic & Validation
- A Pydantic model (e.g., `class Band(BaseModel)`) defines your **data schema**.
- Incoming request bodies and outgoing responses can be **validated** against this schema.
- This guarantees structure and types (e.g., `id: int`, `name: str`).

### `response_model` vs. “just return anything”
- Without `response_model`, FastAPI returns whatever you send (not validated).
- With `response_model=List[Band]`, FastAPI:
  - **Validates** your output
  - **Filters** extra fields
  - Documents the response schema in Swagger

### Query parameters
`genre: str` in a function parameter tells FastAPI to read `?genre=...` from the URL and treat it as a **string**. Example:
```
/bands_by_genre?genre=rock
```

### Async endpoints
Using `async def` lets FastAPI handle many requests at once without blocking.

---

## 🧩 Endpoints Overview

All endpoints are documented in Swagger (`/docs`). Highlights:

- `GET /` — Health/welcome
- `GET /bands` — Return all bands (validated response)
- `GET /bands_by_genre?genre=Rock` — Filter via query param (case-insensitive)
- `GET /bands_with_albums` — Demonstrates **nested models**
- `POST /bands` — Add a new band (validated request body)
- `PUT /bands/{band_id}` — Replace an existing band
- `DELETE /bands/{band_id}` — Remove a band

**Note:** This project uses an **in-memory** list. Restarting the server resets the data.

---

## 🛠️ Try It — Curl & REST Client

### Curl
```bash
# Get all bands
curl -s http://localhost:8000/bands | jq

# Filter by genre
curl -s "http://localhost:8000/bands_by_genre?genre=rock" | jq

# Add a band
curl -s -X POST http://localhost:8000/bands   -H "Content-Type: application/json"   -d '{"id": 5, "name": "Radiohead", "genre": "Alternative"}' | jq

# Update a band (replace)
curl -s -X PUT http://localhost:8000/bands/5   -H "Content-Type: application/json"   -d '{"id": 5, "name": "Radiohead", "genre": "Alt-Rock"}' | jq

# Delete a band
curl -i -X DELETE http://localhost:8000/bands/5
```

### VSCode REST Client
Open `tests/quick_tests.http` and click **Send Request** above any block.

---

## 🧯 Common Errors & Fixes

### ❌ `ERROR: Could not import module "main"`
- You ran `uvicorn main:app ...` but your file is `app.py`.
- ✅ Fix: `uvicorn app:app --reload --host 0.0.0.0 --port 8000` from the folder that contains `app.py`.

### ❌ 404 Not Found for `/bands`
- The server is not running, wrong port, or wrong host.
- Or you’re hitting `/band` instead of `/bands`.
- ✅ Check terminal logs and URL spelling.

### ❌ Validation error when POSTing
- Your JSON body doesn’t match the `Band` model.
- ✅ Example of a valid body:
  ```json
  { "id": 7, "name": "Muse", "genre": "Alternative" }
  ```

---

## 🧪 Exercises (Optional, but recommended)

1. **Add pagination** to `GET /bands` using `skip` and `limit` query params.
2. **Prevent duplicate names** by checking `name` uniqueness, not just `id`.
3. **Add partial updates** with `PATCH /bands/{id}` and an update model with all fields optional.
4. **Add CORS** for a frontend to consume this API.

---

## 🧰 Implementation Notes

- All data is stored in Python lists to keep the lab simple.
- In production, replace lists with a database (PostgreSQL, SQLite, etc.) and a proper repository/service layer.
- The `response_model` ensures clean, documented, validated output.

---

## ✅ Done!
If you can run the server, call endpoints from Swagger, and add a band via POST — you’ve completed the lab 🎉

If you need help extending this into a **Dockerized** or **database-backed** version, ask and we’ll build the next lab.
