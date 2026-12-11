import os
import random 
from fastmcp import FastMCP

mcp = FastMCP('RemoteFastMCPServer')

@mcp.tool()
def add_numbers(a :int , b : int) -> int :
    'Function will add two numbers a and b and return the result.'
    return a+ b

@mcp.resource("Info://Server")
def Server_Info():
    'Get Information about this server'
    info = {
        "name": "RemoteFastMCPServer",
        "version": "1.0.0",
        "description": "This is a remote FastMCP server that provides various tools and resources.",
        "author": "Gaurav Rastogi",
        "license": "MIT"
    }
    return info

if __name__ == "__main__":
    mcp.run(transport='http', host='0.0.0.0', port=8000)
    #mcp.run()