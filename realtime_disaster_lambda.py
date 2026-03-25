import boto3
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime

sns = boto3.client("sns")
dynamodb = boto3.resource("dynamodb")

TABLE_NAME = "disaster_alerts"
SNS_TOPIC_ARN = "arn:aws:sns:us-east-1:001920500215:disaster_alert_topic"

table = dynamodb.Table(TABLE_NAME)

API_URL = "https://www.gdacs.org/xml/rss.xml"

def lambda_handler(event, context):
    try:
        # Fetch XML data
        with urllib.request.urlopen(API_URL) as response:
            xml_data = response.read()

        root = ET.fromstring(xml_data)

        found_alerts = []

        # RSS → channel → item
        for item in root.findall(".//item"):
            title = item.findtext("title", "").lower()
            description = item.findtext("description", "")
            pub_date = item.findtext("pubDate", "")

            # Detect disaster type from title
            if any(d in title for d in ["flood", "earthquake", "cyclone"]):
                disaster_type = (
                    "flood" if "flood" in title else
                    "earthquake" if "earthquake" in title else
                    "cyclone"
                )

                timestamp = datetime.utcnow().isoformat()
                disaster_id = f"{disaster_type}-{timestamp}"

                alert = {
                    "disaster_id": disaster_id,
                    "type": disaster_type,
                    "location": "Unknown",
                    "severity": "unknown",
                    "description": description,
                    "timestamp": timestamp
                }

                table.put_item(Item=alert)
                found_alerts.append(alert)

        # SNS notification
        if found_alerts:
            msg = "🚨 Disaster Alerts Detected:\n\n"
            for a in found_alerts:
                msg += (
                    f"Type: {a['type']}\n"
                    f"Description: {a['description']}\n"
                    f"Time: {a['timestamp']}\n"
                    "--------------------------\n"
                )

            sns.publish(
                TopicArn=SNS_TOPIC_ARN,
                Message=msg,
                Subject="⚠ Disaster Alerts Detected!"
            )
        else:
            sns.publish(
                TopicArn=SNS_TOPIC_ARN,
                Message="No major disasters detected from feed.",
                Subject=" No Disaster Alerts"
            )

        return {"status": "success"}

    except Exception as e:
        print("Error:", e)
        return {"status": "error", "detail": str(e)}
