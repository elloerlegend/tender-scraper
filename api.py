from fastapi import FastAPI
from scraper import get_tenders

app = FastAPI()

@app.get("/tenders")
def read_tenders(max: int = 100):
    return get_tenders(max)
