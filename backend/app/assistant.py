from sqlalchemy import text


def answer_question(question: str, engine) -> dict:
    q = question.strip().lower()

    with engine.connect() as conn:
        if "highest average price" in q or "most expensive category" in q:
            result = conn.execute(
                text("""
                    SELECT category, avg_price
                    FROM mart_category_summary
                    ORDER BY avg_price DESC
                    LIMIT 1
                """)
            ).fetchone()

            if result:
                row = dict(result._mapping)
                return {
                    "question": question,
                    "answer": f"The category with the highest average price is '{row['category']}' with an average price of {row['avg_price']:.2f}."
                }

        if "premium" in q:
            result = conn.execute(
                text("""
                    SELECT total_products
                    FROM mart_price_band_summary
                    WHERE price_band = 'premium'
                    LIMIT 1
                """)
            ).fetchone()

            if result:
                row = dict(result._mapping)
                return {
                    "question": question,
                    "answer": f"There are {row['total_products']} premium products."
                }

        if "biggest category" in q or "most products" in q:
            result = conn.execute(
                text("""
                    SELECT category, total_products
                    FROM mart_category_summary
                    ORDER BY total_products DESC
                    LIMIT 1
                """)
            ).fetchone()

            if result:
                row = dict(result._mapping)
                return {
                    "question": question,
                    "answer": f"The biggest category is '{row['category']}' with {row['total_products']} products."
                }

        if "pipeline" in q and "run" in q:
            result = conn.execute(
                text("""
                    SELECT id, status, rows_extracted, rows_loaded_raw, rows_loaded_staging
                    FROM pipeline_runs
                    ORDER BY id DESC
                    LIMIT 1
                """)
            ).fetchone()

            if result:
                row = dict(result._mapping)
                return {
                    "question": question,
                    "answer": (
                        f"The latest pipeline run #{row['id']} finished with status '{row['status']}'. "
                        f"It extracted {row['rows_extracted']} rows, loaded {row['rows_loaded_raw']} raw rows, "
                        f"and {row['rows_loaded_staging']} staging rows."
                    )
                }

    return {
    "question": question,
    "answer": (
        "I can answer questions about:\n"
        "- product categories\n"
        "- price ranges (budget, mid-range, premium)\n"
        "- pipeline runs\n"
        "Try asking something like:\n"
        "'Which category has the highest average price?'"
    )
}