from fastapi import FastAPI

app=FastAPI(title="JOB TRACKER")


@app.get("/")
async def home():
    return{"message":"welcome to job tracker api"}


@app.get("/health")
async def health():
    return{"health":"ok"}