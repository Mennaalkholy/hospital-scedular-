"""
Test script for the Hospital Scheduler API
Run this after starting the API to verify endpoints work
"""

import requests
import json
import sys

API_BASE_URL = "http://localhost:8000"

def test_health():
    """Test the /healthz endpoint"""
    print("Testing /healthz endpoint...")
    try:
        response = requests.get(f"{API_BASE_URL}/healthz", timeout=5)
        print(f"  Status Code: {response.status_code}")
        print(f"  Response: {json.dumps(response.json(), indent=2)}")
        
        if response.status_code == 200:
            data = response.json()
            if data.get("model_loaded"):
                print("  ✅ Health check passed - Model is loaded")
                return True
            else:
                print("  ⚠️  Health check passed but model is not loaded")
                return False
        else:
            print(f"  ❌ Health check failed with status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("  ❌ Cannot connect to API. Is it running?")
        return False
    except Exception as e:
        print(f"  ❌ Error: {str(e)}")
        return False

def test_predict():
    """Test the /predict endpoint"""
    print("\nTesting /predict endpoint...")
    
    test_cases = [
        {
            "name": "Basic prediction (weekday, hour only)",
            "data": {
                "weekday": 0,
                "entry_hour": 9
            }
        },
        {
            "name": "Full prediction with all fields",
            "data": {
                "weekday": 1,
                "entry_hour": 14,
                "financialclass": "Insurance A",
                "doctortype": "Cardiologist"
            }
        },
        {
            "name": "Invalid weekday (should fail)",
            "data": {
                "weekday": 10,  # Invalid
                "entry_hour": 9
            },
            "should_fail": True
        }
    ]
    
    for test_case in test_cases:
        print(f"\n  Test: {test_case['name']}")
        try:
            response = requests.post(
                f"{API_BASE_URL}/predict",
                json=test_case['data'],
                timeout=5
            )
            print(f"    Status Code: {response.status_code}")
            
            if response.status_code == 200:
                result = response.json()
                print(f"    ✅ Prediction successful:")
                print(f"       Predicted waiting time: {result['predicted_waiting_time_minutes']:.2f} minutes")
                print(f"       Model used: {result['model_used']}")
            elif response.status_code == 400:
                print(f"    ✅ Validation error (expected): {response.json().get('detail', 'Unknown error')}")
            elif response.status_code == 503:
                print(f"    ⚠️  Model not loaded: {response.json().get('detail', 'Unknown error')}")
            else:
                print(f"    ❌ Unexpected status: {response.status_code}")
                print(f"       Response: {response.text}")
        except requests.exceptions.ConnectionError:
            print("    ❌ Cannot connect to API")
            return False
        except Exception as e:
            print(f"    ❌ Error: {str(e)}")
            return False
    
    return True

def test_root():
    """Test the root endpoint"""
    print("\nTesting / endpoint...")
    try:
        response = requests.get(f"{API_BASE_URL}/", timeout=5)
        print(f"  Status Code: {response.status_code}")
        print(f"  Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        print(f"  ❌ Error: {str(e)}")
        return False

def main():
    """Run all tests"""
    print("=" * 60)
    print("Hospital Scheduler API Test Suite")
    print("=" * 60)
    
    # Test root endpoint
    root_ok = test_root()
    
    # Test health endpoint
    health_ok = test_health()
    
    # Test predict endpoint (only if model is loaded)
    if health_ok:
        predict_ok = test_predict()
    else:
        print("\n⚠️  Skipping prediction tests - model not loaded")
        print("   Please train the model first using:")
        print("   python train_and_save_model.py <data_file>")
        predict_ok = False
    
    # Summary
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    print(f"Root endpoint:      {'✅ PASS' if root_ok else '❌ FAIL'}")
    print(f"Health endpoint:    {'✅ PASS' if health_ok else '❌ FAIL'}")
    print(f"Predict endpoint:    {'✅ PASS' if predict_ok else '❌ FAIL'}")
    
    if root_ok and health_ok and predict_ok:
        print("\n🎉 All tests passed!")
        return 0
    else:
        print("\n⚠️  Some tests failed. Please check the output above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())

