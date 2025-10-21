from crewai import Agent, Task, Crew, Process
from src.agents.api_analyzer import APIAnalyzerAgent
import json

class APICopilotCrew:
    def __init__(self):
        print("🚀 Initializing API Copilot Multi-Agent Crew...")
        
        # Initialize specialized agents
        self.api_analyzer = APIAnalyzerAgent()
        
        # Create additional agents
        self.test_generator_agent = Agent(
            role="QA Test Automation Engineer",
            goal="Generate comprehensive test cases for API endpoints",
            backstory="""You are an expert QA engineer specializing in API testing 
            automation. You create robust test scenarios covering positive, negative, 
            and edge cases for RESTful APIs.""",
            verbose=True
        )
        
        self.security_analyst_agent = Agent(
            role="API Security Specialist", 
            goal="Identify security vulnerabilities in API specifications",
            backstory="""You are a cybersecurity expert focused on API security.
            You specialize in identifying authentication flaws, injection vulnerabilities,
            and data exposure risks in API designs.""",
            verbose=True
        )
        
        self.documentation_agent = Agent(
            role="Technical Documentation Expert",
            goal="Create clear, comprehensive API documentation",
            backstory="""You are a technical writer who excels at creating 
            developer-friendly documentation that explains complex API concepts 
            in simple terms.""",
            verbose=True
        )
    
    def analyze_api_spec(self, openapi_spec):
        print("🔍 Starting multi-agent API analysis...")
        
        # Create tasks for each agent
        analysis_task = Task(
            description=f"Analyze this OpenAPI specification: {json.dumps(openapi_spec, indent=2)}",
            agent=self.api_analyzer.agent,
            expected_output="Comprehensive API analysis report with statistics and insights"
        )
        
        security_task = Task(
            description=f"Perform security analysis on this API spec: {json.dumps(openapi_spec, indent=2)}",
            agent=self.security_analyst_agent,
            expected_output="Security vulnerability report with risk assessment"
        )
        
        test_task = Task(
            description=f"Generate test cases for this API: {json.dumps(openapi_spec, indent=2)}",
            agent=self.test_generator_agent, 
            expected_output="Comprehensive test suite with positive/negative scenarios"
        )
        
        docs_task = Task(
            description=f"Create documentation for this API: {json.dumps(openapi_spec, indent=2)}",
            agent=self.documentation_agent,
            expected_output="Clear API documentation with examples"
        )
        
        # Create the crew
        api_crew = Crew(
            agents=[self.api_analyzer.agent, self.security_analyst_agent, 
                   self.test_generator_agent, self.documentation_agent],
            tasks=[analysis_task, security_task, test_task, docs_task],
            process=Process.sequential,
            verbose=True
        )
        
        print("👥 Crew assembled! Starting analysis...")
        return api_crew.kickoff()

# Test the full crew
if __name__ == "__main__":
    print("🧪 Testing Full API Copilot Crew...")
    
    # Test OpenAPI specification
    test_spec = {
        "openapi": "3.0.0",
        "info": {
            "title": "E-Commerce API",
            "version": "1.0.0",
            "description": "Complete e-commerce platform API"
        },
        "paths": {
            "/products": {
                "get": {
                    "summary": "List all products",
                    "responses": {
                        "200": {"description": "Successful response"},
                        "500": {"description": "Server error"}
                    }
                },
                "post": {
                    "summary": "Create new product",
                    "responses": {
                        "201": {"description": "Product created"},
                        "400": {"description": "Bad request"}
                    }
                }
            },
            "/products/{id}": {
                "get": {
                    "summary": "Get product by ID", 
                    "responses": {
                        "200": {"description": "Successful response"},
                        "404": {"description": "Product not found"}
                    }
                },
                "put": {
                    "summary": "Update product",
                    "responses": {
                        "200": {"description": "Product updated"},
                        "404": {"description": "Product not found"}
                    }
                },
                "delete": {
                    "summary": "Delete product",
                    "responses": {
                        "204": {"description": "Product deleted"},
                        "404": {"description": "Product not found"}
                    }
                }
            },
            "/users": {
                "post": {
                    "summary": "Create user account",
                    "responses": {
                        "201": {"description": "User created"},
                        "400": {"description": "Invalid input"}
                    }
                }
            }
        }
    }
    
    copilot = APICopilotCrew()
    result = copilot.analyze_api_spec(test_spec)
    
    print("\n" + "="*50)
    print("🎉 FULL API COPILOT CREW TEST COMPLETE!")
    print("="*50)
    print(result)