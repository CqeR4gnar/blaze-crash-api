from fastapi import FastAPI
from pyblaze.games import Crash

app = FastAPI()

@app.get("/crash/history")
def crash_history():
    client = Crash()
    data = client.recent_history()

    # ✅ pega a lista dentro do objeto (RecentHistoryResponse)
    records = getattr(data, "records", None)
    if records is None:
        return []

    resultado = []
    for r in records:
        created_at = getattr(r, "created_at", None)
        crash_point = getattr(r, "crash_point", None)

        if created_at is None or crash_point is None:
            continue

        # created_at é datetime -> ISO string
        try:
            created_at_str = created_at.isoformat()
        except Exception:
            created_at_str = str(created_at)

        resultado.append({
            "created_at": created_at_str,
            "crash": float(crash_point)
        })

    return resultado
