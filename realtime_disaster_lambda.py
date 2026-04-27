import boto3
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime
import hashlib

sns = boto3.client("sns")
dynamodb = boto3.resource("dynamodb")

TABLE_NAME = "disaster_table"
SNS_TOPIC_ARN = "arn:aws:sns:us-east-1:001920500215:disaster_topic"

table = dynamodb.Table(TABLE_NAME)

API_URL = "https://www.gdacs.org/xml/rss.xml"

def generate_disaster_id(title, pub_date):
    raw = title + pub_date
    return hashlib.md5(raw.encode()).hexdigest()

def lambda_handler(event, context):
    try:
        with urllib.request.urlopen(API_URL) as response:
            xml_data = response.read()

        root = ET.fromstring(xml_data)
        found_alerts = []

        for item in root.findall(".//item"):
            title = item.findtext("title", "").lower()
            description = item.findtext("description", "")
            pub_date = item.findtext("pubDate", "")

            if any(d in title for d in ["flood", "earthquake", "cyclone"]):
                disaster_type = (
                    "flood" if "flood" in title else
                    "earthquake" if "earthquake" in title else
                    "cyclone"
                )

                disaster_id = generate_disaster_id(title, pub_date)

                # Check duplicate
                existing = table.get_item(Key={"disaster_id": disaster_id})

                if "Item" in existing:
                    continue

                alert = {
                    "disaster_id": disaster_id,
                    "type": disaster_type,
                    "title": title,
                    "description": description,
                    "timestamp": pub_date
                }

                table.put_item(Item=alert)
                found_alerts.append(alert)

        if found_alerts:
            msg = "🚨 New Disaster Alerts Detected:\n\n"
            for a in found_alerts:
                msg += (
                    f"Type: {a['type']}\n"
                    f"Title: {a['title']}\n"
                    f"Description: {a['description']}\n"
                    f"Time: {a['timestamp']}\n"
                    "----------------------\n"
                )

            sns.publish(
                TopicArn=SNS_TOPIC_ARN,
                Message=msg,
                Subject="⚠ New Disaster Alerts"
            )

        return {"status": "success", "new_alerts": len(found_alerts)}

    except Exception as e:
        print("Error:", str(e))
        return {"status": "error", "detail": str(e)}
