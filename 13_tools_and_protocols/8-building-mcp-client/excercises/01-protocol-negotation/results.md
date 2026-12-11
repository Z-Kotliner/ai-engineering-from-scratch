### Results – Protocol Negotiation

## Test Scenario

A fake modern server advertises only protocol version 2025-11-25, while the client supports 2026-07-28.

The server returns error -32022 because no mutually supported modern protocol version exists.

### Actual Output
    text
    incompatible: no mutually supported modern version
    PASS: Client rejected incompatible server without sending initialize.

### Verification
    No mutually supported protocol version was found.
    The client rejected the connection.
    Only server/discover was sent.
    No legacy initialize request was sent.

**Outcome**: PASS

### Key Learning

A modern protocol negotiation failure must not trigger an automatic fallback to the legacy initialization handshake.