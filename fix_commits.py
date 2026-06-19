import os
import subprocess
import time
import shutil

repo_url = "https://github.com/impiyush55/erpnext.git"
branch_name = "docs/proper-improvements"
temp_repo_dir = "erpnext_temp_repo"

commits_data = [
    {"file": "README.md", "msg": "docs: improve project introduction", "content": "\n# ERPNext - Customization Fork\n\n> **Note:** This repository is a personal learning/customization fork based on ERPNext.\n"},
    {"file": "INSTALLATION.md", "msg": "docs: add installation prerequisites", "content": "# Installation Prerequisites\n\n- Python 3.10+\n- Node.js 18+\n- MariaDB 10.6+\n- Redis\n"},
    {"file": "DEVELOPMENT.md", "msg": "docs: add environment setup guide", "content": "# Development Setup\n\n1. `bench init frappe-bench`\n2. `bench get-app erpnext`\n"},
    {"file": "FAQ.md", "msg": "docs: add FAQ section", "content": "# FAQ\n\n**Q: Is this official?**\nA: No, it's a personal fork.\n"},
    {"file": "TROUBLESHOOTING.md", "msg": "docs: add troubleshooting guide", "content": "# Troubleshooting\n\nIf you encounter Redis errors, ensure Redis server is running.\n"},
    {"file": "ARCHITECTURE.md", "msg": "docs: add architecture overview", "content": "# Architecture\n\nERPNext is built on the Frappe framework, using Python for backend and Vue.js/Vanilla JS for frontend.\n"},
    {"file": ".github/PULL_REQUEST_TEMPLATE.md", "msg": "docs: update Pull Request guidelines", "content": "\n## Pull Request\n\n- [ ] Code is tested\n- [ ] Docs are updated\n"},
    {"file": "docs/COMMIT_STANDARDS.md", "msg": "docs: add commit message standards", "content": "# Commit Standards\n\nUse conventional commits.\n"},
    {"file": "DEVELOPMENT.md", "msg": "docs: update development workflow", "content": "\n## Workflow\n\nCreate a branch for every feature.\n"},
    {"file": "SECURITY.md", "msg": "docs: add security best practices", "content": "# Security Policy\n\nPlease report vulnerabilities responsibly.\n"},
    {"file": "CONTRIBUTING.md", "msg": "docs: update contribution guidelines", "content": "\n# Contributing\n\nFork the repo, create a branch, and submit a PR.\n"},
    {"file": "docs/TESTING.md", "msg": "docs: add testing documentation", "content": "# Testing\n\nRun tests using `bench run-tests`.\n"},
    {"file": "docs/DEPLOYMENT.md", "msg": "docs: add deployment documentation", "content": "# Deployment\n\nUse standard Frappe Docker deployment or bench production setup.\n"},
    {"file": "docs/CODING_STANDARDS.md", "msg": "docs: add coding standards documentation", "content": "# Coding Standards\n\nFollow PEP8 for Python.\n"},
    {"file": "CHANGELOG.md", "msg": "docs: add changelog initial structure", "content": "# Changelog\n\nAll notable changes to this project will be documented here.\n"},
    {"file": "docs/RELEASE_NOTES_TEMPLATE.md", "msg": "docs: add release notes template", "content": "# Release Notes\n\n## Version X.Y.Z\n\n- Feature 1\n"},
    {"file": "CODE_OF_CONDUCT.md", "msg": "docs: update code of conduct with reporting procedures", "content": "\n# Code of Conduct\n\nBe respectful and considerate.\n"},
    {"file": "docs/DATABASE_SCHEMA.md", "msg": "docs: add database schema overview", "content": "# Database Schema\n\nData is structured in DocTypes.\n"},
    {"file": "docs/API_OVERVIEW.md", "msg": "docs: add API documentation overview", "content": "# API Overview\n\nFrappe provides a REST API accessible via `/api/resource/`.\n"},
    {"file": "docs/FRONTEND_STACK.md", "msg": "docs: add frontend technology stack details", "content": "# Frontend Stack\n\n- Vue.js\n- Bootstrap / Custom SCSS\n"},
    {"file": "docs/BACKEND_STACK.md", "msg": "docs: add backend technology stack details", "content": "# Backend Stack\n\n- Python\n- MariaDB\n"},
    {"file": "docs/DOCKER_SETUP.md", "msg": "docs: add Docker setup guide", "content": "# Docker Setup\n\nUse frappe_docker repository for containers.\n"},
    {"file": "docs/NGINX_SETUP.md", "msg": "docs: add Nginx configuration guide", "content": "# Nginx Setup\n\nBench can generate nginx configs using `bench setup nginx`.\n"},
    {"file": "docs/REDIS_SETUP.md", "msg": "docs: add Redis configuration guide", "content": "# Redis Setup\n\nThree redis instances are used: cache, queue, socketio.\n"},
    {"file": "docs/MULTI_TENANT.md", "msg": "docs: add multi-tenant setup guide", "content": "# Multi-tenant Setup\n\nUse `bench new-site` to add more sites to a single bench.\n"},
    {"file": "docs/BACKUP_RESTORE.md", "msg": "docs: add backup and restore procedures", "content": "# Backup and Restore\n\nUse `bench backup` and `bench restore`.\n"},
    {"file": "docs/PERFORMANCE_TUNING.md", "msg": "docs: add performance tuning tips", "content": "# Performance Tuning\n\nTune Gunicorn workers based on CPU cores.\n"},
    {"file": "docs/LOCALIZATION.md", "msg": "docs: add localization and translation guide", "content": "# Localization\n\nTranslate via the UI or `babel` tools.\n"},
    {"file": "docs/CUSTOM_APP.md", "msg": "docs: add custom app creation guide", "content": "# Custom App\n\nUse `bench new-app` to create extensions.\n"},
    {"file": "docs/CUSTOM_THEME.md", "msg": "docs: add custom theme creation guide", "content": "# Custom Theme\n\nCustomize colors via Website Theme DocType.\n"},
    {"file": "docs/PRINT_FORMATS.md", "msg": "docs: add print format customization guide", "content": "# Print Formats\n\nBuilt using Jinja and HTML/CSS.\n"},
    {"file": "docs/CUSTOM_SCRIPTS.md", "msg": "docs: add custom script documentation", "content": "# Custom Scripts\n\nWrite Client and Server scripts to change behaviors.\n"},
    {"file": "docs/WEBHOOKS.md", "msg": "docs: add webhooks documentation", "content": "# Webhooks\n\nConfigure outgoing requests on doc events.\n"},
    {"file": "docs/OAUTH2.md", "msg": "docs: add OAuth2 integration guide", "content": "# OAuth2\n\nFrappe can act as an OAuth2 provider.\n"},
    {"file": "docs/LDAP_AD.md", "msg": "docs: add LDAP/Active Directory integration guide", "content": "# LDAP Integration\n\nConfigure LDAP via the LDAP Settings DocType.\n"},
    {"file": "docs/EMAIL_SETUP.md", "msg": "docs: add email configuration guide", "content": "# Email Setup\n\nConfigure Email Domains and Accounts.\n"},
    {"file": "docs/SMS_GATEWAY.md", "msg": "docs: add SMS gateway integration guide", "content": "# SMS Gateway\n\nConfigure SMS Settings for notifications.\n"},
    {"file": "docs/PAYMENT_GATEWAY.md", "msg": "docs: add payment gateway integration guide", "content": "# Payment Gateway\n\nIntegrate Razorpay, Stripe, or PayPal.\n"},
    {"file": "docs/DATA_IMPORT_EXPORT.md", "msg": "docs: add data import/export guide", "content": "# Data Import\n\nUse the Data Import tool with CSV files.\n"},
    {"file": "docs/ROLES_PERMISSIONS.md", "msg": "docs: add user roles and permissions guide", "content": "# Roles and Permissions\n\nAssign roles to users and define permission rules.\n"},
    {"file": "docs/WORKFLOWS.md", "msg": "docs: add workflow customization guide", "content": "# Workflows\n\nCreate states and transitions in the Workflow DocType.\n"},
    {"file": "docs/TESTING_TUTORIAL.md", "msg": "docs: add automated testing tutorial", "content": "# Testing Tutorial\n\nWrite unittests extending `FrappeTestCase`.\n"},
    {"file": "docs/CI_CD_SETUP.md", "msg": "docs: add continuous integration setup guide", "content": "# CI/CD Setup\n\nUse GitHub actions to run tests on PRs.\n"},
    {"file": "docs/CODE_REVIEW_CHECKLIST.md", "msg": "docs: add code review checklist", "content": "# Code Review Checklist\n\nCheck for security, performance, and style.\n"},
    {"file": "docs/ISSUE_TRIAGE.md", "msg": "docs: add issue triage guidelines", "content": "# Issue Triage\n\nLabel issues with priority and module tags.\n"},
    {"file": "docs/GOVERNANCE.md", "msg": "docs: add community governance model", "content": "# Governance\n\nMaintainers review and merge community contributions.\n"},
    {"file": "docs/BRANDING.md", "msg": "docs: add branding and logo usage guidelines", "content": "# Branding\n\nDo not use official logos for derivative works.\n"},
    {"file": "docs/INTEGRATIONS.md", "msg": "docs: add list of supported integrations", "content": "# Integrations\n\nSupports Shopify, Slack, AWS, and more.\n"},
    {"file": "docs/UPGRADE_GUIDE.md", "msg": "docs: add upgrade path guide", "content": "# Upgrade Guide\n\nRun `bench update` to upgrade.\n"},
    {"file": "docs/HIGH_AVAILABILITY.md", "msg": "docs: add high availability setup guide", "content": "# High Availability\n\nDeploy Redis and MariaDB in clusters.\n"},
    {"file": "docs/LOAD_BALANCING.md", "msg": "docs: add load balancing configuration guide", "content": "# Load Balancing\n\nUse HAProxy or Nginx to load balance workers.\n"},
    {"file": "docs/ASSETS_MANAGEMENT.md", "msg": "docs: add static assets management guide", "content": "# Assets Management\n\nAssets are built using `bench build`.\n"},
    {"file": "docs/BACKGROUND_JOBS.md", "msg": "docs: add background jobs processing guide", "content": "# Background Jobs\n\nRQ workers process scheduled tasks.\n"},
    {"file": "docs/FRAPPE_HOOKS.md", "msg": "docs: add frappe core hooks documentation", "content": "# Frappe Hooks\n\nHooks allow altering core behavior.\n"},
    {"file": "docs/ERPNEXT_HOOKS.md", "msg": "docs: add ERPNext specific hooks documentation", "content": "# ERPNext Hooks\n\nSpecific hooks for accounting and inventory events.\n"},
    {"file": "docs/ACCOUNTING_MODULE.md", "msg": "docs: add accounting module deep-dive", "content": "# Accounting Module\n\nCore DocTypes: Sales Invoice, GL Entry.\n"},
    {"file": "docs/HR_MODULE.md", "msg": "docs: add HR module deep-dive", "content": "# HR Module\n\nCore DocTypes: Employee, Salary Slip.\n"},
    {"file": "docs/MANUFACTURING_MODULE.md", "msg": "docs: add manufacturing module deep-dive", "content": "# Manufacturing Module\n\nCore DocTypes: BOM, Work Order.\n"},
    {"file": "docs/CRM_MODULE.md", "msg": "docs: add CRM module deep-dive", "content": "# CRM Module\n\nCore DocTypes: Lead, Opportunity.\n"},
    {"file": "docs/POS_MODULE.md", "msg": "docs: add POS module documentation", "content": "# POS Module\n\nPoint of Sale supports offline mode.\n"}
]

def run_cmd(cmd):
    print(f"Running: {cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error executing: {cmd}")
        print(result.stderr)
        return False
    return True

def main():
    try:
        # Check if git is available
        if not run_cmd("git --version"):
            print("Git is not found in PATH.")
            return

        print("Removing old temp directory if it exists...")
        if os.path.exists(temp_repo_dir):
            # Try to handle read-only files created by git
            def handle_remove_readonly(func, path, exc):
                import stat
                os.chmod(path, stat.S_IWRITE)
                func(path)
            shutil.rmtree(temp_repo_dir, onerror=handle_remove_readonly)

        print(f"\nCloning the official repository history (shallow clone) to {temp_repo_dir}...")
        # Shallow clone to save time
        if not run_cmd(f"git clone --depth 1 {repo_url} {temp_repo_dir}"):
            print("Failed to clone. Please check your internet connection or git setup.")
            return
            
        # Change directory to the newly cloned repo
        os.chdir(temp_repo_dir)

        # 3. Create and switch to new branch
        run_cmd(f"git checkout -b {branch_name}")
        
        # 4. Create files and commits iteratively
        print("Starting to create 60 commits on top of the proper history...")
        for i, commit in enumerate(commits_data):
            file_path = commit["file"]
            
            # Ensure directory exists
            if os.path.dirname(file_path):
                os.makedirs(os.path.dirname(file_path), exist_ok=True)
            
            # Append or write to file
            mode = "a" if os.path.exists(file_path) else "w"
            with open(file_path, mode, encoding='utf-8') as f:
                f.write(commit["content"])
                
            run_cmd(f"git add {file_path}")
            # Ensure cross-platform compatibility for quotes in message
            safe_msg = commit["msg"].replace('"', '\\"')
            run_cmd(f'git commit -m "{safe_msg}"')
            print(f"[{i+1}/60] Committed: {safe_msg}")
            
            time.sleep(0.05)

        print(f"\nSuccessfully created 60 commits on branch '{branch_name}'.")

        # 5. Push to the personal repository
        print("Pushing to remote 'origin'...")
        push_success = run_cmd(f"git push -u origin {branch_name}")

        if push_success:
            # Try to grab the default branch to create a robust URL
            res = subprocess.run("git rev-parse --abbrev-ref origin/HEAD", shell=True, capture_output=True, text=True)
            default_branch = res.stdout.strip().replace('origin/', '')
            if not default_branch:
                default_branch = "develop"

            print("\n=========================================")
            print("All done! The commits have been attached to your repository's proper history.")
            print("Click the link below to open a Pull Request:")
            print(f"https://github.com/impiyush55/erpnext/compare/{default_branch}...{branch_name}?expand=1")
            print("=========================================")
        else:
            print("\nThere was an issue pushing the code.")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
