Smart Serverless Automation Pipeline (AWS)

Overview

This project demonstrates an event-driven serverless pipeline using AWS.

When a file is uploaded to S3:

* Lambda is triggered
* Data is processed
* Stored in DynamoDB
* Errors monitored via CloudWatch

---

  Architecture

User → S3 → Lambda → DynamoDB → CloudWatch

---

 Technologies Used

* AWS S3
* AWS Lambda
* AWS DynamoDB
* AWS CloudWatch

---

 Live Demo

1. Upload a file to S3 bucket
2. Lambda triggers automatically
3. Check DynamoDB table (`pipeline-results`)

---

 Setup Steps

1. Create S3 bucket
2. Create Lambda function
3. Add S3 trigger
4. Create DynamoDB table
5. Attach IAM permissions
6. Create CloudWatch alarm

---

 Author

Sakshi Panchale
