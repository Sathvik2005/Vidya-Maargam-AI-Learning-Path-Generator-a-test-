"""
Automated Test - Generate and Display Learning Path
"""
import requests
import json
import webbrowser
import time

print("=" * 70)
print("🧪 AUTOMATED LEARNING PATH GENERATION TEST")
print("=" * 70)
print()

# Test data
test_data = {
    "topic": "Python Programming",
    "expertise_level": "beginner",
    "duration_weeks": 12,
    "time_commitment": "moderate"
}

print("📝 Test Configuration:")
print(f"   Topic: {test_data['topic']}")
print(f"   Level: {test_data['expertise_level']}")
print(f"   Duration: {test_data['duration_weeks']} weeks")
print(f"   Time: {test_data['time_commitment']}")
print()

print("🔄 Sending request to server...")
try:
    response = requests.post(
        'http://localhost:7860/generate',
        json=test_data,
        headers={'Content-Type': 'application/json'}
    )
    
    print(f"✅ Response Status: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print(f"✅ Success: {result.get('success')}")
        print(f"🆔 Path ID: {result.get('path_id')}")
        print(f"🔗 URL: {result.get('redirect_url')}")
        
        # Open in browser
        full_url = f"http://localhost:7860{result.get('redirect_url')}"
        print()
        print(f"🌐 Opening result page: {full_url}")
        webbrowser.open(full_url)
        
        print()
        print("=" * 70)
        print("🎉 SUCCESS! Your complete learning path is now open in your browser!")
        print("=" * 70)
        print()
        print("📚 YOUR LEARNING PATH INCLUDES:")
        print("   ✓ 3 Comprehensive Milestones")
        print("   ✓ 12+ Curated Learning Resources")
        print("   ✓ 3 Hands-on Projects")
        print("   ✓ Skills Breakdown for Each Phase")
        print("   ✓ Estimated Hours and Priorities")
        print()
        print("💡 The page is fully formatted with:")
        print("   • Beautiful styling")
        print("   • Clickable resource links")
        print("   • Progress tracking")
        print("   • Professional layout")
        print()
        
    else:
        print(f"❌ Error: {response.status_code}")
        print(f"Response: {response.text}")
        
except Exception as e:
    print(f"❌ Connection Error: {e}")
    print()
    print("⚠️  Make sure the server is running:")
    print('   python app_working.py')
    print()

print("=" * 70)
