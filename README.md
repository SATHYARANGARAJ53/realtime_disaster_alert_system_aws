# 🚨 Real-Time Disaster Alert System using AWS

A fully serverless, cloud‑native disaster monitoring and alerting system built using AWS services.  
This project simulates a real‑world system that detects disasters and sends instant alerts in a cost‑efficient and automated manner.

---

## 🎯 Project Goal

To design and implement a **real-time disaster alert system** that:
- Detects disaster events
- Processes data automatically
- Sends instant alerts
- Operates entirely on AWS serverless services

This project was developed using **AWS Free Tier**, demonstrating the power of cloud automation with **zero infrastructure management**.

---

## 🌐 About the Project

In today’s world, timely disaster information is critical for public safety and emergency response teams.  
This project addresses that need by building a **near real-time disaster monitoring system** using an **event-driven architecture**.

The system processes:
- Periodic disaster feeds (via scheduled triggers)
- Uploaded CSV datasets (via S3 events)

All processing is automated using AWS serverless components.

---

## ✅ Key Features

- ✅ Near real-time disaster monitoring using **Amazon EventBridge**
- ✅ Scheduled **AWS Lambda** execution for disaster checks
- ✅ Instant **Email Alerts** via Amazon SNS
- ✅ **CSV Upload Support** using Amazon S3
- ✅ Automated processing triggered on file upload
- ✅ Disaster data stored in **Amazon DynamoDB**
- ✅ Secure access using **IAM roles and policies**
- ✅ Fully serverless, scalable, and cost-efficient design

---

## 🛠️ Tech Stack Used

- **Amazon S3** – Upload disaster-related CSV files  
- **AWS Lambda** – Serverless logic for automation  
- **Amazon EventBridge** – Scheduled disaster checks  
- **Amazon SNS** – Sends immediate email alerts  
- **Amazon DynamoDB** – Stores structured disaster alert data  
- **AWS IAM** – Manages secure permissions  

---

## 🌐 Data Source

This project uses the **GDACS (Global Disaster Alert and Coordination System)** RSS feed.

- Format: XML (RSS Feed)
- Update Frequency: Near real-time (periodically updated)
- Coverage: Global disaster alerts

---

## 🚀 Why This Project Matters

This project demonstrates how **cloud-native, event-driven architectures** can be used to build intelligent and automated systems that may assist emergency response workflows.

It highlights:
- Automation over manual intervention
- Real-time data processing
- Scalable and reliable cloud design
- Practical disaster management use cases

---

## 🌟 What I Gained

- Hands-on experience with **event-driven workflows**
- Strong understanding of **Lambda, SNS, EventBridge, and IAM**
- Practical knowledge of designing **real-time alert systems**
- Experience building a complete **end-to-end serverless application**

---
