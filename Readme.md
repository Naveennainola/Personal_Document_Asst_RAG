# This is a step-by-step document to understand this project

## Requirements.txt
This file has all the requirements to install before running this project
Command - pip install -r Requirements.txt

## Commands to push the project to Github repository

1. Create a git folder
git init

2. Stash all the untracked folders
git add .

3. Commit to your local repository
git commit -m "<any message>"

4. Link your remote repository to your project folder
git remote add origin <repo_Name>

5. Push your project to github repository
git push origin main

## if git push doesn't work, check if your credentials are being accepted by github and if not then try:
git config --global user.name <YourUserName>

git config --global user.email <YourEmailId>

