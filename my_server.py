#!/usr/bin/env python3
"""
Moral FastMCP Server - A demonstration FastMCP server
เซิร์ฟเวอร์ FastMCP สำหรับการสาธิต
"""

from fastmcp import FastMCP
from typing import Dict, List, Any, Optional
import json
import os
from datetime import datetime
import asyncio

# Create FastMCP server instance
mcp = FastMCP("Moral FastMCP Server")

# Sample data for demonstration
MORAL_PRINCIPLES = {
    "honesty": {
        "definition": "Being truthful and transparent in all communications",
        "examples": ["Tell the truth even when it's difficult", "Admit mistakes openly"],
        "importance": "Builds trust and credibility"
    },
    "respect": {
        "definition": "Treating all individuals with dignity and consideration",
        "examples": ["Listen to different viewpoints", "Use inclusive language"],
        "importance": "Creates positive relationships and environments"
    },
    "responsibility": {
        "definition": "Being accountable for one's actions and their consequences",
        "examples": ["Own up to mistakes", "Follow through on commitments"],
        "importance": "Demonstrates reliability and trustworthiness"
    },
    "fairness": {
        "definition": "Treating people equitably and without bias",
        "examples": ["Give equal opportunities", "Make decisions based on merit"],
        "importance": "Ensures justice and equality"
    },
    "compassion": {
        "definition": "Showing empathy and care for others' wellbeing",
        "examples": ["Help those in need", "Show understanding in difficult times"],
        "importance": "Builds stronger communities and relationships"
    }
}

ETHICAL_SCENARIOS = [
    {
        "id": 1,
        "title": "Workplace Honesty",
        "scenario": "You notice a colleague taking credit for your work in a meeting.",
        "dilemma": "Should you confront them publicly or privately?",
        "principles": ["honesty", "respect", "fairness"],
        "suggested_approach": "Address the issue privately first, then escalate if necessary"
    },
    {
        "id": 2,
        "title": "Resource Allocation",
        "scenario": "Your team has limited budget for training, and multiple people need it.",
        "dilemma": "How do you decide who gets the training opportunity?",
        "principles": ["fairness", "responsibility"],
        "suggested_approach": "Create transparent criteria and involve team in decision-making"
    },
    {
        "id": 3,
        "title": "Confidential Information",
        "scenario": "You learn about upcoming layoffs that will affect your friends.",
        "dilemma": "Should you warn them or maintain confidentiality?",
        "principles": ["honesty", "responsibility", "compassion"],
        "suggested_approach": "Respect confidentiality while encouraging them to stay informed through proper channels"
    }
]

# Tools
@mcp.tool()
def get_moral_principle(principle_name: str) -> Dict[str, Any]:
    """
    Get information about a specific moral principle
    
    Args:
        principle_name: Name of the moral principle (honesty, respect, responsibility, fairness, compassion)
    
    Returns:
        Dictionary containing principle information
    """
    principle_name = principle_name.lower().strip()
    
    if principle_name not in MORAL_PRINCIPLES:
        available = list(MORAL_PRINCIPLES.keys())
        return {
            "error": f"Principle '{principle_name}' not found",
            "available_principles": available,
            "suggestion": f"Try one of: {', '.join(available)}"
        }
    
    principle = MORAL_PRINCIPLES[principle_name].copy()
    principle["name"] = principle_name.title()
    principle["retrieved_at"] = datetime.now().isoformat()
    
    return principle

@mcp.tool()
def list_moral_principles() -> Dict[str, Any]:
    """
    List all available moral principles
    
    Returns:
        Dictionary containing all moral principles with brief descriptions
    """
    principles_summary = {}
    
    for name, details in MORAL_PRINCIPLES.items():
        principles_summary[name] = {
            "definition": details["definition"],
            "importance": details["importance"]
        }
    
    return {
        "total_principles": len(MORAL_PRINCIPLES),
        "principles": principles_summary,
        "retrieved_at": datetime.now().isoformat()
    }

@mcp.tool()
def analyze_ethical_scenario(scenario_id: Optional[int] = None) -> Dict[str, Any]:
    """
    Analyze an ethical scenario and provide guidance
    
    Args:
        scenario_id: ID of the scenario to analyze (1-3), or None for random
    
    Returns:
        Dictionary containing scenario analysis and guidance
    """
    if scenario_id is None:
        import random
        scenario = random.choice(ETHICAL_SCENARIOS)
    else:
        scenarios = [s for s in ETHICAL_SCENARIOS if s["id"] == scenario_id]
        if not scenarios:
            return {
                "error": f"Scenario {scenario_id} not found",
                "available_scenarios": [s["id"] for s in ETHICAL_SCENARIOS]
            }
        scenario = scenarios[0]
    
    # Add principle details
    relevant_principles = {}
    for principle_name in scenario["principles"]:
        if principle_name in MORAL_PRINCIPLES:
            relevant_principles[principle_name] = MORAL_PRINCIPLES[principle_name]
    
    return {
        "scenario": scenario,
        "relevant_principles": relevant_principles,
        "analysis": {
            "key_considerations": [
                "Consider all stakeholders affected",
                "Evaluate short-term vs long-term consequences",
                "Apply relevant moral principles consistently",
                "Seek input from trusted advisors if possible"
            ],
            "decision_framework": [
                "1. Identify the ethical dilemma clearly",
                "2. Consider all available options",
                "3. Apply relevant moral principles",
                "4. Evaluate potential consequences",
                "5. Make a decision and take responsibility"
            ]
        },
        "analyzed_at": datetime.now().isoformat()
    }

@mcp.tool()
def create_moral_assessment(situation: str, principles_to_consider: List[str] = None) -> Dict[str, Any]:
    """
    Create a moral assessment for a given situation
    
    Args:
        situation: Description of the situation to assess
        principles_to_consider: List of moral principles to focus on (optional)
    
    Returns:
        Dictionary containing moral assessment and recommendations
    """
    if not situation or not situation.strip():
        return {
            "error": "Situation description is required",
            "example": "Describe a situation like 'I found a wallet on the street with cash and ID'"
        }
    
    # Use specified principles or all principles
    if principles_to_consider:
        principles = {name: MORAL_PRINCIPLES[name] for name in principles_to_consider 
                     if name.lower() in MORAL_PRINCIPLES}
    else:
        principles = MORAL_PRINCIPLES
    
    # Generate assessment
    assessment = {
        "situation": situation,
        "applicable_principles": list(principles.keys()),
        "recommendations": [],
        "considerations": [],
        "potential_actions": []
    }
    
    # Add principle-based recommendations
    for principle_name, principle_data in principles.items():
        assessment["recommendations"].append({
            "principle": principle_name,
            "guidance": f"Apply {principle_name}: {principle_data['definition']}",
            "example_action": principle_data["examples"][0] if principle_data["examples"] else "Consider this principle in your decision"
        })
    
    # Add general considerations
    assessment["considerations"] = [
        "Who will be affected by your decision?",
        "What are the short-term and long-term consequences?",
        "Are you being consistent with your values?",
        "Would you be comfortable if others knew about your decision?",
        "Is there a way to minimize harm while doing the right thing?"
    ]
    
    # Add potential actions
    assessment["potential_actions"] = [
        "Gather more information before deciding",
        "Consult with trusted advisors or mentors",
        "Consider multiple solutions, not just binary choices",
        "Take time to reflect on your values and priorities",
        "Act with integrity, even if it's difficult"
    ]
    
    assessment["created_at"] = datetime.now().isoformat()
    
    return assessment

@mcp.tool()
def get_daily_moral_reflection() -> Dict[str, Any]:
    """
    Get a daily moral reflection prompt and guidance
    
    Returns:
        Dictionary containing daily reflection questions and moral guidance
    """
    import random
    
    reflection_prompts = [
        "How did I demonstrate honesty in my interactions today?",
        "What opportunities did I have to show respect to others?",
        "How did I take responsibility for my actions and decisions?",
        "In what ways did I practice fairness in my dealings with others?",
        "How did I show compassion and empathy today?"
    ]
    
    moral_quotes = [
        "The best way to find out if you can trust somebody is to trust them. - Ernest Hemingway",
        "In matters of style, swim with the current; in matters of principle, stand like a rock. - Thomas Jefferson",
        "The time is always right to do what is right. - Martin Luther King Jr.",
        "Character is like a tree and reputation like a shadow. The shadow is what we think of it; the tree is the real thing. - Abraham Lincoln",
        "Be yourself and speak your truth, even if your voice shakes. - Maggie Kuhn"
    ]
    
    daily_challenges = [
        "Practice active listening in at least one conversation",
        "Express gratitude to someone who has helped you",
        "Admit a mistake and take steps to correct it",
        "Stand up for someone who needs support",
        "Make a decision based on your values, not convenience"
    ]
    
    return {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "reflection_prompt": random.choice(reflection_prompts),
        "moral_quote": random.choice(moral_quotes),
        "daily_challenge": random.choice(daily_challenges),
        "principles_focus": random.sample(list(MORAL_PRINCIPLES.keys()), 2),
        "guidance": "Take a few minutes to honestly reflect on these questions. Moral growth comes from regular self-examination and conscious effort to improve.",
        "generated_at": datetime.now().isoformat()
    }

# Resources
@mcp.resource("moral://principles")
def get_principles_resource() -> str:
    """Resource containing all moral principles in detailed format"""
    content = "# Moral Principles Guide\n\n"
    content += f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
    
    for name, details in MORAL_PRINCIPLES.items():
        content += f"## {name.title()}\n\n"
        content += f"**Definition:** {details['definition']}\n\n"
        content += f"**Why it matters:** {details['importance']}\n\n"
        content += "**Examples:**\n"
        for example in details['examples']:
            content += f"- {example}\n"
        content += "\n---\n\n"
    
    return content

@mcp.resource("moral://scenarios")
def get_scenarios_resource() -> str:
    """Resource containing ethical scenarios for analysis"""
    content = "# Ethical Scenarios Collection\n\n"
    content += f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
    
    for scenario in ETHICAL_SCENARIOS:
        content += f"## Scenario {scenario['id']}: {scenario['title']}\n\n"
        content += f"**Situation:** {scenario['scenario']}\n\n"
        content += f"**Dilemma:** {scenario['dilemma']}\n\n"
        content += f"**Relevant Principles:** {', '.join(scenario['principles'])}\n\n"
        content += f"**Suggested Approach:** {scenario['suggested_approach']}\n\n"
        content += "---\n\n"
    
    return content

@mcp.resource("moral://daily-guide")
def get_daily_guide_resource() -> str:
    """Resource containing daily moral guidance"""
    content = "# Daily Moral Guidance\n\n"
    content += f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
    
    content += "## Morning Reflection Questions\n\n"
    content += "- What kind of person do I want to be today?\n"
    content += "- How can I live according to my values?\n"
    content += "- What opportunities might I have to help others?\n"
    content += "- How can I practice integrity in my decisions?\n\n"
    
    content += "## Evening Reflection Questions\n\n"
    content += "- How did I demonstrate my values today?\n"
    content += "- What moral challenges did I face and how did I handle them?\n"
    content += "- What can I learn from today's experiences?\n"
    content += "- How can I improve tomorrow?\n\n"
    
    content += "## Weekly Moral Goals\n\n"
    content += "- Practice one act of kindness daily\n"
    content += "- Be honest in all communications\n"
    content += "- Take responsibility for mistakes\n"
    content += "- Show respect for diverse viewpoints\n"
    content += "- Make decisions based on principles, not convenience\n\n"
    
    return content

if __name__ == "__main__":
    # Run the server
    mcp.run()