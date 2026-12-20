from datetime import datetime
import os
import requests


def generate_log(data):
    # Validate input
    if not isinstance(data, list):
        raise ValueError("Data must be a list")

    # Generate filename using today's date
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # Write log entries to the file
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # Print confirmation
    print(f"Log written to {filename}")

    return filename


def fetch_data():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1",
        timeout=10
    )

    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    post = fetch_data()

    log_data = [
        f"Fetched Post ID: {post['id']}",
        f"Fetched Post Title: {post['title']}"
    ]

    generate_log(log_data)

    print("API data fetched successfully.")