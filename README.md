# Reddit Scraper

This script scrapes a subreddit for new posts and sends a notification.

## Setup

1.  **Create a `config.py` file:**

    Copy the `config.py.example` file to `config.py`:

    ```bash
    cp config.py.example config.py
    ```

2.  **Get your Reddit API keys:**

    *   Go to [https://www.reddit.com/prefs/apps](https://www.reddit.com/prefs/apps).
    *   Click "are you a developer? create an app...".
    *   Fill out the form:
        *   **name:** A name for your app (e.g., "My Reddit Scraper").
        *   **type:** Select "script".
        *   **description:** A brief description of your app.
        *   **about url:** You can leave this blank.
        *   **redirect uri:** Use `http://localhost:8080`.
    *   Click "create app".
    *   You will now see your client ID and client secret.

3.  **Fill in your `config.py` file:**

    Open `config.py` and fill in the following values with your Reddit API credentials:

    *   `REDDIT_CLIENT_ID`: Your client ID (the string of characters under "personal use script").
    *   `REDDIT_CLIENT_SECRET`: Your client secret.
    *   `REDDIT_USER_AGENT`: A user agent string (e.g., "My Reddit Scraper v1.0").
    *   `REDDIT_USERNAME`: Your Reddit username.
    *   `REDDIT_PASSWORD`: Your Reddit password.

## Usage

```bash
python sub.py
```
