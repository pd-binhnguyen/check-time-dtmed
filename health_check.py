#!/usr/bin/env python3
import os
import sys
from datetime import datetime
import time
from anthropic import Anthropic

def health_check():
    """Verify Anthropic API is reachable with a minimal ping request."""
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        timestamp = datetime.now().isoformat()
        print(f"[{timestamp}] Health check: FAILED - No API key found")
        sys.exit(1)

    client = Anthropic(api_key=api_key)
    timestamp = datetime.now().isoformat()
    start_time = time.time()

    try:
        response = client.messages.create(
            model="claude-opus-4-7",
            max_tokens=10,
            messages=[
                {"role": "user", "content": "ping"}
            ]
        )
        response_time = time.time() - start_time
        print(f"[{timestamp}] Health check: OK (response time: {response_time:.2f}s)")
        sys.exit(0)
    except Exception as e:
        response_time = time.time() - start_time
        print(f"[{timestamp}] Health check: FAILED - {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    health_check()
