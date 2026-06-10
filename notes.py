from fastapi import FastAPI

app = FastAPI()

notes = []


@app.get("/")
def home():
    return {"message": "Welcome to Notes App"}


# Create
@app.post("/notes")
def add_note(note: str):
    notes.append(note)
    return {"message": "Note added successfully"}


# Read
@app.get("/notes")
def get_notes():
    return notes


# Update
@app.put("/notes/{note_id}")
def update_note(note_id: int, new_note: str):
    if note_id < len(notes):
        notes[note_id] = new_note
        return {
            "message": "Note updated successfully",
            "updated_note": new_note
        }

    return {"error": "Note not found"}


# Delete
@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    if note_id < len(notes):
        deleted_note = notes.pop(note_id)
        return {
            "message": "Note deleted successfully",
            "deleted_note": deleted_note
        }

    return {"error": "Note not found"}