from fastapi import FastAPI
from pyblaze.games import Crash

app = FastAPI()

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

        resultado = []
        for r in records:
            created_at = getattr(r, "created_at", None)
            crash_point = getattr(r, "crash_point", None)

            if created_at is None or crash_point is None:
                continue

            # created_at datetime -> iso
            try:
                created_at_str = created_at.isoformat()
            except Exception:
                created_at_str = str(created_at)

            resultado.append({
                "created_at": created_at_str,
                "crash": float(crash_point)
            })

        return {"ok": True, "items": resultado}

    except Exception as e:
        # em vez de 500 sem explicação, devolve o erro em JSON
        return {"ok": False, "error": str(e)}
