import requests
from twilio.rest import Client
import os

# Load credentials from environment variables
account_SID = os.getenv("TWILIO_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")

client = Client(account_SID, auth_token)

# WhatsApp recipients
recipients = [
    'whatsapp:+91XXXXXXXXXX',
    'whatsapp:+91YYYYYYYYYY'
]

# API URL
url = "https://remoteok.com/api"

def get_jobs():
    response = requests.get(url)
    return response.json()

def filter_jobs(jobs):
    for job in jobs:
        if isinstance(job, dict):
            title = job.get("position", "")

            if any(keyword in title.lower() for keyword in ["python", "engineer", "machine"]):
                return {
                    "company": job.get("company"),
                    "role": title,
                    "link": job.get("url")
                }
    return None

def send_whatsapp(message):
    for number in recipients:
        try:
            client.messages.create(
                from_="whatsapp:+14155238886",
                body=message,
                to=number
            )
            print(f"Sent to {number}")
        except Exception as e:
            print(f"Error sending to {number}: {e}")

def main():
    jobs = get_jobs()
    job = filter_jobs(jobs)

    if job:
        message = f"""JOB ALERT !!!

Company: {job['company']}
Role: {job['role']}
Link: {job['link']}
"""
        send_whatsapp(message)
    else:
        print("No matching jobs found.")

if __name__ == "__main__":
    main()
