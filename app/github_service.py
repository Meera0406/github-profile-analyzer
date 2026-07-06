import requests


def get_github_profile(username):
    url = f"https://api.github.com/users/{username}"
    try:
        response = requests.get(url, timeout=10)
    except requests.exceptions.RequestException as e:
        print(f"Network Error: {e}")
        return
    if response.status_code != 200:
        print("GitHub user not found.")
        return
    data = response.json()
    name = data.get("name", "Not Available")
    login = data.get("login", "Not Available")
    followers = data.get("followers", "Not Available")
    following = data.get("following", "Not Available")
    public_repos = data.get("public_repos", "Not Available")
    location = data.get("location", "Not Available")
    company = data.get("company", "Not Available")
    bio = data.get("bio", "Not Available")
    created_at = data.get("created_at", "Not Available")
    print("\n" + "=" * 40)
    print("      GitHub Profile Report")
    print("=" * 40)
    print(f"Name           : {name}")
    print(f"Username       : {login}")
    print(f"Followers      : {followers}")
    print(f"Following      : {following}")
    print(f"Public Repos   : {public_repos}")
    print(f"Location       : {location}")
    print(f"Company        : {company}")
    print(f"Bio            : {bio}")
    print(f"Created At     : {created_at}")