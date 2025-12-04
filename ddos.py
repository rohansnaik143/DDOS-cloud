import requests
import time

# Replace with your ALB DNS name
ALB_URL = "http://ec2-s3alb-726314256.eu-north-1.elb.amazonaws.com/"

print("🚀 Sending requests to:", ALB_URL)

for i in range(200):  # send 10 requests
    try:
        response = requests.get(ALB_URL, timeout=3)
        print(f"Request {i+1}: {response.status_code}")
    except Exception as e:
        print(f"Request {i+1} failed:", e)
    time.sleep(2)  # wait 2 seconds between requests

print("\n✅ Done! Check CloudWatch → Alarm state (after 1 min).")
print("✅ You should receive an SNS email alert if everything is configured.")
