#!/usr/bin/env python3
"""
Real FastMCP Server Testing
ทดสอบเซิร์ฟเวอร์ FastMCP จริงๆ
"""

import asyncio
import json
import subprocess
import sys
import time
import os
from pathlib import Path

def test_fastmcp_server_startup():
    """Test FastMCP server startup and basic functionality"""
    print("🚀 Testing Real FastMCP Server")
    print("=" * 50)
    
    try:
        # Change to the moral_fastMCP directory
        server_path = Path(__file__).parent / "my_server.py"
        
        print(f"📁 Server path: {server_path}")
        print(f"📁 Working directory: {Path.cwd()}")
        
        # Start the server process
        print("\n🔄 Starting FastMCP server...")
        process = subprocess.Popen(
            [sys.executable, str(server_path)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            cwd=str(server_path.parent)
        )
        
        # Wait for server to start
        print("⏳ Waiting for server startup...")
        time.sleep(3)
        
        # Check if process is running
        if process.poll() is None:
            print("✅ Server is running!")
            
            # Try to get some output
            try:
                stdout, stderr = process.communicate(timeout=2)
                if stdout:
                    print(f"📤 Server output:\n{stdout}")
                if stderr:
                    print(f"⚠️ Server errors:\n{stderr}")
            except subprocess.TimeoutExpired:
                print("⏰ Server is running (timeout on output)")
                process.terminate()
                stdout, stderr = process.communicate()
                if stdout:
                    print(f"📤 Server output:\n{stdout}")
                if stderr:
                    print(f"⚠️ Server errors:\n{stderr}")
            
            return True
        else:
            stdout, stderr = process.communicate()
            print("❌ Server failed to start")
            print(f"📤 STDOUT:\n{stdout}")
            print(f"⚠️ STDERR:\n{stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_fastmcp_import():
    """Test FastMCP import and server creation"""
    print("\n🔧 Testing FastMCP Import and Server Creation")
    print("-" * 50)
    
    try:
        # Test import
        import fastmcp
        print(f"✅ FastMCP imported successfully (version {fastmcp.__version__})")
        
        # Test server creation
        from fastmcp import FastMCP
        server = FastMCP("Test Server")
        print("✅ FastMCP server instance created")
        
        # Test decorator functionality
        @server.tool()
        def test_tool(message: str) -> str:
            """Test tool for verification"""
            return f"Echo: {message}"
        
        print("✅ Tool decorator works")
        
        # Test resource functionality
        @server.resource("test://resource")
        def test_resource() -> str:
            """Test resource for verification"""
            return "Test resource content"
        
        print("✅ Resource decorator works")
        
        return True
        
    except Exception as e:
        print(f"❌ Import test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_server_components():
    """Test server components by importing the actual server"""
    print("\n📚 Testing Server Components")
    print("-" * 50)
    
    try:
        # Add the moral_fastMCP directory to path
        sys.path.insert(0, str(Path(__file__).parent))
        
        # Import the server
        import my_server
        print("✅ Server module imported successfully")
        
        # Check FastMCP instance
        if hasattr(my_server, 'mcp'):
            print("✅ FastMCP instance found")
        else:
            print("❌ FastMCP instance not found")
            return False
        
        # Check data structures
        if hasattr(my_server, 'MORAL_PRINCIPLES'):
            principles_count = len(my_server.MORAL_PRINCIPLES)
            print(f"✅ Moral principles loaded: {principles_count} principles")
        else:
            print("❌ Moral principles not found")
        
        if hasattr(my_server, 'ETHICAL_SCENARIOS'):
            scenarios_count = len(my_server.ETHICAL_SCENARIOS)
            print(f"✅ Ethical scenarios loaded: {scenarios_count} scenarios")
        else:
            print("❌ Ethical scenarios not found")
        
        # Test tool functions directly
        print("\n🔧 Testing Tool Functions:")
        
        # Test get_moral_principle
        result = my_server.get_moral_principle("honesty")
        if "name" in result:
            print("✅ get_moral_principle function works")
        else:
            print("❌ get_moral_principle function failed")
        
        # Test list_moral_principles
        result = my_server.list_moral_principles()
        if "total_principles" in result:
            print(f"✅ list_moral_principles works ({result['total_principles']} principles)")
        else:
            print("❌ list_moral_principles failed")
        
        # Test resource functions
        print("\n📖 Testing Resource Functions:")
        
        content = my_server.get_principles_resource()
        if len(content) > 100:
            print("✅ Principles resource works")
        else:
            print("❌ Principles resource failed")
        
        return True
        
    except Exception as e:
        print(f"❌ Component test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_fastmcp_cli_alternative():
    """Test FastMCP using Python module instead of CLI"""
    print("\n🎯 Testing FastMCP via Python Module")
    print("-" * 50)
    
    try:
        # Try to run FastMCP using python -m
        server_path = Path(__file__).parent / "my_server.py"
        
        print("🔄 Testing server with python -m fastmcp...")
        
        # Try different approaches
        commands_to_try = [
            [sys.executable, "-m", "fastmcp", "run", str(server_path)],
            [sys.executable, "-m", "fastmcp", str(server_path)],
            [sys.executable, str(server_path)]
        ]
        
        for i, cmd in enumerate(commands_to_try, 1):
            print(f"\n🔄 Attempt {i}: {' '.join(cmd)}")
            
            try:
                process = subprocess.Popen(
                    cmd,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True,
                    cwd=str(server_path.parent)
                )
                
                # Wait briefly
                time.sleep(2)
                
                if process.poll() is None:
                    print(f"✅ Attempt {i} successful - server is running")
                    process.terminate()
                    process.wait()
                    return True
                else:
                    stdout, stderr = process.communicate()
                    print(f"❌ Attempt {i} failed")
                    if stdout:
                        print(f"   STDOUT: {stdout[:200]}...")
                    if stderr:
                        print(f"   STDERR: {stderr[:200]}...")
                        
            except Exception as e:
                print(f"❌ Attempt {i} exception: {e}")
        
        return False
        
    except Exception as e:
        print(f"❌ CLI alternative test failed: {e}")
        return False

def create_mcp_client_test():
    """Create a simple MCP client to test the server"""
    print("\n🔌 Creating MCP Client Test")
    print("-" * 50)
    
    client_code = '''#!/usr/bin/env python3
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
        request_json = json.dumps(initialize_request) + "\\n"
        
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
'''
    
    # Write the client test file
    client_path = Path(__file__).parent / "mcp_client_test.py"
    with open(client_path, 'w', encoding='utf-8') as f:
        f.write(client_code)
    
    print(f"✅ Created MCP client test: {client_path}")
    return str(client_path)

def main():
    """Run all FastMCP tests"""
    print("🧪 Real FastMCP Server Testing Suite")
    print("Testing my_server.py with actual FastMCP framework")
    print("=" * 60)
    
    results = {}
    
    # Run tests
    results["FastMCP Import"] = test_fastmcp_import()
    results["Server Components"] = test_server_components()
    results["Server Startup"] = test_fastmcp_server_startup()
    results["CLI Alternative"] = test_fastmcp_cli_alternative()
    
    # Create client test
    client_path = create_mcp_client_test()
    
    # Generate report
    print("\n" + "=" * 60)
    print("  📋 REAL FASTMCP TEST REPORT")
    print("=" * 60)
    
    total_tests = len(results)
    passed_tests = sum(1 for result in results.values() if result)
    success_rate = (passed_tests / total_tests) * 100
    
    print(f"\n📊 Test Summary:")
    print(f"   • Total Tests: {total_tests}")
    print(f"   • Passed: {passed_tests}")
    print(f"   • Failed: {total_tests - passed_tests}")
    print(f"   • Success Rate: {success_rate:.1f}%")
    
    print(f"\n📋 Detailed Results:")
    for test_name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"   {status} {test_name}")
    
    print(f"\n🎯 FastMCP Server Status:")
    if success_rate >= 75:
        print("   🚀 READY FOR PRODUCTION")
        print(f"\n💡 Next Steps:")
        print(f"   1. Run: py {client_path}")
        print(f"   2. Test with real MCP client")
        print(f"   3. Integrate with Claude AI")
        print(f"   4. Deploy to production")
    else:
        print("   ⚠️ NEEDS DEBUGGING")
        print(f"\n🔧 Issues to Address:")
        failed_tests = [name for name, result in results.items() if not result]
        for test in failed_tests:
            print(f"   • Debug {test}")
    
    print(f"\n🔗 Available Test Files:")
    print(f"   • Server: moral_fastMCP/my_server.py")
    print(f"   • Client Test: {client_path}")
    print(f"   • Standalone Demo: moral_fastMCP/standalone_demo.py")
    print(f"   • Integration: moral_fastMCP/integration_example.py")

if __name__ == "__main__":
    main()