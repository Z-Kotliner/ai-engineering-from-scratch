#### Exercise 01 – Protocol Version Validation

### Objective

Verify that the MCP server correctly handles requests using an unsupported protocol version.

### Test Scenario

Change the protocol version in an MCP request to 2027-01-01 and verify that the server rejects the request appropriately.

### Expected Behaviour

The server should:

  - Reject the unsupported protocol version.
  - Return JSON-RPC error code -32022.
  - Include an error message indicating that the protocol version is unsupported.
  - Advertise the supported protocol version in the error data. 
  
### Expected Result

The server should reject the request and identify the supported protocol version.

### Actual Result
 PASS – The server rejected the request and returned the expected error.

### Evidence
    - request.json
    - response.json

### References
AI Engineering from Scratch – MCP Fundamentals