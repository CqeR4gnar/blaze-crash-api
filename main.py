from fastapi import FastAPI
from pyblaze.games import Crash

app = FastAPI()

@app.get("/")
def root():
    return {"ok": True, "service": "blaze-crash-api"}

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/crash/history")
def crash_history():
    try:
        client = Crash()
        data = client.recent_history()

        records = getattr(data, "records", None)
        if not records:
            return {"ok": True, "items": [], "note": "Sem records no retorno"}

        items = []
        for r in records:
            created_at = getattr(r, "created_at", None)
            crash_point = getattr(r, "crash_point", None)
            if created_at is None or crash_point is None:
                continue

            items.append({
                "created_at": created_at.isoformat(),
                "crash": float(crash_point)
            })

        return {"ok": True, "items": items}

    except Exception as e:
        return {"ok": False, "error": str(e)}
