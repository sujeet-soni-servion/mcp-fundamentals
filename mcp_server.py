from mcp.server import MCPServer
import httpx2

mcp=MCPServer("General Services")


@mcp.tool(title="Search employees")
async def search_employee(emp_name:str, limit:int=5):
    """Returns employees searched by name from dummy employees db"""
    async with httpx2.AsyncClient() as client:
        try:
            response = await client.get("https://jsonconsole.com/api/employees.json", timeout=30.0)
            response.raise_for_status()
            data = response.json()
        except Exception as e:
            raise RuntimeError(f"Failed to fetch employees: {e}") from e
    needle = emp_name.strip().lower()
    return [emp for emp in data if needle in emp["name"].lower()][:limit]

@mcp.tool(title="search products")
async def search_products(product_name:str, limit:int=10) -> list[dict]:
    """Search products by product name from dummy products dataset"""
    response=httpx2.get("https://jsonconsole.com/api/products.json", timeout=30.0)
    response.raise_for_status()
    products=response.json()
    needle=product_name.lower()
    return [p for p in products if needle in p["name"].lower()][:limit]

def main():
    # Initialize and run the server
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()