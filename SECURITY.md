# Security Policy

## Project Overview

**AWS Lambda Demo - User Data Processor**  
**Owner:** Cloud-Data-Science  
**Last Updated:** May 2026

This is a demonstration project showcasing BobGuard's capability to detect and fix vulnerable dependencies in AWS Lambda functions. The project intentionally contains deprecated and vulnerable packages for educational purposes.

## ⚠️ Important Notice

**This is a demo repository with intentionally vulnerable dependencies.** The vulnerable packages are included specifically to demonstrate BobGuard's detection capabilities. **Never deploy this code to production without running BobGuard's auto-fix first.**

## Supported Versions

| Component | Version | Support Status |
|-----------|---------|----------------|
| Python Runtime | 3.9+ | ✅ Supported |
| Python Runtime | 3.8 | ⚠️ End of life Oct 2024 |
| Python Runtime | < 3.8 | ❌ Not supported |
| boto3 | 1.34.x | ✅ Recommended |
| boto3 | 0.0.1 (demo) | ❌ Intentionally vulnerable |

## Known Intentional Vulnerabilities

This demo project contains the following intentional security issues:

### Critical Vulnerabilities

1. **requests 2.6.0** - CVE-2018-18074
   - **Severity:** CRITICAL (CVSS 7.5)
   - **Issue:** HTTP request smuggling vulnerability
   - **Fix:** Update to `requests==2.31.0` or later
   - **BobGuard Detection:** ✅ Automatically detected and fixed

2. **pyyaml 3.12** - CVE-2017-18342
   - **Severity:** CRITICAL (CVSS 9.8)
   - **Issue:** Arbitrary code execution via unsafe YAML loading
   - **Fix:** Update to `pyyaml==6.0.1` or later
   - **BobGuard Detection:** ✅ Automatically detected and fixed

### High Severity Issues

3. **boto3 0.0.1**
   - **Severity:** HIGH
   - **Issue:** Extremely outdated (10+ years old), missing security patches
   - **Fix:** Update to `boto3==1.34.51` or later
   - **BobGuard Detection:** ✅ Automatically detected and fixed

4. **urllib3 1.10**
   - **Severity:** MEDIUM
   - **Issue:** Deprecated version with compatibility issues
   - **Fix:** Update to `urllib3==2.2.0` or later
   - **BobGuard Detection:** ✅ Automatically detected and fixed

## Reporting a Vulnerability

### For Demo Project Issues

If you discover a security vulnerability in this demo project's **code** (not the intentional dependency vulnerabilities), please report it responsibly:

1. **Do NOT** open a public GitHub issue
2. Email: security@cloud-data-science.example.com
3. Include:
   - Description of the vulnerability
   - Steps to reproduce
   - Potential impact
   - Suggested fix (if available)

### Response Timeline

- **Initial Response:** Within 48 hours
- **Vulnerability Assessment:** Within 5 business days
- **Fix Timeline:** 
  - Critical: 7 days
  - High: 14 days
  - Medium: 30 days
  - Low: 60 days

## Security Best Practices for AWS Lambda

### 1. Dependency Management

```bash
# Always scan dependencies before deployment
python -m bobguard.cli scan . --auto-fix

# Use the fixed requirements
pip install -r requirements.txt.fixed
```

### 2. AWS IAM Permissions

This Lambda function requires the following minimal IAM permissions:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:GetObject"
      ],
      "Resource": "arn:aws:s3:::user-data-bucket/*"
    },
    {
      "Effect": "Allow",
      "Action": [
        "dynamodb:PutItem",
        "dynamodb:GetItem",
        "dynamodb:UpdateItem"
      ],
      "Resource": "arn:aws:dynamodb:*:*:table/UserData"
    },
    {
      "Effect": "Allow",
      "Action": [
        "logs:CreateLogGroup",
        "logs:CreateLogStream",
        "logs:PutLogEvents"
      ],
      "Resource": "arn:aws:logs:*:*:*"
    }
  ]
}
```

**⚠️ Never use `*` permissions in production!**

### 3. Environment Variables

Never hardcode sensitive data. Use AWS Systems Manager Parameter Store or Secrets Manager:

```python
import boto3

ssm = boto3.client('ssm')
secret = ssm.get_parameter(Name='/lambda/api-key', WithDecryption=True)
```

### 4. Input Validation

Always validate and sanitize user input:

```python
def validate_user(user):
    """Validate user data structure"""
    required_fields = ['user_id', 'email', 'name']
    
    # Check required fields
    if not all(field in user for field in required_fields):
        return False
    
    # Validate email format
    import re
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(email_pattern, user['email']):
        return False
    
    return True
```

### 5. Error Handling

Never expose sensitive information in error messages:

```python
# ❌ Bad - exposes internal details
except Exception as e:
    return {'error': str(e), 'stack': traceback.format_exc()}

# ✅ Good - generic error message
except Exception as e:
    logger.error(f"Processing error: {str(e)}")
    return {'error': 'Internal processing error'}
```

### 6. DynamoDB Security

- Enable encryption at rest
- Use VPC endpoints for private connectivity
- Implement fine-grained access control
- Enable point-in-time recovery
- Set up CloudWatch alarms for unusual access patterns

### 7. S3 Security

- Enable bucket encryption (AES-256 or KMS)
- Block public access
- Enable versioning
- Use bucket policies to restrict access
- Enable CloudTrail logging

## Secure Deployment Checklist

Before deploying to production:

- [ ] Run BobGuard scan: `python -m bobguard.cli scan . --auto-fix`
- [ ] Update all dependencies to fixed versions
- [ ] Review and apply minimal IAM permissions
- [ ] Enable Lambda function encryption
- [ ] Configure VPC (if accessing private resources)
- [ ] Set up CloudWatch alarms and monitoring
- [ ] Enable AWS X-Ray tracing
- [ ] Configure dead letter queue (DLQ)
- [ ] Set appropriate timeout and memory limits
- [ ] Enable Lambda function versioning
- [ ] Implement proper error handling and logging
- [ ] Remove all hardcoded credentials
- [ ] Enable AWS WAF (if using API Gateway)
- [ ] Set up automated security scanning in CI/CD

## Security Monitoring

### CloudWatch Metrics to Monitor

- Invocation errors
- Throttles
- Duration (detect performance anomalies)
- Concurrent executions
- Dead letter queue messages

### CloudWatch Alarms

```bash
# Example: Alert on high error rate
aws cloudwatch put-metric-alarm \
  --alarm-name lambda-high-errors \
  --alarm-description "Alert when Lambda errors exceed threshold" \
  --metric-name Errors \
  --namespace AWS/Lambda \
  --statistic Sum \
  --period 300 \
  --threshold 10 \
  --comparison-operator GreaterThanThreshold
```

## Compliance

This demo project is for educational purposes only. For production use:

- Ensure compliance with GDPR (if processing EU user data)
- Implement data retention policies
- Enable audit logging
- Conduct regular security assessments
- Follow AWS Well-Architected Framework security pillar

## Additional Resources

- [AWS Lambda Security Best Practices](https://docs.aws.amazon.com/lambda/latest/dg/lambda-security.html)
- [OWASP Serverless Top 10](https://owasp.org/www-project-serverless-top-10/)
- [BobGuard Documentation](https://github.com/Cloud-Data-Science/bobguard)
- [AWS Security Hub](https://aws.amazon.com/security-hub/)
- [Python Security Best Practices](https://python.readthedocs.io/en/stable/library/security_warnings.html)

## License

This security policy applies to the AWS Lambda Demo project maintained by Cloud-Data-Science.

---

**Remember:** This is a demo with intentional vulnerabilities. Always run BobGuard before production deployment!