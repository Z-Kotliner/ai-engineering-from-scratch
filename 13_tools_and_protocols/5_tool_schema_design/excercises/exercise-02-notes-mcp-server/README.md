#### Exercise 02 – Design a Notes MCP Server

### Objective

Design and implement an MCP server for a notes application using atomic tools and a dedicated prompt.

The goal is to apply the tool schema design principles from the lesson, ensuring that each tool has a clear responsibility, well-defined inputs, and meaningful descriptions.

### Requirements

Implement the following capabilities:

### Tools
```
 1. list_notes – Retrieve the available notes.
 2. search_notes – Search notes based on a query.
 3. create_note – Create a new note.
 4. update_note – Update an existing note.
 5. delete_note – Delete an existing note.
```
### Prompt
 1. summarize – Create a prompt that guides the summarization of notes.


### Implementation
The MCP server is implemented in server.py.

The implementation includes:
```
 - Atomic tool definitions.
 - Clear tool names and descriptions.
 - Well-defined input schemas.
 - Appropriate required fields and types.
 - A dedicated summarization prompt.
```
### Validation
Validate the tool registry using the tool description
linter developed in Exercise 01.

The linter checks tool names, descriptions, input schemas,
and tool design rules.

**Target:** Zero linter findings.
