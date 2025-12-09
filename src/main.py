from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes.generate import router as generate_router

app = FastAPI(title="SEO Article Generator")

# Add CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

app.include_router(generate_router, prefix="/api")

@app.get("/health")
def health():
    return {"status": "ok"}
