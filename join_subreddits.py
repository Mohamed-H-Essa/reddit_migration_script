import praw
import prawcore
import argparse
import time
import config

def subscribe_to_subreddits(reddit, sub_list):
    """Subscribe to a list of subreddits"""
    successful = []
    failed = []
    
    print(f"\nStarting batch subscription for {reddit.user.me()}...")
    for sub_name in sub_list:
        try:
            subreddit = reddit.subreddit(sub_name)
            subreddit.subscribe()
            print(f"✓ Subscribed to r/{sub_name}")
            successful.append(sub_name)
            time.sleep(1)  # Rate limiting to be nice to Reddit's API
        except Exception as e:
            print(f"✗ Failed to subscribe to r/{sub_name}: {str(e)}")
            failed.append(sub_name)
    
    # Summary
    print("\n" + "="*50)
    print(f"Successfully subscribed to {len(successful)}/{len(sub_list)} subreddits")
    if failed:
        print(f"\nFailed subscriptions: {', '.join(failed)}")
    
    return successful, failed

def read_subreddits_from_file(filename="subreddits.txt"):
    """Reads a list of subreddits from a text file."""
    with open(filename, "r") as f:
        return [line.strip() for line in f.readlines()]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Subscribe to all subreddits from a text file.")
    parser.add_argument("--username", required=True, help="Reddit username for the account to join subreddits.")
    parser.add_argument("--password", required=True, help="Reddit password for the account.")
    parser.add_argument("--file", default="subreddits.txt", help="The file with the list of subreddits.")
    args = parser.parse_args()

    user_agent = f"migrate_script/0.1 by /u/{args.username}"

    print(f"Authenticating as {args.username}...")
    reddit = praw.Reddit(
        client_id=config.REDDIT_CLIENT_ID,
        client_secret=config.REDDIT_CLIENT_SECRET,
        user_agent=user_agent,
        username=args.username,
        password=args.password
    )

    try:
        print(f"Reading subreddits from {args.file}...")
        subreddits_to_join = read_subreddits_from_file(args.file)
        
        if subreddits_to_join:
            subscribe_to_subreddits(reddit, subreddits_to_join)
        else:
            print("No subreddits found in the file.")
    except prawcore.exceptions.ResponseException as e:
        if e.response.status_code == 401:
            print("\nAuthentication Failed: Received a 401 Unauthorized error for the new account.")
            print("Please double-check the username and password for the new account.")
        else:
            print(f"\nAn API error occurred: {e}")

    print("\nDone!")
