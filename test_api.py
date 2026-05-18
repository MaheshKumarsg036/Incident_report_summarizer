import requests

def test_summarizer():
    url = "http://127.0.0.1:8000/summarize"
    incident_text = """
    2024-05-10 14:00:00 - High latency detected on API Gateway.
    2024-05-10 14:05:00 - Database connection pool exhausted in User Service.
    2024-05-10 14:10:00 - On-call engineer (Alice) paged.
    2024-05-10 14:15:00 - Alice identified a leaked connection in the /profile endpoint.
    2024-05-10 14:30:00 - Patch deployed to fix connection leak.
    2024-05-10 14:45:00 - Metrics returned to baseline. Connections stable.
    """
    
    payload = {"raw_text": incident_text}
    
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        print("Success!")
        print(response.json())
    except Exception as e:
        print(f"Error: {e}")
        print("Make sure the server is running (python main.py)")

if __name__ == "__main__":
    test_summarizer()
