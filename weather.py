#!/usr/bin/env python3
import sys
import subprocess
import urllib.request
import urllib.error

def get_weather(location=""):
    """Get weather for a location using wttr.in"""
    if location:
        url = f"http://wttr.in/{location}?format=3"
    else:
        url = "http://wttr.in?format=3"
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            return response.read().decode('utf-8').strip()
    except Exception as e:
        # Fallback to curl if available
        try:
            cmd = ["curl", "-s", f"http://wttr.in/{location}?format=3"] if location else ["curl", "-s", "http://wttr.in?format=3"]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
            if result.returncode == 0:
                return result.stdout.strip()
            else:
                return f"Error fetching weather: {e}"
        except Exception as e2:
            return f"Error fetching weather: {e} and fallback failed: {e2}"

def main():
    location = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else ""
    print(get_weather(location))

if __name__ == '__main__':
    main()