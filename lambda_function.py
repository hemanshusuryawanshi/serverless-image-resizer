import boto3
from PIL import Image
import io
import os
import urllib.parse

s3 = boto3.client('s3')

RESIZE_WIDTH = 300
RESIZE_HEIGHT = 300

def lambda_handler(event, context):
    # Get bucket and key from the S3 event
    record = event['Records'][0]
    bucket = record['s3']['bucket']['name']
    key = urllib.parse.unquote_plus(record['s3']['object']['key'])

    # Safety check: only process files in input/, ignore everything else
    if not key.startswith('input/'):
        print(f"Skipping non-input file: {key}")
        return {'statusCode': 200, 'body': 'Skipped'}

    print(f"Processing: {key}")

    # Download the original image
    response = s3.get_object(Bucket=bucket, Key=key)
    image_bytes = response['Body'].read()

    # Open and resize (keeping aspect ratio, fitting within box)
    image = Image.open(io.BytesIO(image_bytes))

    # Convert to RGB if needed (handles PNGs with transparency, etc.)
    if image.mode in ('RGBA', 'P'):
        image = image.convert('RGB')

    image.thumbnail((RESIZE_WIDTH, RESIZE_HEIGHT))

    # Save resized image to buffer
    buffer = io.BytesIO()
    image_format = 'JPEG'
    image.save(buffer, format=image_format, quality=85)
    buffer.seek(0)

    # Build output key: input/photo.jpg -> output/photo.jpg
    filename = key.split('/')[-1]
    filename_no_ext = os.path.splitext(filename)[0]
    output_key = f"output/{filename_no_ext}.jpg"

    # Upload resized image
    s3.put_object(
        Bucket=bucket,
        Key=output_key,
        Body=buffer,
        ContentType='image/jpeg'
    )

    print(f"Saved resized image to: {output_key}")

    return {
        'statusCode': 200,
        'body': f'Resized {key} -> {output_key}'
    }
