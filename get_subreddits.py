import praw
import prawcore
import argparse
import config

def get_all_subreddits(reddit):
    """Fetches all subreddits a user is subscribed to."""
    return list(reddit.user.subreddits(limit=None))

def save_subreddits_to_file(subreddits, filename="subreddits.txt"):
    """Saves a list of subreddits to a text file."""
    count = 0
    with open(filename, "w") as f:
        for sub in subreddits:
            f.write(f"{sub.display_name}\n")
            count += 1
    print(f"Saved {count} subreddits to {filename}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Get all subreddits from a Reddit account and save them to a file.")
    parser.add_argument("--username", help="Reddit username for the account to get subreddits from.")
    parser.add_argument("--password", help="Reddit password for the account.")
    parser.add_argument("--file", default="subreddits.txt", help="The file to store the list of subreddits.")
    args = parser.parse_args()

    user_agent = f"migrate_script/0.1 by /u/{args.username}"

    if args.username and args.password:
        print(f"Authenticating as {args.username}...")
        reddit = praw.Reddit(
            client_id=config.REDDIT_CLIENT_ID,
            client_secret=config.REDDIT_CLIENT_SECRET,
            user_agent=user_agent,
            username=args.username,
            password=args.password
        )
    else:
        print("Authenticating using credentials from config.py...")
        reddit = praw.Reddit(
            client_id=config.REDDIT_CLIENT_ID,
            client_secret=config.REDDIT_CLIENT_SECRET,
            user_agent=config.REDDIT_USER_AGENT,
            username=config.REDDIT_USERNAME,
            password=config.REDDIT_PASSWORD
        )

    try:
        print("Fetching subscribed subreddits...")
        subscribed_subreddits = get_all_subreddits(reddit)
        if subscribed_subreddits:
            save_subreddits_to_file(subscribed_subreddits, args.file)
        else:
            print("No subreddits found or failed to fetch.")
    except prawcore.exceptions.ResponseException as e:
        if e.response.status_code == 401:
            print("\nAuthentication Failed: Received a 401 Unauthorized error.")
            print("This is likely due to one of the following:")
            print("1. Incorrect username or password.")
            print("2. Invalid API credentials in your 'config.py' file (client_id or client_secret).")
            print("\nPlease double-check the credentials you entered and ensure your 'config.py' is set up correctly.")
        else:
            print(f"\nAn API error occurred: {e}")

    print("\nDone!")
