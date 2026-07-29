# Automated Cost Optimizer using AWS (Lambda + CloudWatch)

## Project Overview

This project demonstrates how to automatically reduce AWS costs by stopping unused EC2 instances using AWS Lambda and CloudWatch.

Instead of manually monitoring instances, the system:

- Detects running EC2 instances
- Automatically stops them
- Helps avoid unnecessary charges

## Objective

- Minimize AWS billing
- Automate resource management
- Implement serverless cost optimization

## AWS Services Used

- AWS Lambda – Runs automation code
- Amazon CloudWatch – Triggers Lambda on schedule

## Architecture Flow

CloudWatch Trigger → Lambda Function → EC2 → Stop Instances

## Features

- Automatically stops running EC2 instances
- Scheduled execution using CloudWatch
- Serverless (no infrastructure needed)
- Reduces unnecessary AWS cost

## 1.EC2

<img width="676" height="26" alt="image" src="https://github.com/user-attachments/assets/b74f9019-8536-4ca1-930d-aa6cdf6e2ad9" />

## 2.Lambda function

<img width="811" height="425" alt="image" src="https://github.com/user-attachments/assets/59b0d420-9317-4ed2-b4de-90df0c9b8f00" />

## Output: Running instances automatically stopped

<img width="824" height="335" alt="image" src="https://github.com/user-attachments/assets/66356a3b-593f-4a96-9e26-73c3cf7390d1" />
