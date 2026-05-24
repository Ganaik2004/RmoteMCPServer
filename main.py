from fastmcp import FastMCP
import random
import json

mcp = FastMCP("This the my first remote server")
@mcp.tool
def add_number(a : int , b : int ) -> int :
    return a+b
@mcp.tool
def random_number(n : int) -> list[int] :
    return [random.randint(1,6) for i in range(n)]

@mcp.resource("info://server")
def server_info() -> str:
    info = {
        'Name' : "Simpe Calculator Info",
        "Version" : "1.0.0",
        "Discription" : "A basic MCP server with Math tools",
        "Tools" : ['add_number','random_number'],
        'Author' : 'Ganaik Deshmukh'
    }
    return json.dump(info,indent=2)

if __name__=="__main__" :
    mcp.run(transport='http',host = "0.0.0.0",port = 8000)
    


