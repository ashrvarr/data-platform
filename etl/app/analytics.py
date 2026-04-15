from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models import StgProduct, CategorySummary, PriceBandSummary


def build_category_summary(db: Session):
    results = (
        db.query(
            StgProduct.product_category,
            func.count(StgProduct.product_id),
            func.avg(StgProduct.product_price)
        )
        .group_by(StgProduct.product_category)
        .all()
    )

    db.query(CategorySummary).delete()

    for category, count, avg_price in results:
        summary = CategorySummary(
            category=category,
            total_products=count,
            avg_price=float(avg_price)
        )
        db.add(summary)

    db.commit()

from app.models import StgProduct, CategorySummary, PriceBandSummary



def build_price_band_summary(db: Session):
    db.query(PriceBandSummary).delete()

    products = db.query(StgProduct).all()

    bands = {
        "budget": [],
        "mid_range": [],
        "premium": []
    }

    for product in products:
        price = product.product_price

        if price < 50:
            bands["budget"].append(price)
        elif price < 200:
            bands["mid_range"].append(price)
        else:
            bands["premium"].append(price)

    for band_name, prices in bands.items():
        if prices:
            summary = PriceBandSummary(
                price_band=band_name,
                total_products=len(prices),
                avg_price=sum(prices) / len(prices)
            )
            db.add(summary)

    db.commit()