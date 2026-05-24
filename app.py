import requests
import threading
import time
from config import QUEUE_NAME
from flask import Flask, request, jsonify

from database import engine, SessionLocal
from models import Base, Item

from worker import process_item

app = Flask(__name__)

Base.metadata.create_all(bind=engine)


@app.route("/")
def home():
    return "Database Connected"


@app.route("/add_item", methods=["POST"])
def add_item():

    # Read JSON body
    data = request.get_json()

    # Extract item
    item_name = data.get("item")

    # Create DB session
    db = SessionLocal()

    # Create DB object
    new_item = Item(
        item=item_name,
        status="pending"
    )

    # Add to DB
    db.add(new_item)

    # Save permanently
    db.commit()

    # Refresh object
    db.refresh(new_item)

    # Send async task to Celery
    process_item.delay(new_item.id)

    # Close DB
    db.close()

    return jsonify({
        "message": "Item added successfully",
        "item": item_name,
        "status": "pending"
    }), 202

@app.route("/test", methods=["GET"])
def test_threading():

    delay_value = request.args.get("delay_value")

    start_time = time.time()

    threads = []

    for i in range(5):

        thread = threading.Thread(
            target=make_request,
            args=(delay_value,)
        )

        threads.append(thread)

        thread.start()

    for thread in threads:
        thread.join()

    end_time = time.time()

    total_time = end_time - start_time

    return jsonify({
        "time_taken": round(total_time, 2)
    }), 200

def make_request(delay_value):

    url = f"https://httpbin.org/delay/{delay_value}"

    response = requests.get(url)

    return response.status_code

if __name__ == "__main__":
    app.run(debug=True)
