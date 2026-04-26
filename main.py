from fastapi import FastAPI, UploadFile, Form
import random

app = FastAPI()

@app.post("/analyze")
async def analyze(image: UploadFile, budget: str = Form(...)):

    # пока без AI (чтобы точно работало)
    gifts = [
        "Наушники",
        "Смарт-часы",
        "Парфюм",
        "Рюкзак",
        "Фитнес-браслет",
        "Портативная колонка"
    ]

    return {
        "gifts": random.sample(gifts, 3)
    }
