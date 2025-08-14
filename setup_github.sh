#!/bin/bash

# Script to set up GitHub repository for nmap_scanner
# Run this after creating the repository on GitHub

echo "🚀 Setting up GitHub repository for nmap_scanner"
echo "================================================"

# Replace YOUR_USERNAME with your actual GitHub username
# Replace REPO_NAME with your repository name (e.g., nmap_scanner)

echo "Please enter your GitHub username:"
read github_username

echo "Please enter your repository name (e.g., nmap_scanner):"
read repo_name

echo "Adding remote origin..."
git remote add origin https://github.com/$github_username/$repo_name.git

echo "Pushing to GitHub..."
git branch -M main
git push -u origin main

echo "✅ Repository successfully pushed to GitHub!"
echo "🌐 Your repository is now available at: https://github.com/$github_username/$repo_name"
