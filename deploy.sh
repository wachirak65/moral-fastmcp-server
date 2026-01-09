#!/bin/bash

# FastMCP Cloud Deployment Script
# สคริปต์สำหรับ deploy ไปยัง FastMCP Cloud

echo "🚀 FastMCP Cloud Deployment Script"
echo "=================================="

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "📁 Initializing Git repository..."
    git init
    git add .
    git commit -m "Initial commit: Moral FastMCP Server"
else
    echo "✅ Git repository already initialized"
fi

# Check for uncommitted changes
if [ -n "$(git status --porcelain)" ]; then
    echo "📝 Committing changes..."
    git add .
    git commit -m "Update: Prepare for FastMCP Cloud deployment"
else
    echo "✅ No uncommitted changes"
fi

echo ""
echo "🌐 FastMCP Cloud Deployment Steps:"
echo "1. Push this repository to GitHub"
echo "2. Visit https://fastmcp.cloud"
echo "3. Sign in with GitHub"
echo "4. Create new project"
echo "5. Select this repository"
echo "6. Configure server file: my_server.py"
echo "7. Deploy!"

echo ""
echo "📋 Repository Contents:"
echo "✅ my_server.py - Main FastMCP server"
echo "✅ requirements.txt - Dependencies"
echo "✅ README.md - Documentation"
echo "✅ fastmcp.json - Deployment config"
echo "✅ LICENSE - MIT License"
echo "✅ .gitignore - Git ignore rules"

echo ""
echo "🔗 After deployment, your server will be available at:"
echo "https://your-project-name.fastmcp.cloud"

echo ""
echo "🎯 Next Steps:"
echo "1. Create GitHub repository"
echo "2. Push files: git remote add origin <your-repo-url>"
echo "3. Push files: git push -u origin main"
echo "4. Deploy on FastMCP Cloud"

echo ""
echo "✨ Your FastMCP Moral Guidance Server is ready for cloud deployment!"