"""Simple test to verify /generate endpoint works"""
import requests
import json

print("Testing /generate endpoint...")
print("-" * 50)

# Test data
data = {
    "topic": "Python Programming",
    "expertise_level": "beginner",
    "duration_weeks": 12,
    "time_commitment": "moderate"
}

try:
    # Make POST request
    response = requests.post(
        "http://localhost:7860/generate",
        json=data,
        headers={"Content-Type": "application/json"}
    )
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    
    if response.status_code == 200:
        result = response.json()
        if result.get('success'):
            path_id = result.get('path_id')
            redirect_url = result.get('redirect_url')
            print(f"\n✅ SUCCESS!")
            print(f"Path ID: {path_id}")
            print(f"Result URL: http://localhost:7860{redirect_url}")
        else:
            print("\n❌ Response indicates failure")
    else:
        print(f"\n❌ HTTP Error: {response.status_code}")
        
except requests.exceptions.ConnectionError:
    print("❌ ERROR: Cannot connect to server at http://localhost:7860")
    print("Make sure the server is running: python app_working.py")
except Exception as e:
    print(f"❌ ERROR: {e}")
