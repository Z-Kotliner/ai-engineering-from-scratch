## Exercise 03 – Destructive Tool Authorization

### Objective

Add a destructive notes_delete tool to the Notes MCP server and enforce authorization inside its executor.

### Source Code

The original MCP server implementation is provided by AI Engineering from Scratch.

The original server code was retained, with the necessary additions and modifications made to implement this exercise.

### Implementation
 - Added notes_delete to the tool registry and executor mapping.
 - Added the destructiveHint: true annotation to identify the tool as destructive.
 - Implemented exec_notes_delete() to validate the note ID, check authorization, and delete the note.
 - Used the server-side environment variable MCP_ALLOW_DELETE to control deletion permissions.
 - Protected built-in seed notes using _BASE_NOTES.
 - Returned authorization failures as MCP tool errors (isError: true).

### Authorization Rules
    Condition	                                    Expected behaviour
    MCP_ALLOW_DELETE=false	                            Deletion denied
    MCP_ALLOW_DELETE=true, seed note	            Deletion denied
    MCP_ALLOW_DELETE=true, user-created note	    Deletion allowed

### Test Results

The following scenarios are tested:

 - Unauthorized deletion is rejected.
 - Built-in seed notes cannot be deleted.
 - Authorized deletion of user-created notes succeeds.
 - Nonexistent note IDs are rejected.

 
### Key Learnings
 - destructiveHint is a UX hint, not a security control.
 - Authorization must be enforced inside the tool executor.
 - Server-side permissions must not rely on client-supplied authorization claims.
 - Tool execution errors should be distinguished from JSON-RPC protocol errors.

### Conclusion

Implemented a destructive MCP tool with server-side authorization and protection for built-in notes.

