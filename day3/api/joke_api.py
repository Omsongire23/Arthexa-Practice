import urllib.request
import urllib.error
import json

url = "https://v2.jokeapi.dev/joke/Programming?type=twopart&safe-mode"

try:
    with urllib.request.urlopen(url, timeout=10) as response:

        print("HTTP Status:", response.status)

        data = json.loads(response.read())

        if data.get("error"):
            print("API Error:", data.get("message"))
        else:
            print("Category:", data["category"])
            print("Question:", data["setup"])
            print("Answer:", data["delivery"])

except urllib.error.HTTPError as error:
    print("HTTP Error:", error.code)
    print("Reason:", error.reason)

except urllib.error.URLError as error:
    print("Connection Error:", error.reason)

except TimeoutError:
    print("Request timed out")

except json.JSONDecodeError:
    print("Invalid JSON response")
