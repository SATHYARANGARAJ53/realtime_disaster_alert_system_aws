
import boto3
import csv
from datetime import datetime

# Environment variables
s3 = boto3.client('s3')
sns = boto3.client('sns')
dynamodb = boto3.resource('dynamodb')
TABLE_NAME = 'disaster_alerts'
SNS_TOPIC_ARN = 'arn:aws:sns:us-east-1:001920500215:disaster_alert_topic'

def lambda_handler(event, context):
    try:
        # Extract bucket and file info from S3 event
        bucket = event['Records'][0]['s3']['bucket']['name']
        key = event['Records'][0]['s3']['object']['key']

        response = s3.get_object(Bucket=bucket, Key=key)
        lines = response['Body'].read().decode('utf-8').splitlines()

        reader = csv.DictReader(lines)
        table = dynamodb.Table(TABLE_NAME)

        found_alerts = []

        # Process each row in CSV
        for row in reader:
            if row['type'].lower() in ['earthquake', 'flood', 'cyclone']:
                
                timestamp = datetime.utcnow().isoformat()
                disaster_id = f"{row['type']}-{timestamp}"

                alert = {
                    'disaster_id': disaster_id,
                    'type': row['type'],
                    'location': row['location'],
                    'severity': row['severity'],
                    'description': row['description'],
                    'timestamp': timestamp
                }

                # Save to DynamoDB
                table.put_item(Item=alert)

                # Add to list for SNS message
                found_alerts.append(alert)

        # Send SNS alert if disasters found
        if found_alerts:
            message = "🚨 Disaster Alerts Detected:\n\n"

            for alert in found_alerts:
                message += (
                    f"Type: {alert['type']}\n"
                    f"Location: {alert['location']}\n"
                    f"Severity: {alert['severity']}\n"
                    f"Description: {alert['description']}\n"
                    f"Time: {alert['timestamp']}\n"
                    "-----------------------------\n"
                )

            sns.publish(
                TopicArn=SNS_TOPIC_ARN,
                Message=message,
                Subject="⚠ Disaster Alerts Detected!"
            )
        
        else:
            # If NO disaster alerts found
            sns.publish(
                TopicArn=SNS_TOPIC_ARN,
                Message="No disaster events detected in the uploaded CSV.",
                Subject=" No Disaster Alerts"
            )

	
        return {"status": "success"}

    except Exception as e:
        print("Error:", e)
        return {"status": "error", "detail": str(e)}