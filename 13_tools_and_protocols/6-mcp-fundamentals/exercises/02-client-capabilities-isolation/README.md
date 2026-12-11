### Exercise 02 – Client Capabilities Isolation

## Test Scenario

Two consecutive requests were sent:
```
  1.The first request included client capabilities.
  2.The second request omitted client capabilities.
 ```

### Initial Result

The second request was rejected with JSON-RPC error -32602 because client capabilities are required by the request validator.

### Additional Test

The second request was modified to include an empty capabilities object ({}).

The server accepted the request and returned a successful tools/list response.

### Conclusion

The implementation does not reuse client capabilities between requests. The validation layer requires the capabilities field to be present, but the dispatch logic does not retain or reuse its value.