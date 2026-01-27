---
name: "github-upload"
description: "Handles GitHub repository creation, initialization, and project uploads. Invoke when user wants to upload projects to GitHub or manage GitHub repositories."
---

# GitHub Upload Skill

This skill provides comprehensive GitHub project upload capabilities including repository initialization, git configuration, file staging, commit management, and remote repository operations.

## When to Use
- User wants to upload a project to GitHub
- User needs to initialize a git repository
- User wants to create a new GitHub repository
- User needs to manage git operations (add, commit, push)
- User wants to set up remote origin for an existing project

## Capabilities
1. **Repository Initialization**: Initialize git repository with proper configuration
2. **File Management**: Stage appropriate files, handle .gitignore creation
3. **Commit Management**: Create meaningful commits with descriptive messages
4. **Remote Operations**: Set up remote origin and push to GitHub
5. **Error Handling**: Handle common git errors (nested repos, lock files, etc.)
6. **GitHub CLI Integration**: Use GitHub CLI when available, fallback to manual methods

## Best Practices
- Always create a comprehensive .gitignore file first
- Check for existing git repositories to avoid nested repo issues
- Handle large files appropriately (consider git LFS if needed)
- Provide clear commit messages that describe changes
- Verify successful push operations
- Handle authentication requirements (SSH vs HTTPS)

## Common Scenarios
- New project upload to GitHub
- Existing project migration to GitHub
- Repository reinitialization
- Multi-branch management
- Large file handling

## Error Resolution
- Nested git repository conflicts
- Index.lock file issues
- Authentication problems
- Large file push failures
- Network connectivity issues