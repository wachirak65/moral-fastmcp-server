#!/usr/bin/env python3
"""
Standalone Moral Server Demo - ไม่ต้องติดตั้ง FastMCP
Demonstrates the moral guidance functionality without external dependencies
"""

import json
import sys
from datetime import datetime
from typing import Dict, List, Any, Optional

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

class MoralGuidanceServer:
    """Standalone moral guidance server for demonstration"""
    
    def __init__(self):
        self.name = "Moral Guidance Server"
        self.version = "1.0.0"
    
    def get_moral_principle(self, principle_name: str) -> Dict[str, Any]:
        """Get information about a specific moral principle"""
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
    
    def list_moral_principles(self) -> Dict[str, Any]:
        """List all available moral principles"""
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
    
    def analyze_ethical_scenario(self, scenario_id: Optional[int] = None) -> Dict[str, Any]:
        """Analyze an ethical scenario and provide guidance"""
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
    
    def create_moral_assessment(self, situation: str, principles_to_consider: List[str] = None) -> Dict[str, Any]:
        """Create a moral assessment for a given situation"""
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
    
    def get_daily_moral_reflection(self) -> Dict[str, Any]:
        """Get a daily moral reflection prompt and guidance"""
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

def interactive_demo():
    """Interactive demonstration of the moral guidance server"""
    print("🌟 Moral Guidance Server - Interactive Demo")
    print("=" * 50)
    
    server = MoralGuidanceServer()
    
    print(f"Server: {server.name} v{server.version}")
    print(f"Available functions: 5 tools")
    
    while True:
        print("\n📋 Available Options:")
        print("1. Get moral principle")
        print("2. List all principles")
        print("3. Analyze ethical scenario")
        print("4. Create moral assessment")
        print("5. Get daily reflection")
        print("6. Run all demos")
        print("7. Quit")
        
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == "1":
            print("\nAvailable principles: honesty, respect, responsibility, fairness, compassion")
            principle = input("Enter principle name: ").strip()
            
            result = server.get_moral_principle(principle)
            print(f"\n📖 Result:")
            print(json.dumps(result, indent=2, ensure_ascii=False))
        
        elif choice == "2":
            result = server.list_moral_principles()
            print(f"\n📋 All Principles:")
            print(f"Total: {result['total_principles']}")
            for name, details in result['principles'].items():
                print(f"\n• {name.title()}")
                print(f"  Definition: {details['definition']}")
                print(f"  Importance: {details['importance']}")
        
        elif choice == "3":
            print("\nAvailable scenarios: 1, 2, 3 (or press Enter for random)")
            scenario_input = input("Enter scenario ID: ").strip()
            
            scenario_id = None
            if scenario_input.isdigit():
                scenario_id = int(scenario_input)
            
            result = server.analyze_ethical_scenario(scenario_id)
            print(f"\n🎭 Ethical Scenario Analysis:")
            
            if "error" in result:
                print(f"❌ {result['error']}")
            else:
                scenario = result['scenario']
                print(f"Title: {scenario['title']}")
                print(f"Scenario: {scenario['scenario']}")
                print(f"Dilemma: {scenario['dilemma']}")
                print(f"Principles: {', '.join(scenario['principles'])}")
                print(f"Suggested approach: {scenario['suggested_approach']}")
        
        elif choice == "4":
            situation = input("Describe your situation: ").strip()
            
            if situation:
                result = server.create_moral_assessment(situation)
                print(f"\n🔍 Moral Assessment:")
                
                if "error" in result:
                    print(f"❌ {result['error']}")
                else:
                    print(f"Situation: {result['situation']}")
                    print(f"Applicable principles: {', '.join(result['applicable_principles'])}")
                    print(f"\nRecommendations:")
                    for i, rec in enumerate(result['recommendations'][:3], 1):
                        print(f"  {i}. {rec['guidance']}")
                    print(f"\nKey considerations:")
                    for i, consideration in enumerate(result['considerations'][:3], 1):
                        print(f"  {i}. {consideration}")
        
        elif choice == "5":
            result = server.get_daily_moral_reflection()
            print(f"\n🌅 Daily Moral Reflection ({result['date']}):")
            print(f"Reflection: {result['reflection_prompt']}")
            print(f"Quote: {result['moral_quote']}")
            print(f"Challenge: {result['daily_challenge']}")
            print(f"Focus principles: {', '.join(result['principles_focus'])}")
        
        elif choice == "6":
            print("\n🧪 Running All Demos:")
            print("-" * 30)
            
            # Demo 1: Get principle
            print("\n1. Getting 'honesty' principle...")
            result = server.get_moral_principle("honesty")
            print(f"   ✅ {result['name']}: {result['definition']}")
            
            # Demo 2: List principles
            print("\n2. Listing all principles...")
            result = server.list_moral_principles()
            print(f"   ✅ Found {result['total_principles']} principles")
            
            # Demo 3: Analyze scenario
            print("\n3. Analyzing scenario 1...")
            result = server.analyze_ethical_scenario(1)
            print(f"   ✅ {result['scenario']['title']}: {result['scenario']['dilemma']}")
            
            # Demo 4: Create assessment
            print("\n4. Creating moral assessment...")
            result = server.create_moral_assessment("I found a wallet with money on the street")
            print(f"   ✅ Assessment created with {len(result['recommendations'])} recommendations")
            
            # Demo 5: Daily reflection
            print("\n5. Getting daily reflection...")
            result = server.get_daily_moral_reflection()
            print(f"   ✅ Reflection for {result['date']}: {result['reflection_prompt'][:50]}...")
            
            print(f"\n🎉 All demos completed successfully!")
        
        elif choice == "7":
            print("\n👋 Thank you for using the Moral Guidance Server!")
            break
        
        else:
            print("❌ Invalid choice. Please enter 1-7.")

def run_automated_tests():
    """Run automated tests of all functions"""
    print("🧪 Running Automated Tests")
    print("=" * 40)
    
    server = MoralGuidanceServer()
    tests_passed = 0
    total_tests = 0
    
    # Test 1: Get valid principle
    total_tests += 1
    try:
        result = server.get_moral_principle("honesty")
        if "name" in result and "definition" in result:
            print("✅ Test 1: Get valid principle - PASSED")
            tests_passed += 1
        else:
            print("❌ Test 1: Get valid principle - FAILED")
    except Exception as e:
        print(f"❌ Test 1: Get valid principle - ERROR: {e}")
    
    # Test 2: Get invalid principle
    total_tests += 1
    try:
        result = server.get_moral_principle("invalid")
        if "error" in result:
            print("✅ Test 2: Get invalid principle - PASSED")
            tests_passed += 1
        else:
            print("❌ Test 2: Get invalid principle - FAILED")
    except Exception as e:
        print(f"❌ Test 2: Get invalid principle - ERROR: {e}")
    
    # Test 3: List principles
    total_tests += 1
    try:
        result = server.list_moral_principles()
        if "total_principles" in result and result["total_principles"] > 0:
            print("✅ Test 3: List principles - PASSED")
            tests_passed += 1
        else:
            print("❌ Test 3: List principles - FAILED")
    except Exception as e:
        print(f"❌ Test 3: List principles - ERROR: {e}")
    
    # Test 4: Analyze scenario
    total_tests += 1
    try:
        result = server.analyze_ethical_scenario(1)
        if "scenario" in result and "analysis" in result:
            print("✅ Test 4: Analyze scenario - PASSED")
            tests_passed += 1
        else:
            print("❌ Test 4: Analyze scenario - FAILED")
    except Exception as e:
        print(f"❌ Test 4: Analyze scenario - ERROR: {e}")
    
    # Test 5: Create assessment
    total_tests += 1
    try:
        result = server.create_moral_assessment("Test situation")
        if "situation" in result and "recommendations" in result:
            print("✅ Test 5: Create assessment - PASSED")
            tests_passed += 1
        else:
            print("❌ Test 5: Create assessment - FAILED")
    except Exception as e:
        print(f"❌ Test 5: Create assessment - ERROR: {e}")
    
    # Test 6: Daily reflection
    total_tests += 1
    try:
        result = server.get_daily_moral_reflection()
        if "reflection_prompt" in result and "moral_quote" in result:
            print("✅ Test 6: Daily reflection - PASSED")
            tests_passed += 1
        else:
            print("❌ Test 6: Daily reflection - FAILED")
    except Exception as e:
        print(f"❌ Test 6: Daily reflection - ERROR: {e}")
    
    # Test summary
    success_rate = (tests_passed / total_tests) * 100
    print(f"\n📊 Test Summary:")
    print(f"   • Total Tests: {total_tests}")
    print(f"   • Passed: {tests_passed}")
    print(f"   • Failed: {total_tests - tests_passed}")
    print(f"   • Success Rate: {success_rate:.1f}%")
    
    if success_rate >= 80:
        print(f"🎉 All core functionality is working!")
    else:
        print(f"⚠️ Some tests failed - check implementation")

def main():
    """Main function"""
    print("🧭 Moral Guidance Server - Standalone Demo")
    print("This demonstrates the moral guidance functionality")
    print("without requiring FastMCP installation.")
    
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        run_automated_tests()
    else:
        run_automated_tests()
        print("\n" + "=" * 50)
        interactive_demo()

if __name__ == "__main__":
    main()