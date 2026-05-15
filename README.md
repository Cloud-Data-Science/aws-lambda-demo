# AWS Lambda Demo - Deprecated Packages

This is a demo AWS Lambda function that intentionally contains **deprecated and vulnerable packages** to demonstrate BobGuard's detection and auto-fix capabilities.

## 🎯 Purpose

This demo showcases how BobGuard can:
1. **Detect deprecated packages** (boto3 0.0.1, urllib3 1.10)
2. **Identify security vulnerabilities** (requests 2.6.0 with CVE-2018-18074, pyyaml 3.12 with CVE-2017-18342)
3. **Flag unpinned dependencies** (python-dateutil)
4. **Recommend removing unnecessary packages** (simplejson)
5. **Auto-generate fixed requirements.txt**

## 📋 Lambda Function Overview

**Function Name:** User Data Processor  
**Runtime:** Python 3.9+  
**Trigger:** S3 Event (new file upload)  
**Purpose:** Process user data from S3 and store in DynamoDB

### Features
- Validates user data structure
- Enriches user records with metadata
- Calculates user engagement scores
- Stores processed data in DynamoDB
- Error handling and logging

## 🚨 Intentional Issues in requirements.txt

| Package | Version | Issue | Severity | CVE |
|---------|---------|-------|----------|-----|
| boto3 | 0.0.1 | Extremely outdated (current: 1.34.x) | HIGH | N/A |
| requests | 2.6.0 | Security vulnerability | CRITICAL | CVE-2018-18074 |
| urllib3 | 1.10 | Deprecated, compatibility issues | MEDIUM | N/A |
| pyyaml | 3.12 | Arbitrary code execution | CRITICAL | CVE-2017-18342 |
| python-dateutil | (unpinned) | Version not specified | LOW | N/A |
| simplejson | 3.8.0 | Unnecessary (json is built-in) | LOW | N/A |

## 🔍 Running BobGuard Scan

### Basic Scan
```bash
# Scan the Lambda demo directory
python -m bobguard.cli scan examples/aws-lambda-demo

# Expected output: 6 findings
# - 2 CRITICAL vulnerabilities (requests, pyyaml)
# - 2 HIGH severity deprecated packages (boto3, urllib3)
# - 1 MEDIUM unpinned dependency (python-dateutil)
# - 1 LOW unnecessary package (simplejson)
```

### Generate HTML Report
```bash
python -m bobguard.cli scan examples/aws-lambda-demo \
  --output-format html \
  --output-file lambda-scan-report.html
```

### Auto-Fix Mode
```bash
# BobGuard will generate fixed requirements.txt
python -m bobguard.cli scan examples/aws-lambda-demo --auto-fix

# This creates: requirements.txt.fixed
```

## ✅ Expected Fixed requirements.txt

After BobGuard auto-fix, the requirements should look like:

```txt
# AWS Lambda Dependencies - FIXED by BobGuard
# All packages updated to latest secure versions

# Updated from 0.0.1 to latest stable
boto3==1.34.51

# Updated from 2.6.0 to fix CVE-2018-18074
requests==2.31.0

# Updated from 1.10 to latest compatible version
urllib3==2.2.0

# Updated from 3.12 to fix CVE-2017-18342
pyyaml==6.0.1

# Pinned to specific version for reproducibility
python-dateutil==2.8.2

# REMOVED: simplejson (unnecessary, use built-in json module)
```

## 📊 BobGuard Detection Details

### 1. Deprecated Package Detection
```
Finding: boto3==0.0.1 is severely outdated
Current Version: 1.34.51
Risk: HIGH
Recommendation: Update to boto3==1.34.51
Reason: Version 0.0.1 is from 2013, missing 10+ years of features and security fixes
```

### 2. Vulnerability Detection
```
Finding: requests==2.6.0 has known security vulnerability
CVE: CVE-2018-18074
Risk: CRITICAL
CVSS Score: 7.5
Recommendation: Update to requests==2.31.0
Reason: Vulnerable to HTTP request smuggling attacks
```

### 3. Unpinned Dependency Detection
```
Finding: python-dateutil version not specified
Risk: MEDIUM
Recommendation: Pin to python-dateutil==2.8.2
Reason: Unpinned versions can cause unexpected behavior in production
```

### 4. Unnecessary Package Detection
```
Finding: simplejson==3.8.0 is unnecessary
Risk: LOW
Recommendation: Remove simplejson, use built-in json module
Reason: Python's built-in json module is sufficient for most use cases
```

## 🎬 Demo Workflow

1. **Initial State**: Lambda function with vulnerable dependencies
2. **Run BobGuard**: `python -m bobguard.cli scan examples/aws-lambda-demo`
3. **Review Findings**: BobGuard reports 6 issues with detailed explanations
4. **Auto-Fix**: BobGuard generates `requirements.txt.fixed` with all issues resolved
5. **Verify**: Compare original vs fixed requirements
6. **Deploy**: Use fixed requirements for production deployment

## 🏗️ Lambda Function Architecture

```
┌─────────────────┐
│   S3 Bucket     │
│  (User Data)    │
└────────┬────────┘
         │ Trigger
         ▼
┌─────────────────┐
│  Lambda Function│
│  - Validate     │
│  - Enrich       │
│  - Calculate    │
└────────┬────────┘
         │ Store
         ▼
┌─────────────────┐
│   DynamoDB      │
│  (User Table)   │
└─────────────────┘
```

## 📝 Sample S3 Event

```json
{
  "Records": [{
    "s3": {
      "bucket": {"name": "user-data-bucket"},
      "object": {"key": "users/batch-001.json"}
    }
  }]
}
```

## 📦 Sample User Data

```json
{
  "users": [
    {
      "user_id": "user_001",
      "email": "john@example.com",
      "name": "John Doe",
      "phone": "+1234567890",
      "activity_count": 15
    }
  ]
}
```

## 🎯 Value Proposition

This demo proves BobGuard can:
- ✅ **Save time**: Automatically detect 6 dependency issues in seconds
- ✅ **Reduce risk**: Identify 2 critical CVEs before deployment
- ✅ **Improve quality**: Ensure all dependencies are pinned and up-to-date
- ✅ **Automate fixes**: Generate corrected requirements.txt automatically
- ✅ **Prevent incidents**: Catch issues before they reach production

## 🚀 Next Steps

After running BobGuard:
1. Review the generated `requirements.txt.fixed`
2. Test Lambda function with updated dependencies
3. Update Lambda deployment package
4. Deploy to AWS with secure dependencies
5. Set up BobGuard in CI/CD pipeline for continuous monitoring

## 📚 Related Documentation

- [BobGuard Main README](../../README.md)
- [Vulnerable App Demo](../vulnerable-app/README.md)
- [AWS Lambda Best Practices](https://docs.aws.amazon.com/lambda/latest/dg/best-practices.html)
- [Python Dependency Security](https://pypi.org/project/safety/)

---

**Note**: This is a demo repository with intentionally vulnerable code. Never use these dependency versions in production!