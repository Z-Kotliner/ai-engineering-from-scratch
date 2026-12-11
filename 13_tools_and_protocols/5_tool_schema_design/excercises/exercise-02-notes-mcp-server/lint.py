from shared.tool_schema_linter import report
from server import NOTES_MCP_REGISTRY

def main() -> None:
    print()
    report("NOTES_MCP_REGISTRY", NOTES_MCP_REGISTRY)

if __name__ == "__main__":
    main()