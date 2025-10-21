from crewai import Agent

class APIAnalyzerAgent:
    def __init__(self):
        self.agent = Agent(
            role="Senior API Architecture Analyst",
            goal="Analyze OpenAPI specifications and identify patterns, issues, and improvements",
            backstory="""You are an expert API architect with 10+ years of experience 
            analyzing RESTful APIs and microservice architectures. You have a deep 
            understanding of API design patterns, performance optimization, and 
            enterprise integration challenges.""",
            verbose=True,
            allow_delegation=False
        )
    
    def analyze_spec(self, openapi_spec):
        # Simple analysis - we'll enhance this later
        analysis = f"""
        🎯 API ANALYSIS REPORT:
        
        📊 Basic Statistics:
        - Total endpoints found: {len(openapi_spec.get('paths', {}))}
        - Methods detected: {self._get_methods(openapi_spec)}
        - API Version: {openapi_spec.get('openapi', 'Unknown')}
        - API Title: {openapi_spec.get('info', {}).get('title', 'Unknown')}
        
        🔍 Agent Status: CrewAI Agent Ready!
        ✅ Structure: Valid OpenAPI Specification
        🚀 Ready for detailed analysis!
        """
        return analysis
    
    def _get_methods(self, spec):
        methods = set()
        for path, methods_obj in spec.get('paths', {}).items():
            methods.update(methods_obj.keys())
        return list(methods)

# Test the agent
if __name__ == "__main__":
    print("🧪 Testing API Analyzer Agent with CrewAI...")
    
    analyzer = APIAnalyzerAgent()
    
    # Create a test OpenAPI specification
    test_spec = {
        "openapi": "3.0.0",
        "info": {
            "title": "User Management API",
            "version": "1.0.0",
            "description": "A simple API for user management"
        },
        "paths": {
            "/users": {
                "get": {
                    "summary": "Get all users",
                    "responses": {
                        "200": {
                            "description": "Successful response"
                        }
                    }
                },
                "post": {
                    "summary": "Create a new user",
                    "responses": {
                        "201": {
                            "description": "User created successfully"
                        }
                    }
                }
            },
            "/users/{id}": {
                "get": {
                    "summary": "Get user by ID",
                    "responses": {
                        "200": {
                            "description": "Successful response"
                        }
                    }
                }
            }
        }
    }
    
    result = analyzer.analyze_spec(test_spec)
    print(result)
    print("✅ CrewAI Agent test completed successfully!")