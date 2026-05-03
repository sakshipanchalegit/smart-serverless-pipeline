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

This project is event-driven and does not have a public URL.

To test the system:

1. Upload a file to the S3 bucket  
2. Lambda function is triggered automatically  
3. Processed data is stored in DynamoDB (`pipeline-results`)  
4. Check results in AWS Console  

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
