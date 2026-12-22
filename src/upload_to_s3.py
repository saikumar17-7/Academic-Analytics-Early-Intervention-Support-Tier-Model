
import boto3
import os

# AWS configuration
BUCKET_NAME = "academic-analytics-demo-unique123"

session = boto3.Session(
    profile_name="academic-analytics",
    region_name="ap-south-1"
)

s3 = session.client("s3")

# Project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

files_to_upload = {
    "data/validated_students.csv": "data/validated_students.csv",
    "reports/student_support_tiers.csv": "reports/student_support_tiers.csv",
    "reports/academic_summary.csv": "reports/academic_summary.csv"
}

for local_file, s3_key in files_to_upload.items():
    file_path = os.path.join(BASE_DIR, local_file)

    if os.path.exists(file_path):
        s3.upload_file(file_path, BUCKET_NAME, s3_key)
        print(f"Uploaded successfully: {local_file}")
    else:
        print(f"File not found: {file_path}")

print("\nAWS S3 upload process completed!")
