import praw
import time
import config

# Reddit API credentials
# Get these from: https://www.reddit.com/prefs/apps
reddit = praw.Reddit(
    client_id=config.CLIENT_ID,
    client_secret=config.CLIENT_SECRET,
    user_agent=config.USER_AGENT,
    username=config.USERNAME,
    password=config.PASSWORD
)

# Subreddits to subscribe to
subreddits = [
    # Psychology
    'psychology',
    'AskPsychology',
    
    # AI/ML/Models
    'MachineLearning',
    'LocalLLaMA',
    'artificial',
    'MLOps',
    
    # Flutter
    'FlutterDev',
    
    # Homelab/K8s/Cloud
    'homelab',
    'selfhosted',
    'kubernetes',
    'devops',
    
    # Backend/TypeScript/Dev
    'backend',
    'typescript',
    'webdev',
    'ExperiencedDevs',
    
    # Career/Motivation
    'cscareerquestions',
    'getdisciplined'
]

def subscribe_to_subreddits(sub_list):
    """Subscribe to a list of subreddits"""
    successful = []
    failed = []
    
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

if __name__ == "__main__":
    print("Starting batch subscription...\n")
    subscribe_to_subreddits(subreddits)
    print("\nDone!")
