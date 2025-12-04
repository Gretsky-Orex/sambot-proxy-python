from fastapi import FastAPI, Query, HTTPException
import requests

app = FastAPI()

GAS_URL = "https://script.google.com/macros/s/AKfycbw7dckhcdz7gAdqeTGmqALtPHYhFW0OlusPoZ_74liVGrHYkRGyzdForDpD2ijWbg5xBg/usercontent"

@app.get("/price")
def get_price(brand: str = Query(...), model: str = Query(...)):
    try:
        r = requests.get(
            GAS_URL,
            params={"brand": brand, "model": model},
            allow_redirects=True,
            timeout=10,
        )

        if r.status_code != 200:
            raise HTTPException(
                status_code=502,
                detail=f"GAS error: {r.status_code} {r.text[:200]}",
            )

        return r.json()

    except requests.RequestException as e:
        raise HTTPException(status_code=502, detail=str(e))
