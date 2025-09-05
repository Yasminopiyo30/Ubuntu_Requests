import os
import requests
from urllib.parse import urlparse
import sys

def main():
    print(" Welcome to the Ubuntu Image Fetcher!")
    print("Let’s connect with the global community and share beauty.")
    print("—" * 50)

    # Step 1: Prompt user for image URL
    url = input(" Please enter the URL of an image: ").strip()

    if not url:
        print(" No URL entered. Please try again.")
        sys.exit(1)

    # Make sure the URL starts with http:// or https://
    if not url.lower().startswith(('http://', 'https://')):
        print(" Invalid URL. Please include http:// or https://")
        sys.exit(1)

    # Step 2: Create directory 'Fetched_Images'
    directory = "Fetched_Images"
    try:
        os.makedirs(directory, exist_ok=True)
        print(f" Directory '{directory}' is ready.")
    except Exception as e:
        print(f" Could not create directory: {e}")
        sys.exit(1)

    # Step 3: Fetch the image
    try:
        print(" Fetching image...")
        response = requests.get(url, stream=True)
        response.raise_for_status()  # Raises an HTTPError for bad responses (4xx or 5xx)
    except requests.exceptions.HTTPError as e:
        print(f" HTTP Error: {e}")
        print("This might mean the image doesn't exist or access is denied.")
        sys.exit(1)
    except requests.exceptions.ConnectionError:
        print(" Connection Error: Could not reach the server. Check your internet connection.")
        sys.exit(1)
    except requests.exceptions.Timeout:
        print(" Timeout Error: The request took too long.")
        sys.exit(1)
    except requests.exceptions.RequestException as e:
        print(f" An error occurred while fetching the image: {e}")
        sys.exit(1)

    # Step 4: Extract filename from URL
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)

    # Fallback if no filename in URL (e.g., ends with / or ?id=123)
    if not filename or '.' not in filename:
        filename = "image_download.jpg"
        print(" Filename not found in URL. Using default name: image_download.jpg")

    # Ensure filename is saved in the Fetched_Images folder
    filepath = os.path.join(directory, filename)

    # Step 5: Save image in binary mode
    try:
        with open(filepath, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)
        print(f" Image successfully saved as '{filepath}'")
    except Exception as e:
        print(f" Failed to save image: {e}")
        sys.exit(1)

    print(" Thank you for sharing and connecting. Ubuntu!")


if __name__ == "__main__":
    main()