from fastapi import FastAPI

from .routes import events as events_router


app = FastAPI(
    title="Calendar Service",
    description="A simple calendar service API.",
)


# NOTE: CORS will be required for frontend integration, but it's not configured yet.
# TODO: Add proper CORS middleware before exposing this service to browsers.


@app.get("/health")
async def health_check():
    return {"status": "ok"}


app.include_router(events_router.router, prefix="/events", tags=["events"])


if __name__ == "__main__":
    import uvicorn

    # NOTE: This is just for local dev convenience, not production-ready.
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)


