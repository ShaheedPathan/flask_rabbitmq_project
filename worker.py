from celery import Celery

from database import SessionLocal
from models import Item

celery = Celery(
    "worker",
    broker="pyamqp://guest:guest@localhost:5672//"
)


@celery.task
def process_item(item_id):

    print("Processing item:", item_id)

    db = SessionLocal()

    item = db.query(Item).filter(Item.id == item_id).first()

    if item:

        item.status = "completed"

        db.commit()

        print(f"Item {item_id} marked completed")

    db.close()