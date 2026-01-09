#!/usr/bin/env python3
"""
Integration Example - การรวม FastMCP Server เข้ากับ Claude + MCP System
"""

import asyncio
import sys
import os
from pathlib import Path

# Add paths for integration
mcp_path = Path(__file__).parent.parent / "mcp-langchain-integration"
claude_path = Path(__file__).parent.parent / "claude-ai-integration"
sys.path.insert(0, str(mcp_path))
sys.path.insert(0, str(claude_path))

try:
    from models.config import MCPServerConfig
    from client.integration_client import MCPIntegrationClient
    from bridges.tool_bridge import MCPToolBridge
    from bridges.resource_bridge import MCPResourceBridge
    MCP_AVAILABLE = True
except ImportError:
    print("❌ MCP-LangChain Integration not available")
    MCP_AVAILABLE = False

try:
    from models.config import ClaudeConfig
    CLAUDE_AVAILABLE = True
except ImportError:
    print("❌ Claude AI Integration not available")
    CLAUDE_AVAILABLE = False

try:
    import anthropic
    ANTHROPIC_AVAILABLE = True
except ImportError:
    ANTHROPIC_AVAILABLE = False

class MoralGuidanceAgent:
    """Agent that provides moral guidance using FastMCP server + Claude"""
    
    def __init__(self):
        self.mcp_client = None
        self.tool_bridge = None
        self.resource_bridge = None
        self.claude = None
        self.claude_config = None
    
    async def setup(self):
        """Setup the moral guidance system"""
        print("🔧 Setting up Moral Guidance Agent...")
        
        results = {"mcp": False, "claude": False, "moral_server": False}
        
        # Setup MCP with Moral FastMCP Server
        if MCP_AVAILABLE:
            try:
                self.mcp_client = MCPIntegrationClient()
                
                # Configure Moral FastMCP Server
                moral_server_path = Path(__file__).parent / "my_server.py"
                server_configs = [
                    MCPServerConfig(
                        name="moral-guidance",
                        transport_type="stdio",
                        command="python",
                        args=[str(moral_server_path)],
                        description="Moral and ethical guidance server"
                    )
                ]
                
                # Connect to servers
                connection_results = await self.mcp_client.connect_multiple_servers(server_configs)
                
                if connection_results.get("moral-guidance"):
                    self.tool_bridge = MCPToolBridge(self.mcp_client)
                    self.resource_bridge = MCPResourceBridge(self.mcp_client)
                    results["mcp"] = True
                    results["moral_server"] = True
                    print("✅ Moral FastMCP Server connected")
                else:
                    print("❌ Failed to connect to Moral FastMCP Server")
                    
            except Exception as e:
                print(f"❌ MCP setup failed: {e}")
        
        # Setup Claude
        if CLAUDE_AVAILABLE:
            try:
                api_key = os.getenv("ANTHROPIC_API_KEY")
                organization_id = os.getenv("ANTHROPIC_ORGANIZATION_ID")
                
                self.claude_config = ClaudeConfig(
                    api_key=api_key,
                    organization_id=organization_id,
                    model_name="claude-3-haiku-20240307",
                    max_tokens=1000
                )
                
                if ANTHROPIC_AVAILABLE and api_key:
                    kwargs = self.claude_config.get_anthropic_kwargs()
                    self.claude = anthropic.Anthropic(**kwargs)
                    results["claude"] = True
                    print("✅ Claude AI connected")
                else:
                    print("⚠️ Using mock Claude (set ANTHROPIC_API_KEY for real API)")
                    
            except Exception as e:
                print(f"❌ Claude setup failed: {e}")
        
        return results
    
    async def get_moral_guidance(self, situation: str, principles: list = None) -> dict:
        """Get moral guidance for a situation"""
        print(f"\n🤔 Analyzing situation: {situation[:60]}...")
        
        guidance = {
            "situation": situation,
            "mcp_analysis": None,
            "claude_advice": None,
            "combined_guidance": None
        }
        
        # Get MCP analysis
        if self.tool_bridge:
            try:
                # Create moral assessment using FastMCP
                assessment_params = {"situation": situation}
                if principles:
                    assessment_params["principles_to_consider"] = principles
                
                mcp_result = await self.tool_bridge.execute_mcp_tool(
                    "create_moral_assessment", 
                    assessment_params
                )
                
                guidance["mcp_analysis"] = mcp_result
                print("✅ MCP moral assessment completed")
                
            except Exception as e:
                print(f"❌ MCP analysis failed: {e}")
        
        # Get Claude's advice
        if self.claude:
            try:
                # Prepare context for Claude
                context = f"Situation: {situation}\n\n"
                
                if guidance["mcp_analysis"]:
                    context += "MCP Analysis:\n"
                    if isinstance(guidance["mcp_analysis"], dict):
                        context += f"Applicable principles: {', '.join(guidance['mcp_analysis'].get('applicable_principles', []))}\n"
                        context += f"Recommendations: {len(guidance['mcp_analysis'].get('recommendations', []))} provided\n"
                    context += "\n"
                
                context += "Please provide thoughtful moral guidance for this situation, considering ethical principles and potential consequences."
                
                # Get Claude's response
                response = self.claude.messages.create(
                    model=self.claude_config.model_name,
                    max_tokens=self.claude_config.max_tokens,
                    messages=[{"role": "user", "content": context}]
                )
                
                guidance["claude_advice"] = response.content[0].text
                print("✅ Claude advice generated")
                
            except Exception as e:
                print(f"❌ Claude analysis failed: {e}")
                guidance["claude_advice"] = f"Claude analysis unavailable: {e}"
        
        # Combine guidance
        guidance["combined_guidance"] = self._combine_guidance(guidance)
        
        return guidance
    
    def _combine_guidance(self, guidance: dict) -> str:
        """Combine MCP and Claude guidance into unified advice"""
        combined = "🧭 Moral Guidance Summary\n\n"
        
        # Add situation
        combined += f"**Situation:** {guidance['situation']}\n\n"
        
        # Add MCP analysis
        if guidance["mcp_analysis"]:
            combined += "**Structured Analysis (MCP):**\n"
            if isinstance(guidance["mcp_analysis"], dict):
                principles = guidance["mcp_analysis"].get("applicable_principles", [])
                if principles:
                    combined += f"• Relevant principles: {', '.join(principles)}\n"
                
                recommendations = guidance["mcp_analysis"].get("recommendations", [])
                if recommendations:
                    combined += f"• Key recommendations: {len(recommendations)} provided\n"
                
                considerations = guidance["mcp_analysis"].get("considerations", [])
                if considerations:
                    combined += f"• Important considerations: {len(considerations)} identified\n"
            combined += "\n"
        
        # Add Claude advice
        if guidance["claude_advice"]:
            combined += "**AI Analysis (Claude):**\n"
            combined += guidance["claude_advice"]
            combined += "\n\n"
        
        # Add final recommendation
        combined += "**Recommended Approach:**\n"
        combined += "1. Consider all stakeholders affected by your decision\n"
        combined += "2. Apply relevant moral principles consistently\n"
        combined += "3. Evaluate both short-term and long-term consequences\n"
        combined += "4. Seek additional input if the situation is complex\n"
        combined += "5. Act with integrity and take responsibility for your choice\n"
        
        return combined
    
    async def get_daily_reflection(self) -> dict:
        """Get daily moral reflection"""
        print("\n🌅 Getting daily moral reflection...")
        
        reflection = {"mcp_reflection": None, "resources": None}
        
        # Get MCP daily reflection
        if self.tool_bridge:
            try:
                mcp_result = await self.tool_bridge.execute_mcp_tool(
                    "get_daily_moral_reflection", 
                    {}
                )
                reflection["mcp_reflection"] = mcp_result
                print("✅ Daily reflection retrieved")
                
            except Exception as e:
                print(f"❌ Daily reflection failed: {e}")
        
        # Get moral resources
        if self.resource_bridge:
            try:
                resources = await self.resource_bridge.search_resources("daily moral guidance")
                reflection["resources"] = resources
                print(f"✅ Found {len(resources)} moral guidance resources")
                
            except Exception as e:
                print(f"❌ Resource search failed: {e}")
        
        return reflection
    
    async def analyze_ethical_scenario(self, scenario_id: int = None) -> dict:
        """Analyze an ethical scenario"""
        print(f"\n🎭 Analyzing ethical scenario {scenario_id or 'random'}...")
        
        analysis = {"mcp_analysis": None, "claude_analysis": None}
        
        # Get MCP scenario analysis
        if self.tool_bridge:
            try:
                params = {}
                if scenario_id:
                    params["scenario_id"] = scenario_id
                
                mcp_result = await self.tool_bridge.execute_mcp_tool(
                    "analyze_ethical_scenario",
                    params
                )
                analysis["mcp_analysis"] = mcp_result
                print("✅ MCP scenario analysis completed")
                
            except Exception as e:
                print(f"❌ MCP scenario analysis failed: {e}")
        
        # Get Claude's perspective
        if self.claude and analysis["mcp_analysis"]:
            try:
                scenario_info = analysis["mcp_analysis"].get("scenario", {})
                context = f"""
Ethical Scenario: {scenario_info.get('title', 'Unknown')}

Situation: {scenario_info.get('scenario', '')}
Dilemma: {scenario_info.get('dilemma', '')}

Please provide additional ethical analysis and alternative perspectives on this scenario.
"""
                
                response = self.claude.messages.create(
                    model=self.claude_config.model_name,
                    max_tokens=self.claude_config.max_tokens,
                    messages=[{"role": "user", "content": context}]
                )
                
                analysis["claude_analysis"] = response.content[0].text
                print("✅ Claude scenario analysis completed")
                
            except Exception as e:
                print(f"❌ Claude scenario analysis failed: {e}")
        
        return analysis
    
    async def cleanup(self):
        """Clean up resources"""
        if self.mcp_client:
            await self.mcp_client.cleanup()

async def demo_moral_guidance_agent():
    """Demonstrate the moral guidance agent"""
    print("🌟 Moral Guidance Agent Demo")
    print("=" * 50)
    
    agent = MoralGuidanceAgent()
    
    try:
        # Setup
        setup_results = await agent.setup()
        
        print(f"\n📊 Setup Results:")
        for component, status in setup_results.items():
            print(f"  • {component}: {'✅' if status else '❌'}")
        
        # Demo scenarios
        scenarios = [
            {
                "situation": "I found a wallet with $200 and an ID card on the street",
                "principles": ["honesty", "responsibility"]
            },
            {
                "situation": "My colleague is taking credit for my work in meetings",
                "principles": ["fairness", "respect", "honesty"]
            },
            {
                "situation": "I know about upcoming layoffs but was told to keep it confidential",
                "principles": ["honesty", "compassion", "responsibility"]
            }
        ]
        
        print(f"\n💭 Moral Guidance Demonstrations:")
        print("-" * 40)
        
        for i, scenario in enumerate(scenarios, 1):
            print(f"\n{i}. Scenario Analysis")
            guidance = await agent.get_moral_guidance(
                scenario["situation"], 
                scenario["principles"]
            )
            
            print(f"   📝 Combined Guidance:")
            combined = guidance["combined_guidance"]
            if combined:
                # Show first few lines
                lines = combined.split('\n')
                for line in lines[:8]:  # Show first 8 lines
                    print(f"   {line}")
                if len(lines) > 8:
                    print(f"   ... ({len(lines) - 8} more lines)")
        
        # Daily reflection demo
        print(f"\n🌅 Daily Reflection Demo:")
        print("-" * 30)
        
        reflection = await agent.get_daily_reflection()
        if reflection["mcp_reflection"]:
            daily_data = reflection["mcp_reflection"]
            if isinstance(daily_data, dict):
                print(f"   📅 Date: {daily_data.get('date', 'Today')}")
                print(f"   🤔 Reflection: {daily_data.get('reflection_prompt', 'N/A')[:80]}...")
                print(f"   💡 Challenge: {daily_data.get('daily_challenge', 'N/A')[:80]}...")
        
        # Ethical scenario demo
        print(f"\n🎭 Ethical Scenario Demo:")
        print("-" * 30)
        
        scenario_analysis = await agent.analyze_ethical_scenario(1)
        if scenario_analysis["mcp_analysis"]:
            scenario_data = scenario_analysis["mcp_analysis"].get("scenario", {})
            print(f"   📖 Title: {scenario_data.get('title', 'Unknown')}")
            print(f"   🎯 Dilemma: {scenario_data.get('dilemma', 'N/A')[:80]}...")
            print(f"   💭 Approach: {scenario_data.get('suggested_approach', 'N/A')[:80]}...")
        
        print(f"\n🎉 Moral Guidance Agent Demo Completed!")
        
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        import traceback
        traceback.print_exc()
        
    finally:
        await agent.cleanup()

if __name__ == "__main__":
    print("🧭 Moral Guidance Agent - FastMCP + Claude Integration")
    print("This demonstrates how to combine FastMCP server with Claude AI")
    
    # Show setup requirements
    print(f"\n📋 Requirements:")
    print(f"  • FastMCP Server: {'✅' if Path(__file__).parent / 'my_server.py' else '❌'}")
    print(f"  • MCP Integration: {'✅' if MCP_AVAILABLE else '❌'}")
    print(f"  • Claude Integration: {'✅' if CLAUDE_AVAILABLE else '❌'}")
    print(f"  • Anthropic API: {'✅' if ANTHROPIC_AVAILABLE else '❌'}")
    
    if not os.getenv("ANTHROPIC_API_KEY"):
        print(f"\n💡 Tip: Set ANTHROPIC_API_KEY for full Claude integration")
    
    asyncio.run(demo_moral_guidance_agent())