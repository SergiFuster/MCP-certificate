from fastmcp import FastMCP

# Crea un servidor
mcp = FastMCP("My MCP Server")

# Añadele tools
@mcp.tool
def greet(name: str) -> str:
    return f"Hello, {name}!"

# Ejecuta el servidor
if __name__ == "__main__":
    mcp.run()
