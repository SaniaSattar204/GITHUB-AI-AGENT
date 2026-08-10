"""
Main Entry Point - GitHub AI Agent
"""
import os
import sys
import logging
from dotenv import load_dotenv

# Add current directory to path (fix for import errors)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Load environment from root directory
load_dotenv()

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def test_connection():
    """Test GitHub connection"""
    try:
        from github import Github, Auth
        
        token = os.getenv("GITHUB_TOKEN")
        repo_name = os.getenv("GITHUB_REPOSITORY")
        
        if not token or not repo_name:
            logger.error("Missing environment variables")
            return False
        
        auth = Auth.Token(token)
        g = Github(auth=auth)
        g.get_user()  # Test connection
        logger.info(f"✅ Connected to: {repo_name}")
        return True
    except Exception as e:
        logger.error(f"❌ Connection failed: {e}")
        return False

def run_solver(issue_number: int):
    """Run the solver agent on a specific issue"""
    try:
        from src.agents.solver_agent_ollama import SolverAgentOllama as SolverAgent
        
        logger.info(f"🤖 Starting Solver Agent for issue #{issue_number}")
        solver = SolverAgent()
        result = solver.process(issue_number)
        
        if result.get("pr_url"):
            logger.info(f"✅ PR created: {result['pr_url']}")
        else:
            logger.warning(f"⚠️ No PR created: {result.get('error', 'Unknown error')}")
        
        return result
    except ImportError as e:
        logger.error(f"❌ SolverAgent import error: {e}")
        logger.info("💡 Install required packages: pip install langchain langchain-openai")
        return None
    except Exception as e:
        logger.error(f"❌ Solver failed: {e}")
        return None

def main():
    """Main function"""
    logger.info("🚀 GitHub AI Agent Starting...")
    logger.info("=" * 50)
    
    # Step 1: Test GitHub connection
    if not test_connection():
        logger.error("❌ GitHub connection failed. Check your .env file")
        return
    
    # Step 2: Get issue number from command line or use default
    if len(sys.argv) > 1:
        try:
            issue_number = int(sys.argv[1])
        except ValueError:
            logger.error("Please provide a valid issue number")
            return
    else:
        issue_number = 1  # Default issue number
        logger.info(f"Using default issue #{issue_number}")
    
    # Step 3: Run solver
    logger.info(f"📝 Running Solver Agent on issue #{issue_number}")
    result = run_solver(issue_number)
    
    logger.info("=" * 50)
    if result and result.get("pr_url"):
        logger.info(f"✅ Success! PR created: {result['pr_url']}")
    else:
        logger.info("✅ Agent execution complete")

if __name__ == "__main__":
    main()