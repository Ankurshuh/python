from fastapi import FastAPI, HTTPException
from pymongo import MongoClient
from pydantic import BaseModel
from bson import ObjectId

app = FastAPI()

uri = "mongodb+srv://ankurshukla123:iZyUoUrhWsrgpAHh@cluster0.dt0junk.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
client = MongoClient(uri)
db = client["flashcards_db"]
flashcards_collection = db["flashcards"]

class Flashcard(BaseModel):
    question: str
    answer: str
    tag: str

def flashcard_serializer(card) -> dict:
    return {
        "id": str(card["_id"]),
        "question": card["question"],
        "answer": card["answer"],
        "tag": card["tag"]
    }

@app.post("/add/flashcards/")
def add_flashcard(flashcard: Flashcard):
    result = flashcards_collection.insert_one(flashcard.dict())
    return {"id": str(result.inserted_id)}

@app.get("/flashcards/")
def get_flashcards():
    cards = flashcards_collection.find()
    return [flashcard_serializer(card) for card in cards]

@app.get("/flashcards/{card_id}")
def get_flashcard(card_id: str):
    card = flashcards_collection.find_one({"_id": ObjectId(card_id)})
    if card:
        return flashcard_serializer(card)
    raise HTTPException(status_code=404, detail="Flashcard not found")

@app.delete("/flashcards/{card_id}")
def delete_flashcard(card_id: str):
    result = flashcards_collection.delete_one({"_id": ObjectId(card_id)})
    if result.deleted_count:
        return {"msg": "Deleted successfully"}
    raise HTTPException(status_code=404, detail="Flashcard not found")
@app.put("/flashcards/{card_id}")
def update_flashcard(card_id: str, flashcard: Flashcard):
    result = flashcards_collection.update_one(
        {"_id": ObjectId(card_id)},
        {"$set": flashcard.dict()}
    )
    if result.matched_count:
        return {"msg": "Updated successfully"}
    raise HTTPException(status_code=404, detail="Flashcard not found")
@app.get("/")
def read_root():
    return {"msg": "Welcome to the Flashcards API"}
