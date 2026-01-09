#!/usr/bin/env python3
"""
Test Script for Moral FastMCP Server
สคริปต์ทดสอบเซิร์ฟเวอร์ FastMCP
"""

import asyncio
import json
import sys
import subprocess
import time
from pathlib import Path

def test_server_startup():
    """Test if the server starts up correctly"""
    print("🚀 Testing Server Startup")
    print("-" * 30)
    
    try:
        # Try to import fastmcp
        import fastmcp
        print("✅ FastMCP library available")
        
        # Try to run the server for a few seconds
        process = subprocess.Popen(
            [sys.executable, "my_server.py"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # Wait a bit for startup
        time.sleep(2)
        
        # Check if process is still running
        if process.poll() is None:
            print("✅ Server started successfully")
            process.terminate()
            process.wait()
            return True
        else:
            stdout, stderr = process.communicate()
            print(f"❌ Server failed to start")
            print(f"STDOUT: {stdout}")
            print(f"STDERR: {stderr}")
            return False
            
    except ImportError:
        print("❌ FastMCP not available - install with: pip install fastmcp")
        return False
    except Exception as e:
        print(f"❌ Server startup test failed: {e}")
        return False

def test_server_tools():
    """Test server tools by importing and checking"""
    print("\n🔧 Testing Server Tools")
    print("-" * 30)
    
    try:
        # Import the server module
        sys.path.insert(0, str(Path(__file__).parent))
        import my_server
        
        # Check if tools are registered
        tools_found = []
        
        # Check for tool functions
        tool_functions = [
            'get_moral_principle',
            'list_moral_principles', 
            'analyze_ethical_scenario',
            'create_moral_assessment',
            'get_daily_moral_reflection'
        ]
        
        for tool_name in tool_functions:
            if hasattr(my_server, tool_name):
                tools_found.append(tool_name)
                print(f"✅ Tool found: {tool_name}")
            else:
                print(f"❌ Tool missing: {tool_name}")
        
        print(f"\n📊 Tools Summary: {len(tools_found)}/{len(tool_functions)} found")
        
        return len(tools_found) == len(tool_functions)
        
    except Exception as e:
        print(f"❌ Tool testing failed: {e}")
        return False

def test_data_structures():
    """Test the data structures in the server"""
    print("\n📚 Testing Data Structures")
    print("-" * 30)
    
    try:
        import my_server
        
        # Test MORAL_PRINCIPLES
        principles = my_server.MORAL_PRINCIPLES
        print(f"✅ Moral principles loaded: {len(principles)} principles")
        
        required_fields = ['definition', 'examples', 'importance']
        for name, principle in principles.items():
            missing_fields = [field for field in required_fields if field not in principle]
            if missing_fields:
                print(f"❌ Principle '{name}' missing fields: {missing_fields}")
            else:
                print(f"✅ Principle '{name}' complete")
        
        # Test ETHICAL_SCENARIOS
        scenarios = my_server.ETHICAL_SCENARIOS
        print(f"✅ Ethical scenarios loaded: {len(scenarios)} scenarios")
        
        required_scenario_fields = ['id', 'title', 'scenario', 'dilemma', 'principles', 'suggested_approach']
        for scenario in scenarios:
            missing_fields = [field for field in required_scenario_fields if field not in scenario]
            if missing_fields:
                print(f"❌ Scenario {scenario.get('id', '?')} missing fields: {missing_fields}")
            else:
                print(f"✅ Scenario {scenario['id']} complete")
        
        return True
        
    except Exception as e:
        print(f"❌ Data structure testing failed: {e}")
        return False

def test_tool_functions():
    """Test individual tool functions"""
    print("\n🧪 Testing Tool Functions")
    print("-" * 30)
    
    try:
        import my_server
        
        # Test get_moral_principle
        print("Testing get_moral_principle...")
        result = my_server.get_moral_principle("honesty")
        if "name" in result and "definition" in result:
            print("✅ get_moral_principle works")
        else:
            print("❌ get_moral_principle failed")
        
        # Test invalid principle
        result = my_server.get_moral_principle("invalid_principle")
        if "error" in result:
            print("✅ get_moral_principle error handling works")
        else:
            print("❌ get_moral_principle error handling failed")
        
        # Test list_moral_principles
        print("Testing list_moral_principles...")
        result = my_server.list_moral_principles()
        if "total_principles" in result and "principles" in result:
            print(f"✅ list_moral_principles works ({result['total_principles']} principles)")
        else:
            print("❌ list_moral_principles failed")
        
        # Test analyze_ethical_scenario
        print("Testing analyze_ethical_scenario...")
        result = my_server.analyze_ethical_scenario(1)
        if "scenario" in result and "relevant_principles" in result:
            print("✅ analyze_ethical_scenario works")
        else:
            print("❌ analyze_ethical_scenario failed")
        
        # Test create_moral_assessment
        print("Testing create_moral_assessment...")
        result = my_server.create_moral_assessment("Test situation")
        if "situation" in result and "recommendations" in result:
            print("✅ create_moral_assessment works")
        else:
            print("❌ create_moral_assessment failed")
        
        # Test get_daily_moral_reflection
        print("Testing get_daily_moral_reflection...")
        result = my_server.get_daily_moral_reflection()
        if "reflection_prompt" in result and "moral_quote" in result:
            print("✅ get_daily_moral_reflection works")
        else:
            print("❌ get_daily_moral_reflection failed")
        
        return True
        
    except Exception as e:
        print(f"❌ Tool function testing failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_resource_functions():
    """Test resource functions"""
    print("\n📖 Testing Resource Functions")
    print("-" * 30)
    
    try:
        import my_server
        
        # Test principles resource
        print("Testing principles resource...")
        content = my_server.get_principles_resource()
        if "Moral Principles Guide" in content and len(content) > 100:
            print("✅ Principles resource works")
        else:
            print("❌ Principles resource failed")
        
        # Test scenarios resource
        print("Testing scenarios resource...")
        content = my_server.get_scenarios_resource()
        if "Ethical Scenarios Collection" in content and len(content) > 100:
            print("✅ Scenarios resource works")
        else:
            print("❌ Scenarios resource failed")
        
        # Test daily guide resource
        print("Testing daily guide resource...")
        content = my_server.get_daily_guide_resource()
        if "Daily Moral Guidance" in content and len(content) > 100:
            print("✅ Daily guide resource works")
        else:
            print("❌ Daily guide resource failed")
        
        return True
        
    except Exception as e:
        print(f"❌ Resource function testing failed: {e}")
        return False

def generate_test_report(results):
    """Generate a test report"""
    print("\n" + "=" * 50)
    print("  📋 MORAL FASTMCP SERVER TEST REPORT")
    print("=" * 50)
    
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
    
    print(f"\n🎯 Overall Status: {'🚀 READY' if success_rate >= 80 else '⚠️ NEEDS ATTENTION'}")
    
    if success_rate >= 80:
        print(f"\n💡 Next Steps:")
        print(f"   1. Run: python client_example.py")
        print(f"   2. Test with real MCP client")
        print(f"   3. Deploy to FastMCP Cloud (optional)")
        print(f"   4. Integrate with Claude + MCP system")
    else:
        print(f"\n🔧 Issues to Fix:")
        failed_tests = [name for name, result in results.items() if not result]
        for test in failed_tests:
            print(f"   • Fix {test}")

def main():
    """Run all tests"""
    print("🧪 Moral FastMCP Server Test Suite")
    print("Testing all components of the FastMCP server...")
    
    results = {}
    
    # Run tests
    results["Server Startup"] = test_server_startup()
    results["Server Tools"] = test_server_tools()
    results["Data Structures"] = test_data_structures()
    results["Tool Functions"] = test_tool_functions()
    results["Resource Functions"] = test_resource_functions()
    
    # Generate report
    generate_test_report(results)

if __name__ == "__main__":
    main()