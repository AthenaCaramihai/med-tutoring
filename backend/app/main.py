from fastapi import FastAPI

app = FastAPI(
    title="Med Tutoring API",
    description="API for the Med Tutoring platform",
    version="1.0.0",
)


@app.get("/")
async def root():
    return {"message": "Welcome to Med Tutoring API"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
