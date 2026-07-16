# 🖼️ Serverless Image Resizer

## 🎯 Purpose
Automatically resize/optimize images the moment they are uploaded to an S3 bucket — no servers to manage, fully event-driven, and scales to zero when idle.

## 🧰 AWS Services Used
- **Amazon S3** – stores original uploads and resized output images
- **AWS Lambda** – triggered on S3 `PutObject` event, performs the resize
- **Amazon CloudWatch** – logs and monitors Lambda executions
- **AWS IAM** – least-privilege role for Lambda to read/write S3

## 🏗️ Architecture
```
User Upload → S3 (raw-images bucket)
                 │
                 ▼ (S3 Event Trigger)
            AWS Lambda (resize function)
                 │
                 ▼
        S3 (resized-images bucket)
```
*(Insert your architecture diagram image here — draw.io / Excalidraw / AWS icons work well)*

## ⚙️ How It Works
1. User uploads an image to the `raw-images` S3 bucket.
2. The upload event automatically triggers a Lambda function.
3. Lambda uses an image-processing library (e.g. Pillow for Python) to generate resized versions (thumbnail, medium, large).
4. Resized images are written to the `resized-images` bucket.
5. CloudWatch logs capture execution time, errors, and success events.

## 🎨 Creative Addition
- Generates **multiple sizes** (thumbnail/medium/large) in a single Lambda invocation instead of just one resize.
- Optional: sends a notification (via SNS) once processing completes.

## 📸 Screenshots
*(Add screenshots: S3 buckets, Lambda function config, CloudWatch logs, before/after image)*<img width="1919" height="845" alt="image" src="https://github.com/user-attachments/assets/2333825d-91e5-4948-8fea-ea10a9d3ee6b" />
<img width="1919" height="786" alt="image" src="https://github.com/user-attachments/assets/19577671-7e51-456e-8c98-c3b7e872a001" />
<img width="1824" height="1025" alt="image" src="https://github.com/user-attachments/assets/42157b3c-e812-4f08-b15f-423173510739" />
<img width="1919" height="1042" alt="image" src="https://github.com/user-attachments/assets/ae7b7f50-f954-49d7-975b-b653ae4154e8" />
<img width="1919" height="712" alt="image" src="https://github.com/user-attachments/assets/cc7a941c-674f-4dde-8c5d-708c5e4992e5" />

## 🚀 What's Next
- Add support for format conversion (e.g. auto-convert to WebP)
- Add a CloudFront distribution in front of the resized bucket for faster delivery

## 🧑‍💻 Tech Stack
Python, boto3, AWS Lambda, Amazon S3, Pillow
