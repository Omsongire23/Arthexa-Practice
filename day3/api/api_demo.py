import urllib.request
import urllib.error
import json


def fetch_user(username):
    url = f"https://api.github.com/users/octocat"

    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            data = json.loads(response.read())

            print("HTTP Status:", response.status)
            print("Username:", data["login"])
            print("Public Repositories:", data["public_repos"])
            print("Account Created:", data["created_at"])

    except urllib.error.HTTPError as error:
        print("HTTP Error:", error.code)
        print("Reason:", error.reason)

    except urllib.error.URLError as error:
        print("Connection Error:", error.reason)

    except TimeoutError:
        print("Request timed out")


print("--- Valid User ---")
fetch_user("octocat")

print("\n--- Invalid User ---")
fetch_user("this-user-should-not-exist-12345")
