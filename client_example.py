#!/usr/bin/env python3
"""
FastMCP Client Example - ตัวอย่างการใช้งาน Client
"""

import asyncio
import json
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def test_moral_server():
    """Test the Moral FastMCP Server"""
    print("🧪 Testing Moral FastMCP Server")
    print("=" * 50)
    
    # Server parameters
    server_params = StdioServerParameters(
        command="python",
        args=["my_server.py"],
        env=None
    )
    
    try:
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                # Initialize the session
                await session.initialize()
                
                print("✅ Connected to Moral FastMCP Server")
                
                # List available tools
                tools = await session.list_tools()
                print(f"\n🔧 Available Tools ({len(tools.tools)}):")
                for tool in tools.tools:
                    print(f"   • {tool.name}: {tool.description}")
                
                # List available resources
                resources = await session.list_resources()
                print(f"\n📚 Available Resources ({len(resources.resources)}):")
                for resource in resources.resources:
                    print(f"   • {resource.uri}: {resource.name}")
                
                # Test tools
                print(f"\n🧪 Testing Tools:")
                print("-" * 30)
                
                # Test 1: List moral principles
                print("\n1. Listing moral principles...")
                result = await session.call_tool("list_moral_principles", {})
                if result.content:
                    data = json.loads(result.content[0].text)
                    print(f"   ✅ Found {data['total_principles']} principles")
                    for name in data['principles']:
                        print(f"      • {name.title()}")
                
                # Test 2: Get specific principle
                print("\n2. Getting 'honesty' principle...")
                result = await session.call_tool("get_moral_principle", {"principle_name": "honesty"})
                if result.content:
                    data = json.loads(result.content[0].text)
                    print(f"   ✅ Definition: {data['definition']}")
                    print(f"   ✅ Importance: {data['importance']}")
                
                # Test 3: Analyze ethical scenario
                print("\n3. Analyzing ethical scenario...")
                result = await session.call_tool("analyze_ethical_scenario", {"scenario_id": 1})
                if result.content:
                    data = json.loads(result.content[0].text)
                    print(f"   ✅ Scenario: {data['scenario']['title']}")
                    print(f"   ✅ Principles: {', '.join(data['scenario']['principles'])}")
                
                # Test 4: Create moral assessment
                print("\n4. Creating moral assessment...")
                situation = "I found a wallet with $200 and an ID card on the street"
                result = await session.call_tool("create_moral_assessment", {
                    "situation": situation,
                    "principles_to_consider": ["honesty", "responsibility"]
                })
                if result.content:
                    data = json.loads(result.content[0].text)
                    print(f"   ✅ Assessment created for: {data['situation'][:50]}...")
                    print(f"   ✅ Recommendations: {len(data['recommendations'])}")
                
                # Test 5: Get daily reflection
                print("\n5. Getting daily moral reflection...")
                result = await session.call_tool("get_daily_moral_reflection", {})
                if result.content:
                    data = json.loads(result.content[0].text)
                    print(f"   ✅ Reflection prompt: {data['reflection_prompt'][:60]}...")
                    print(f"   ✅ Daily challenge: {data['daily_challenge'][:60]}...")
                
                # Test resources
                print(f"\n📚 Testing Resources:")
                print("-" * 30)
                
                # Test resource reading
                for resource in resources.resources:
                    print(f"\n📖 Reading {resource.uri}...")
                    content = await session.read_resource(resource.uri)
                    if content.contents:
                        text = content.contents[0].text
                        lines = text.split('\n')
                        print(f"   ✅ Content: {len(lines)} lines")
                        print(f"   ✅ Preview: {lines[0] if lines else 'Empty'}")
                
                print(f"\n🎉 All tests completed successfully!")
                
    except Exception as e:
        print(f"❌ Error testing server: {e}")
        import traceback
        traceback.print_exc()

async def interactive_demo():
    """Interactive demo with the server"""
    print("\n🎮 Interactive Demo")
    print("=" * 30)
    
    server_params = StdioServerParameters(
        command="python",
        args=["my_server.py"],
        env=None
    )
    
    try:
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                
                print("✅ Connected! Try these commands:")
                print("1. Get a moral principle")
                print("2. Analyze an ethical scenario")
                print("3. Create a moral assessment")
                print("4. Get daily reflection")
                print("5. Quit")
                
                while True:
                    choice = input("\nEnter your choice (1-5): ").strip()
                    
                    if choice == "1":
                        principle = input("Enter principle name (honesty, respect, responsibility, fairness, compassion): ")
                        result = await session.call_tool("get_moral_principle", {"principle_name": principle})
                        if result.content:
                            data = json.loads(result.content[0].text)
                            if "error" in data:
                                print(f"❌ {data['error']}")
                                print(f"💡 {data['suggestion']}")
                            else:
                                print(f"\n📖 {data['name']}")
                                print(f"Definition: {data['definition']}")
                                print(f"Importance: {data['importance']}")
                                print("Examples:")
                                for example in data['examples']:
                                    print(f"  • {example}")
                    
                    elif choice == "2":
                        scenario_id = input("Enter scenario ID (1-3, or press Enter for random): ").strip()
                        params = {}
                        if scenario_id.isdigit():
                            params["scenario_id"] = int(scenario_id)
                        
                        result = await session.call_tool("analyze_ethical_scenario", params)
                        if result.content:
                            data = json.loads(result.content[0].text)
                            if "error" in data:
                                print(f"❌ {data['error']}")
                            else:
                                scenario = data['scenario']
                                print(f"\n🎭 {scenario['title']}")
                                print(f"Scenario: {scenario['scenario']}")
                                print(f"Dilemma: {scenario['dilemma']}")
                                print(f"Suggested approach: {scenario['suggested_approach']}")
                    
                    elif choice == "3":
                        situation = input("Describe your situation: ").strip()
                        if situation:
                            result = await session.call_tool("create_moral_assessment", {"situation": situation})
                            if result.content:
                                data = json.loads(result.content[0].text)
                                if "error" in data:
                                    print(f"❌ {data['error']}")
                                else:
                                    print(f"\n🔍 Moral Assessment")
                                    print(f"Situation: {data['situation']}")
                                    print(f"Applicable principles: {', '.join(data['applicable_principles'])}")
                                    print("\nRecommendations:")
                                    for rec in data['recommendations'][:3]:  # Show first 3
                                        print(f"  • {rec['guidance']}")
                    
                    elif choice == "4":
                        result = await session.call_tool("get_daily_moral_reflection", {})
                        if result.content:
                            data = json.loads(result.content[0].text)
                            print(f"\n🌅 Daily Moral Reflection ({data['date']})")
                            print(f"Reflection: {data['reflection_prompt']}")
                            print(f"Quote: {data['moral_quote']}")
                            print(f"Challenge: {data['daily_challenge']}")
                            print(f"Focus principles: {', '.join(data['principles_focus'])}")
                    
                    elif choice == "5":
                        print("👋 Goodbye!")
                        break
                    
                    else:
                        print("❌ Invalid choice. Please enter 1-5.")
                        
    except Exception as e:
        print(f"❌ Interactive demo error: {e}")

if __name__ == "__main__":
    print("🌟 Moral FastMCP Server Client")
    print("This client demonstrates how to interact with the FastMCP server")
    
    # Run tests first
    asyncio.run(test_moral_server())
    
    # Then run interactive demo
    try:
        asyncio.run(interactive_demo())
    except KeyboardInterrupt:
        print("\n👋 Demo interrupted by user")