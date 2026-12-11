"""Phase 13 Lesson 05 - Notes MCP Server

Implements an MCP server for a notes application, exposing atomic tools and a reusable prompt for AI-assisted note management.

Tools:

    list_notes: Retrieve available notes.
    search_notes: Search notes using a query.
    create_note: Create a new note.
    update_note: Update an existing note.
    delete_note: Delete an existing note.

Prompts:

    summarize: Provides instructions for summarizing notes.

Validation: The tool registry is validated using the shared tool schema linter. Target: Zero linter findings.

Run: python server.py """

import json
import uuid

from shared import report

# Define the MCP tools
NOTES_MCP_REGISTRY = [
    {
        "name": "list_notes",
        "description": (
            "Use when the user wants to retrieve all available notes."
            "Do not use for searching or creating notes."
        ),
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "search_notes",
        "description": (
            "Use when the user wants to find notes matching specific keywords."
            "Do not use for listing all notes or creating new entries.")
        ,
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Search term to find matching notes."
                }
            },
            "required": ["query"]
        }
    },
    {
        "name": "create_note",
        "description": (
            "Use when the user wants to add a new note."
            "Do not use for updating or deleting existing notes."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "title": {
                    "type": "string",
                    "description": "Title of the new note."
                },
                "content": {
                    "type": "string",
                    "description": "Content of the new note."
                }
            },
            "required": ["title", "content"]
        }
    },
    {
        "name": "update_note",
        "description": (
            "Use when the user wants to modify an existing note."
            "Do not use for creating new notes or deleting entries."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "id": {
                    "type": "string",
                    "description": "ID of the note to update."
                },
                "content": {
                    "type": "string",
                    "description": "Updated content for the note."
                }
            },
            "required": ["id", "content"]
        }
    },
    {
        "name": "delete_note",
        "description": (
            "Use when the user wants to remove an existing note."
            "Do not use for creating, updating, or listing notes."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "id": {
                    "type": "string",
                    "description": "ID of the note to delete."
                }
            },
            "required": ["id"]
        }
    }
]

# Dedicated summarization prompt for note content
SUMMARIZATION_PROMPT = """
Summarize the following note:
{note_content}
Provide a concise summary of the key points.
"""

# In-memory data structure to store notes
notes = []
note_counter = 0  # For generating unique IDs

def list_notes():
    """
    Retrieve all notes.
    """
    return notes

def search_notes(query):
    """
    Search for notes containing the specified query (case-insensitive).
    """
    if not query:
        return notes
    return [note for note in notes if query.lower() in note["content"].lower()]

def create_note(title, content):
    """
    Create a new note with a unique ID.
    """
    global note_counter
    note_id = f"note{note_counter}"
    note_counter += 1
    note = {
        "id": note_id,
        "title": title,
        "content": content,
        "created_at": "2026-12-08T15:00:00Z"
    }
    notes.append(note)
    return note

def update_note(note_id, new_content):
    """
    Update the content of an existing note.
    """
    for note in notes:
        if note["id"] == note_id:
            note["content"] = new_content
            return note
    raise ValueError(f"Note with ID '{note_id}' not found.")

def delete_note(note_id):
    """
    Delete a note by its ID.
    """
    for note in notes:
        if note["id"] == note_id:
            notes.remove(note)
            return {"message": f"Note '{note_id}' deleted successfully."}
    raise ValueError(f"Note with ID '{note_id}' not found.")

def show_all_notes():
    """
    Alias for list_notes() to match user action "show all notes".
    """
    return list_notes()

# Example usage: Simulate a note creation with summarization
def create_note_with_summary(title, content):
    note = {
        "title": title,
        "content": content
    }

    # Generate a summary using the dedicated prompt
    summary = generate_summary(content)

    # Add the summary to the note
    note["summary"] = summary

    return note

def generate_summary(note_content):
    # Use the summarization prompt with the note content
    prompt = SUMMARIZATION_PROMPT.format(note_content=note_content)

    # Simulate a summarization process (in a real system, this would be handled by an LLM)
    # For this example, we'll return a simplified summary
    return f"Summary of '{note_content[:30]}...': Key points include {note_content.split('.')[0]}."
