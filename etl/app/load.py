from sqlalchemy.orm import Session
from app.models import RawProduct, StgProduct


def load_raw_products(df, db: Session):
    db.query(RawProduct).delete()

    for _, row in df.iterrows():
        raw_product = RawProduct(
            source_product_id=int(row["id"]),
            raw_title=row["title"],
            raw_price=float(row["price"]),
            raw_category=row["category"]
        )
        db.add(raw_product)

    db.commit()


def load_stg_products(df, db: Session):
    db.query(StgProduct).delete()
    
    for _, row in df.iterrows():
        stg_product = StgProduct(
            product_id=int(row["product_id"]),
            product_name=row["product_name"],
            product_price=float(row["product_price"]),
            product_category=row["product_category"]
        )
        db.add(stg_product)

    db.commit()