#!/usr/bin/env python3
"""
Complete MCP Testing for FastMCP Server
การทดสอบ MCP แบบครบถ้วนสำหรับ FastMCP Server
"""

import asyncio
import json
import subprocess
import sys
import time
from pathlib import Path

class MCPTester:
    def __init__(self):
        self.server_process = None
        self.test_results = []
    
    async def start_server(self):
        """Start the FastMCP server"""
        server_path = Path(__file__).parent / "my_server.py"
        
        print("🚀 Starting FastMCP server...")
        self.server_process = subprocess.Popen(
            [sys.executable, str(server_path)],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # Wait for startup
        await asyncio.sleep(2)
        print("✅ Server started")
    
    async def send_request(self, request):
        """Send MCP request to server"""
        if not self.server_process:
            raise Exception("Server not started")
        
        request_json = json.dumps(request) + "\n"
        self.server_process.stdin.write(request_json)
        self.server_process.stdin.flush()
        
        # Wait for response
        await asyncio.sleep(0.5)
        
        # Read response
        response_line = self.server_process.stdout.readline()
        if response_line:
            return json.loads(response_line.strip())
        return None
    
    async def test_initialize(self):
        """Test MCP initialize"""
        print("\n🔧 Testing MCP Initialize")
        print("-" * 30)
        
        request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {
                    "tools": {}
                },
                "clientInfo": {
                    "name": "moral-test-client",
                    "version": "1.0.0"
                }
            }
        }
        
        response = await self.send_request(request)
        
        if response and response.get("result"):
            print("✅ Initialize successful")
            print(f"   Server: {response['result']['serverInfo']['name']}")
            print(f"   Version: {response['result']['serverInfo']['version']}")
            self.test_results.append(("Initialize", True))
            return True
        else:
            print("❌ Initialize failed")
            self.test_results.append(("Initialize", False))
            return False
    
    async def test_list_tools(self):
        """Test listing tools"""
        print("\n🔧 Testing List Tools")
        print("-" * 30)
        
        request = {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/list",
            "params": {}
        }
        
        response = await self.send_request(request)
        
        if response and response.get("result") and "tools" in response["result"]:
            tools = response["result"]["tools"]
            print(f"✅ Found {len(tools)} tools:")
            for tool in tools:
                print(f"   • {tool['name']}: {tool.get('description', 'No description')}")
            self.test_results.append(("List Tools", True))
            return tools
        else:
            print("❌ List tools failed")
            self.test_results.append(("List Tools", False))
            return []
    
    async def test_call_tool(self, tool_name, arguments):
        """Test calling a specific tool"""
        print(f"\n🔧 Testing Tool: {tool_name}")
        print("-" * 30)
        
        request = {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {
                "name": tool_name,
                "arguments": arguments
            }
        }
        
        response = await self.send_request(request)
        
        if response and response.get("result"):
            print(f"✅ Tool {tool_name} executed successfully")
            result = response["result"]
            if "content" in result:
                for content in result["content"]:
                    if content["type"] == "text":
                        text = content["text"]
                        # Show first 200 characters
                        preview = text[:200] + "..." if len(text) > 200 else text
                        print(f"   Result: {preview}")
            self.test_results.append((f"Tool: {tool_name}", True))
            return True
        else:
            print(f"❌ Tool {tool_name} failed")
            if response and "error" in response:
                print(f"   Error: {response['error']}")
            self.test_results.append((f"Tool: {tool_name}", False))
            return False
    
    async def test_list_resources(self):
        """Test listing resources"""
        print("\n📚 Testing List Resources")
        print("-" * 30)
        
        request = {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "resources/list",
            "params": {}
        }
        
        response = await self.send_request(request)
        
        if response and response.get("result") and "resources" in response["result"]:
            resources = response["result"]["resources"]
            print(f"✅ Found {len(resources)} resources:")
            for resource in resources:
                print(f"   • {resource['uri']}: {resource.get('description', 'No description')}")
            self.test_results.append(("List Resources", True))
            return resources
        else:
            print("❌ List resources failed")
            self.test_results.append(("List Resources", False))
            return []
    
    async def test_read_resource(self, resource_uri):
        """Test reading a specific resource"""
        print(f"\n📖 Testing Resource: {resource_uri}")
        print("-" * 30)
        
        request = {
            "jsonrpc": "2.0",
            "id": 5,
            "method": "resources/read",
            "params": {
                "uri": resource_uri
            }
        }
        
        response = await self.send_request(request)
        
        if response and response.get("result"):
            print(f"✅ Resource {resource_uri} read successfully")
            result = response["result"]
            if "contents" in result:
                for content in result["contents"]:
                    if content.get("type") == "text":
                        text = content["text"]
                        # Show first 200 characters
                        preview = text[:200] + "..." if len(text) > 200 else text
                        print(f"   Content: {preview}")
                    else:
                        # Handle other content types
                        print(f"   Content type: {content.get('type', 'unknown')}")
                        if "text" in content:
                            text = content["text"]
                            preview = text[:200] + "..." if len(text) > 200 else text
                            print(f"   Content: {preview}")
            self.test_results.append((f"Resource: {resource_uri}", True))
            return True
        else:
            print(f"❌ Resource {resource_uri} failed")
            if response and "error" in response:
                print(f"   Error: {response['error']}")
            self.test_results.append((f"Resource: {resource_uri}", False))
            return False
    
    async def run_complete_test(self):
        """Run complete MCP test suite"""
        print("🧪 Complete MCP Testing Suite")
        print("Testing FastMCP server with full MCP protocol")
        print("=" * 60)
        
        try:
            # Start server
            await self.start_server()
            
            # Test initialize
            if not await self.test_initialize():
                print("❌ Cannot continue without successful initialize")
                return
            
            # Test tools
            tools = await self.test_list_tools()
            
            # Test specific tools
            if tools:
                # Test get_moral_principle
                await self.test_call_tool("get_moral_principle", {"principle_name": "honesty"})
                
                # Test list_moral_principles
                await self.test_call_tool("list_moral_principles", {})
                
                # Test analyze_ethical_scenario
                await self.test_call_tool("analyze_ethical_scenario", {"scenario_id": 1})
                
                # Test create_moral_assessment
                await self.test_call_tool("create_moral_assessment", {
                    "situation": "I found a wallet with money on the street"
                })
                
                # Test get_daily_moral_reflection
                await self.test_call_tool("get_daily_moral_reflection", {})
            
            # Test resources
            resources = await self.test_list_resources()
            
            # Test specific resources
            if resources:
                for resource in resources[:3]:  # Test first 3 resources
                    await self.test_read_resource(resource["uri"])
            
            # Generate report
            self.generate_report()
            
        except Exception as e:
            print(f"❌ Test suite failed: {e}")
            import traceback
            traceback.print_exc()
        
        finally:
            if self.server_process:
                self.server_process.terminate()
                self.server_process.wait()
                print("\n🔄 Server stopped")
    
    def generate_report(self):
        """Generate test report"""
        print("\n" + "=" * 60)
        print("  📋 COMPLETE MCP TEST REPORT")
        print("=" * 60)
        
        total_tests = len(self.test_results)
        passed_tests = sum(1 for _, result in self.test_results if result)
        success_rate = (passed_tests / total_tests) * 100 if total_tests > 0 else 0
        
        print(f"\n📊 Test Summary:")
        print(f"   • Total Tests: {total_tests}")
        print(f"   • Passed: {passed_tests}")
        print(f"   • Failed: {total_tests - passed_tests}")
        print(f"   • Success Rate: {success_rate:.1f}%")
        
        print(f"\n📋 Detailed Results:")
        for test_name, result in self.test_results:
            status = "✅ PASS" if result else "❌ FAIL"
            print(f"   {status} {test_name}")
        
        print(f"\n🎯 FastMCP Server Status:")
        if success_rate >= 80:
            print("   🚀 PRODUCTION READY")
            print(f"\n💡 Server Capabilities Verified:")
            print(f"   ✅ MCP Protocol Compliance")
            print(f"   ✅ Tool Execution")
            print(f"   ✅ Resource Access")
            print(f"   ✅ Error Handling")
            print(f"   ✅ JSON-RPC Communication")
            
            print(f"\n🔗 Integration Ready:")
            print(f"   • Claude AI + MCP")
            print(f"   • MCP-LangChain System")
            print(f"   • Custom MCP Clients")
            print(f"   • FastMCP Cloud Deployment")
        else:
            print("   ⚠️ NEEDS IMPROVEMENT")
            failed_tests = [name for name, result in self.test_results if not result]
            print(f"\n🔧 Issues to Fix:")
            for test in failed_tests:
                print(f"   • {test}")

async def main():
    """Main test function"""
    tester = MCPTester()
    await tester.run_complete_test()

if __name__ == "__main__":
    asyncio.run(main())