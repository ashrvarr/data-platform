from fastapi import FastAPI
from sqlalchemy import create_engine, text
import os
from pydantic import BaseModel
from app.assistant import answer_question

app = FastAPI(title="Smart Data Platform API")

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@db:5432/etl_sales"
)

engine = create_engine(DATABASE_URL)


@app.get("/")
def root():
    return {"message": "Data Platform API"}


@app.get("/products")
def get_products(limit: int = 10):
    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT * FROM stg_products LIMIT :limit"),
            {"limit": limit}
        )
        rows = [dict(row._mapping) for row in result]
    return rows


@app.get("/analytics/category-summary")
def get_category_summary():
    with engine.connect() as conn:
        result = conn.execute(
            text("""
                SELECT category, total_products, avg_price
                FROM mart_category_summary
                ORDER BY total_products DESC
            """)
        )
        rows = [dict(row._mapping) for row in result]
    return rows


@app.get("/analytics/price-band-summary")
def get_price_band_summary():
    with engine.connect() as conn:
        result = conn.execute(
            text("""
                SELECT price_band, total_products, avg_price
                FROM mart_price_band_summary
                ORDER BY id
            """)
        )
        rows = [dict(row._mapping) for row in result]
    return rows


@app.get("/analytics/pipeline-runs")
def get_pipeline_runs(limit: int = 10):
    with engine.connect() as conn:
        result = conn.execute(
            text("""
                SELECT id, started_at, finished_at, status,
                       rows_extracted, rows_loaded_raw, rows_loaded_staging,
                       error_message
                FROM pipeline_runs
                ORDER BY id DESC
                LIMIT :limit
            """),
            {"limit": limit}
        )
        rows = [dict(row._mapping) for row in result]
    return rows

# assistant
class QuestionRequest(BaseModel):
    question: str

@app.post("/assistant/ask")
def ask_assistant(payload: QuestionRequest):
    return answer_question(payload.question, engine)