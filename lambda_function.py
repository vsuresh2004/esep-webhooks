import json
import os
import urllib.request

def lambda_handler(event, context):
    slack_url = os.environ.get("SLACK_URL")
    try:
        body = json.loads(event["body"])
        issue = body.get("issue", {})
        issue_url = issue.get("html_url", "No issue URL found")
        message = {"text": f"New GitHub Issue Created: {issue_url}"}
        req = urllib.request.Request(
            slack_url,
            data=json.dumps(message).encode("utf-8"),
            headers={"Content-Type": "application/json"}
        )
        urllib.request.urlopen(req)
        return {"statusCode": 200, "body": json.dumps({"message": "Posted to Slack"})}
    except Exception as e:
        return {"statusCode": 500, "body": json.dumps({"error": str(e)})}
