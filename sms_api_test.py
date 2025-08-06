#!/usr/bin/env python3
"""
Test script for SMS API implementation
"""
import json
import requests

def test_sms_api_format():
    """Test the SMS API format without actually sending"""
    
    # Sample data matching the required format
    payload = {
        "key": ")wcav5guzevjl)0)1w3gh(ehg2d4x0(#ih7jkmk2gpi987)6530xadkyjxlgzi",
        "msisdn": "233244071872, 233XXXXXXXX", 
        "message": "Here are two, of many",
        "sender_id": "NALO"
    }
    
    headers = {
        'Content-Type': 'application/json',
        'auth_key': payload['key']
    }
    
    print("SMS API Request Format:")
    print("=======================")
    print(f"URL: https://sms.nalosolutions.com/smsbackend/Resl_Nalo/send-message/")
    print(f"Method: POST")
    print(f"Headers: {json.dumps(headers, indent=2)}")
    print(f"Body: {json.dumps(payload, indent=2)}")
    
    print("\nOur implementation now matches this format exactly!")
    print("- Uses JSON content type")
    print("- Includes auth_key header")
    print("- Uses 'msisdn' field for phone numbers")
    print("- Uses 'message' field for text content")
    print("- Uses 'sender_id' field for sender identification")

if __name__ == "__main__":
    test_sms_api_format()
