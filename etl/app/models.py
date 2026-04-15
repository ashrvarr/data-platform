from sqlalchemy import Column, Integer, String, Float, Text, DateTime
from datetime import datetime
from app.db import Base


class RawProduct(Base):
    __tablename__ = "raw_products"

    id = Column(Integer, primary_key=True, index=True)
    source_product_id = Column(Integer, nullable=False)
    raw_title = Column(Text, nullable=False)
    raw_price = Column(Float, nullable=False)
    raw_category = Column(String, nullable=False)


class StgProduct(Base):
    __tablename__ = "stg_products"

    product_id = Column(Integer, primary_key=True, index=True)
    product_name = Column(String, nullable=False)
    product_price = Column(Float, nullable=False)
    product_category = Column(String, nullable=False)


class CategorySummary(Base):
    __tablename__ = "mart_category_summary"

    id = Column(Integer, primary_key=True, index=True)
    category = Column(String, nullable=False)
    total_products = Column(Integer, nullable=False)
    avg_price = Column(Float, nullable=False)


class PipelineRun(Base):
    __tablename__ = "pipeline_runs"

    id = Column(Integer, primary_key=True, index=True)
    started_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    finished_at = Column(DateTime, nullable=True)
    status = Column(String, nullable=False)
    rows_extracted = Column(Integer, default=0)
    rows_loaded_raw = Column(Integer, default=0)
    rows_loaded_staging = Column(Integer, default=0)
    error_message = Column(Text, nullable=True)


class PriceBandSummary(Base):
    __tablename__ = "mart_price_band_summary"

    id = Column(Integer, primary_key=True, index=True)
    price_band = Column(String, nullable=False)
    total_products = Column(Integer, nullable=False)
    avg_price = Column(Float, nullable=False)