from fastapi import FastAPI

app = FastAPI(
    title="API Secundária Simulador Aposentadoria",
    version="1.0.0",
)

@app.get("/")
async def root():
    return {"message": "Hello World"}