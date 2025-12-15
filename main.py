from fastapi import FastAPI, UploadFile
import csv
import io

from models.soldier import Soldier

app = FastAPI()


@app.post("/uassignWithCsv")
def upload_csv(file: UploadFile):

    # Validate that the uploaded file is a CSV
    if file.content_type != "text/csv":
        return {"error": "File must be a CSV"}

    # Read file bytes
    content = file.file.read().decode("utf-8")

    # Parse CSV
    reader = csv.reader(io.StringIO(content))
    header = next(reader)
    rows = list(reader)

    for line in rows:
        print(line)

    return {
        "message": f"Successfully processed CSV with {len(rows)} rows",
    }
@app.get("/space")
def avaliable_room(full_rooms: int, not_full: int, empty_rooms: int):
    number_of_full_rooms = int
    partial_rooms = int
    empty_room = int

@app.get("/waitingList")
def soldiers_in_pending(number_of_soldier: int):
    return

@app.get("/search")
def search_soldier(name: str):
    return












