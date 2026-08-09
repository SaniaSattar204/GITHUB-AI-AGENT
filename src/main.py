"""
Main Entry Point - GitHub AI Agent
"""
import os
import sys
import logging
from dotenv import load_dotenv

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

# Load environment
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
        from src.tools.github_tools import GitHubTools
        github = GitHubTools()
        logger.info(f"✅ Connected to: {github.repo_name}")
        return True
    except Exception as e:
        logger.error(f"❌ Connection failed: {e}")
        return False

def test_planner():
    """Test planner agent on a specific issue"""
    try:
        from src.agents.planner_agent import PlannerAgent
        issue_number = 1  # Change to your issue number
        
        planner = PlannerAgent()
        result = planner.process(issue_number)
        logger.info(f"✅ Planner result: {result}")
        return result
    except Exception as e:
        logger.error(f"❌ Planner failed: {e}")
        return None

def main():
    """Main function"""
    logger.info("🚀 GitHub AI Agent Starting...")
    logger.info("=" * 50)
    
    # Step 1: Test GitHub connection
    if not test_connection():
        logger.error("❌ GitHub connection failed. Check your .env file")
        return
    
    # Step 2: Test planner (optional)
    logger.info("📝 Testing planner agent...")
    test_planner()
    
    logger.info("=" * 50)
    logger.info("✅ Agent ready! Add issue number to test")

if __name__ == "__main__":
    main()
    