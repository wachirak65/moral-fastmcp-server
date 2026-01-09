#!/usr/bin/env python3
"""
Simple MCP Client to test FastMCP server
"""

import asyncio
import json
import subprocess
import sys
from pathlib import Path

async def test_mcp_connection():
    """Test MCP connection to FastMCP server"""
    try:
        # Start the server
        server_path = Path(__file__).parent / "my_server.py"
        
        print("🚀 Starting FastMCP server for client test...")
        server_process = subprocess.Popen(
            [sys.executable, str(server_path)],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # Wait for startup
        await asyncio.sleep(1)
        
        # Send MCP initialize request
        initialize_request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {
                    "tools": {}
                },
                "clientInfo": {
                    "name": "test-client",
                    "version": "1.0.0"
                }
            }
        }
        
        print("📤 Sending initialize request...")
        request_json = json.dumps(initialize_request) + "\n"
        
        # Send request
        server_process.stdin.write(request_json)
        server_process.stdin.flush()
        
        # Wait for response
        await asyncio.sleep(1)
        
        # Try to read response
        try:
            response = server_process.stdout.readline()
            if response:
                print(f"📥 Server response: {response.strip()}")
                return True
            else:
                print("❌ No response from server")
                return False
        except Exception as e:
            print(f"❌ Error reading response: {e}")
            return False
        
    except Exception as e:
        print(f"❌ Client test failed: {e}")
        return False
    finally:
        if 'server_process' in locals():
            server_process.terminate()
            server_process.wait()

if __name__ == "__main__":
    asyncio.run(test_mcp_connection())
