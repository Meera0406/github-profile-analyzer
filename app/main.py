from app.github_service import get_github_profile


def main():
    username = input("Enter GitHub username: ").strip()

    if not username:
        print("GitHub username cannot be empty.")
        return

    get_github_profile(username)


if __name__ == "__main__":
    main()