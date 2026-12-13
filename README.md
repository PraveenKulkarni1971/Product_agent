# Product Description Agent

## Run with Docker (needs Docker Desktop, or Docker Engine with Compose v2)
```bash
cd product-agent
cp .env.example .env        # then add OPENROUTER_API_KEY
docker compose up --build -d
docker compose logs -f api  # Ctrl+C stops following, not the app
```

## Test it (second terminal)
```bash
curl http://localhost:8000/health
curl -X POST http://localhost:8000/api/v1/descriptions \
  -H "Content-Type: application/json" \
  -d '{"product_name": "Smart Water Bottle"}'
```
Swagger UI: http://localhost:8000/docs

Stop with `docker compose down`.

## Run without Docker (Python 3.10+)
```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
cp .env.example .env        # then add OPENROUTER_API_KEY
uvicorn app.main:app --reload
```

## Tests (no API key or network calls)
```bash
pip install pytest httpx
python -m pytest
```

## Windows PowerShell request
```powershell
Invoke-RestMethod -Method Post -Uri http://localhost:8000/api/v1/descriptions -ContentType "application/json" -Body '{"product_name":"Smart Water Bottle"}'
```
