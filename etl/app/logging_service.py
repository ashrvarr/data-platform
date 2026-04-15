from datetime import datetime
from sqlalchemy.orm import Session
from app.models import PipelineRun


def create_pipeline_run(db: Session) -> PipelineRun:
    run = PipelineRun(
        status="running",
        started_at=datetime.utcnow(),
        rows_extracted=0,
        rows_loaded_raw=0,
        rows_loaded_staging=0
    )
    db.add(run)
    db.commit()
    db.refresh(run)
    return run


def mark_pipeline_success(
    db: Session,
    run: PipelineRun,
    rows_extracted: int,
    rows_loaded_raw: int,
    rows_loaded_staging: int
) -> None:
    run.status = "success"
    run.finished_at = datetime.utcnow()
    run.rows_extracted = rows_extracted
    run.rows_loaded_raw = rows_loaded_raw
    run.rows_loaded_staging = rows_loaded_staging
    db.commit()


def mark_pipeline_failed(
    db: Session,
    run: PipelineRun,
    error_message: str
) -> None:
    run.status = "failed"
    run.finished_at = datetime.utcnow()
    run.error_message = error_message[:1000]
    db.commit()