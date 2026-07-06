from fastapi import FastAPI

app = FastAPI(title="Mini CI/CD Demo")


@app.get("/health")
def health_check():
    """Used by CI smoke tests and load balancers to confirm the app is alive."""
    return {"status": "ok"}


@app.get("/add")
def add_numbers(a: int, b: int):
    """Example endpoint: GET /add?a=2&b=3"""
    return {"result": a + b}
