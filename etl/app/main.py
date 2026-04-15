from app.extract import extract_products
from app.transform import transform_products
from app.load import load_raw_products, load_stg_products
from app.analytics import build_category_summary, build_price_band_summary
from app.validate import validate_raw_products

from app.logging_service import (
    create_pipeline_run,
    mark_pipeline_success,
    mark_pipeline_failed,
)

from app.db import Base, engine, SessionLocal


def main():
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    run = create_pipeline_run(db)

    try:
        raw_df = extract_products()
        validate_raw_products(raw_df)
        clean_df = transform_products(raw_df)

        load_raw_products(raw_df, db)
        print(f"Loaded {len(raw_df)} rows into raw_products")

        load_stg_products(clean_df, db)
        print(f"Loaded {len(clean_df)} rows into stg_products")

        build_category_summary(db)
        print("Built mart_category_summary")

        build_price_band_summary(db)
        print("Built mart_price_band_summary")

        mark_pipeline_success(
            db=db,
            run=run,
            rows_extracted=len(raw_df),
            rows_loaded_raw=len(raw_df),
            rows_loaded_staging=len(clean_df),
        )

    except Exception as e:
        db.rollback()
        mark_pipeline_failed(db, run, str(e))
        raise

    finally:
        db.close()


if __name__ == "__main__":
    main()