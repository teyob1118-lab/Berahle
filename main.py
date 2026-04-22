from fastapi import FastAPI
import pandas as pd

app = FastAPI()

@app.get("/")
def home():
    return {"message": "API is working"}

@app.get("/data")
def get_data():
    df = pd.read_excel("../berahle_district_template_v2.xlsx")
    return df.to_dict(orient="records")
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)