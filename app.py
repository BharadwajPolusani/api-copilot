import streamlit as st
import json
import yaml
import os
from dotenv import load_dotenv
from src.main import APICopilotCrew
import tempfile

# Load environment variables
load_dotenv()

st.set_page_config(
    page_title="🚀 API Copilot - AI-Powered API Analysis",
    page_icon="🤖", 
    layout="wide"
)

st.title("🚀 API Copilot - Multi-Agent AI API Analysis")
st.markdown("### Four AI specialists analyze your API specifications automatically")

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # API Key status
    api_key = os.getenv('OPENAI_API_KEY')
    if api_key:
        st.success("✅ OpenAI API Key: Loaded")
        st.metric("Credits Available", "$5.00")
    else:
        st.error("❌ OpenAI API Key: Missing")
    
    st.markdown("---")
    st.markdown("### 🎯 AI Specialists:")
    st.markdown("• **🏗️ API Architect** - Structure & design")
    st.markdown("• **🛡️ Security Expert** - Vulnerabilities & risks")  
    st.markdown("• **🧪 QA Engineer** - Test cases & validation")
    st.markdown("• **📖 Tech Writer** - Documentation & examples")
    
    st.markdown("---")
    st.markdown("### 💡 How to use:")
    st.markdown("1. Upload OpenAPI JSON/YAML file")
    st.markdown("2. AI agents analyze in sequence")
    st.markdown("3. Get comprehensive insights")
    st.markdown("4. Download results")

# Main area
uploaded_file = st.file_uploader(
    "📁 Upload OpenAPI Specification (JSON or YAML)",
    type=['json', 'yaml', 'yml'],
    help="Upload your OpenAPI specification file"
)

if uploaded_file is not None:
    try:
        # Read and parse file
        content = uploaded_file.getvalue().decode("utf-8")
        
        if uploaded_file.name.endswith(('.yaml', '.yml')):
            api_spec = yaml.safe_load(content)
        else:
            api_spec = json.loads(content)
        
        # Display basic info
        st.success("✅ File uploaded successfully!")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            endpoints = len(api_spec.get('paths', {}))
            st.metric("Endpoints", endpoints)
        with col2:
            version = api_spec.get('openapi', 'Unknown')
            st.metric("OpenAPI Version", version)
        with col3:
            title = api_spec.get('info', {}).get('title', 'Unknown')
            st.metric("API Title", title)
        with col4:
            methods = set()
            for path in api_spec.get('paths', {}).values():
                methods.update(path.keys())
            st.metric("HTTP Methods", len(methods))
        
        # Analysis button
        if st.button("🚀 Start AI Analysis", type="primary"):
            with st.spinner("🤖 AI agents are analyzing your API... This may take 2-3 minutes"):
                try:
                    # Initialize and run the copilot with real AI
                    copilot = APICopilotCrew()
                    results = copilot.analyze_api_spec(api_spec)
                    
                    # Display results
                    st.balloons()
                    st.success("🎉 AI Analysis Complete!")
                    
                    # Results in expandable sections
                    st.markdown("## 📊 Analysis Results")
                    
                    # Display the full analysis
                    with st.expander("📄 Full Analysis Report", expanded=True):
                        st.write(results)
                    
                    # Download results
                    st.download_button(
                        label="📥 Download Full Analysis Report",
                        data=str(results),
                        file_name="api_analysis_report.txt",
                        mime="text/plain"
                    )
                    
                except Exception as e:
                    st.error(f"❌ Analysis failed: {str(e)}")
                    st.info("💡 This might be due to API quota limits. Try the mock version or check your OpenAI credits.")
    
    except Exception as e:
        st.error(f"❌ Error processing file: {str(e)}")
        st.info("💡 Make sure you uploaded a valid OpenAPI JSON or YAML file")

else:
    # Demo section when no file uploaded
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🎯 What You'll Get:")
        st.markdown("""
        - **API Structure Analysis** - RESTfulness, design patterns
        - **Security Audit** - OWASP Top 10, authentication flaws  
        - **Test Suite** - Positive/negative/edge case scenarios
        - **Documentation** - Clear examples & best practices
        - **Performance Tips** - Optimization recommendations
        """)
    
    with col2:
        st.markdown("### 🚀 Benefits:")
        st.markdown("""
        - ✅ **Save 10+ hours** of manual review
        - ✅ **Catch issues** before production
        - ✅ **Improve API quality** with AI insights  
        - ✅ **Accelerate development** with automated docs
        - ✅ **Enterprise-ready** analysis at startup cost
        """)
    
    # Sample API spec for testing
    st.markdown("---")
    st.markdown("### 🧪 Try with Sample Data")
    
    sample_spec = {
        "openapi": "3.0.0",
        "info": {
            "title": "Sample E-Commerce API",
            "version": "1.0.0",
            "description": "Try the AI analysis with this sample specification"
        },
        "paths": {
            "/products": {
                "get": {"summary": "List products", "responses": {"200": {"description": "Success"}}},
                "post": {"summary": "Create product", "responses": {"201": {"description": "Created"}}}
            },
            "/users": {
                "post": {"summary": "Create user", "responses": {"201": {"description": "User created"}}}
            }
        }
    }
    
    st.json(sample_spec)

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using CrewAI, Streamlit, and OpenAI GPT-4")