#!/bin/bash

# Shell script to migrate subscribed subreddits from an old Reddit account to a new one.

echo "Reddit Subreddit Migration Tool"
echo "==============================="

# --- Get Old Account Credentials ---
read -p "Enter your OLD Reddit username: " old_username
read -s -p "Enter your OLD Reddit password: " old_password
echo

# --- Fetch Subreddits from Old Account ---
echo "\nFetching subreddits from '$old_username'. This may take a moment..."
python3 get_subreddits.py --username "$old_username" --password "$old_password"

# Check if the subreddit file was created and is not empty
if [ ! -s subreddits.txt ]; then
    echo "Could not fetch subreddits. The subreddits.txt file is empty or was not created."
    echo "Please check the credentials for '$old_username' and your API settings in config.py."
    exit 1
fi

# --- Confirmation Step ---
echo "\nFetched the following subreddits:"
echo "----------------------------------"
cat subreddits.txt
echo "----------------------------------"
read -p "Do you want to subscribe to these subreddits with your new account? (y/n): " confirm

if [[ "$confirm" != "y" && "$confirm" != "Y" ]]; then
    echo "Migration cancelled by user."
    rm subreddits.txt
    exit 0
fi

# --- Get New Account Credentials ---
echo "\nEnter credentials for the NEW account."
read -p "Enter your NEW Reddit username: " new_username
read -s -p "Enter your NEW Reddit password: " new_password
echo

# --- Join Subreddits with New Account ---
echo "\nSubscribing '$new_username' to the subreddits..."
python3 join_subreddits.py --username "$new_username" --password "$new_password"

# --- Cleanup ---
echo "\nCleaning up temporary files..."
rm subreddits.txt

echo "\nMigration process complete!"
