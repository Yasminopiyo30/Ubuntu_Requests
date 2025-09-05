# image_fetcher.py
# Ubuntu-Inspired Image Fetcher
# "I am because we are" – A person is a person through other persons.

import os
import requests
from urllib.parse import urlparse

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Get URL from user
    url = input("Please enter the image URL: ").strip()
    
    try:
        # Create directory if it doesn't exist
        os.makedirs("Fetched_Images", exist_ok=True)
        
        # Fetch the image with timeout and streaming
        print("Fetching image...")
        response = requests.get(url, timeout=10, stream=True)
        response.raise_for_status()  # Raise exception for bad status codes
        
        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        # Fallback if no valid filename
        if not filename or '.' not in filename:
            filename = "downloaded_image.jpg"
            print("⚠️ Filename not found in URL. Using default name.")
        
        # Define save path
        filepath = os.path.join("Fetched_Images", filename)
        
        # Save image in binary mode
        with open(filepath, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        
        # Success messages (match example output)
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.")
        
    except requests.exceptions.HTTPError as e:
        print(f"✗ HTTP error: {e}")
        print("This might mean the image doesn't exist or access is denied.")
    except requests.exceptions.ConnectionError:
        print("✗ Connection error: Failed to reach the server. Check your internet connection.")
    except requests.exceptions.Timeout:
        print("✗ Timeout error: The request took too long.")
    except requests.exceptions.RequestException as e:
        print(f"✗ Request error: {e}")
    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()