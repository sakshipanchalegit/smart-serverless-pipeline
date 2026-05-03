import json
import boto3
from datetime import datetime

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('pipeline-results')

def lambda_handler(event, context):
    print("Lambda triggered")

    bucket = event['Records'][0]['s3']['bucket']['name']
    file_key = event['Records'][0]['s3']['object']['key']

    table.put_item(
        Item={
            'file_name': file_key,
            'bucket': bucket,
            'timestamp': datetime.now().isoformat(),
            'status': 'processed'
        }
    )

    return {'statusCode': 200}