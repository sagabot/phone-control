#!/usr/bin/env python3
"""
Initialize GitHub repository for Phone Control
"""

import os
import subprocess
import sys

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        print(f"   Error: {e.stderr}")
        return False

def init_git_repo():
    """Initialize git repository"""
    print("📁 Initializing Git repository...")
    
    # Check if already a git repo
    if os.path.exists(".git"):
        print("✅ Git repository already exists!")
        return True
    
    # Initialize git
    if not run_command("git init", "Initializing Git repository"):
        return False
    
    # Add all files
    if not run_command("git add .", "Adding files to Git"):
        return False
    
    # Initial commit
    if not run_command('git commit -m "Initial commit: Phone Control app"', "Creating initial commit"):
        return False
    
    return True

def create_github_repo():
    """Create GitHub repository (requires GitHub CLI)"""
    print("🐙 Creating GitHub repository...")
    
    # Check if GitHub CLI is installed
    try:
        subprocess.run(["gh", "--version"], check=True, capture_output=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ GitHub CLI not found!")
        print("   Please install GitHub CLI: https://cli.github.com/")
        print("   Or create the repository manually on GitHub.com")
        return False
    
    # Create repository
    repo_name = "phone-control"
    description = "A wireless mouse and keyboard control system for Android and Python"
    
    command = f'gh repo create {repo_name} --public --description "{description}" --source=. --remote=origin --push'
    
    if not run_command(command, "Creating GitHub repository"):
        return False
    
    return True

def setup_github_workflows():
    """Setup GitHub workflows"""
    print("⚙️  Setting up GitHub workflows...")
    
    # The workflow file is already created
    print("✅ GitHub Actions workflow already configured!")
    return True

def main():
    """Main function"""
    print("🚀 Phone Control - GitHub Repository Setup")
    print("=" * 50)
    
    # Initialize git
    if not init_git_repo():
        print("❌ Failed to initialize Git repository!")
        sys.exit(1)
    
    # Create GitHub repository
    if not create_github_repo():
        print("⚠️  Failed to create GitHub repository automatically!")
        print("   Please create it manually at https://github.com/new")
        print("   Repository name: phone-control")
        print("   Description: A wireless mouse and keyboard control system for Android and Python")
        print("   Make it public")
        print("   Don't initialize with README, .gitignore, or license (we already have them)")
    
    # Setup workflows
    setup_github_workflows()
    
    print("\n🎉 GitHub repository setup completed!")
    print("\n📋 Next steps:")
    print("1. Update the repository URL in README.md")
    print("2. Update email addresses in CONTRIBUTING.md and SECURITY.md")
    print("3. Push any remaining changes: git push origin main")
    print("4. Create your first release!")
    
    print("\n💡 Useful commands:")
    print("   git status                    # Check repository status")
    print("   git add .                     # Add all changes")
    print("   git commit -m 'message'       # Commit changes")
    print("   git push origin main          # Push to GitHub")
    print("   gh release create v1.0.0      # Create a release")

if __name__ == "__main__":
    main()
