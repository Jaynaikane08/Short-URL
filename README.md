# URL Shortener (Python)

A simple Python-based URL Shortener that converts long URLs into short URLs using random characters.
This project uses in-memory dictionaries to store and retrieve URLs.

## Features
- Generate a short URL from a long URL
- Store URL mappings in memory
- Simple and beginner-friendly logic
- Easily extendable to database or API

## Technologies Used
- Python 3
- random module
- string module

## Project Structure
url_shortener.py
README.md

## How It Works
1. User enters a long URL
2. Program generates a random 8-character string
3. Short URL is created using the random string
4. Original and short URLs are stored in dictionaries

## Code Example
```python
import random
import string

dict1 = {}   # original_url -> short_url
dict2 = {}   # short_url -> original_url

url = input("Enter URL: ")

def ShortURL(url):
    char = string.ascii_letters + string.digits
    randomtxt = ""

    for i in range(1, 9):
        randomtxt = randomtxt + random.choice(char)

    short_url = "https://tinyurl.com/" + randomtxt

    if url not in dict1:
        dict1[url] = short_url
        dict2[short_url] = url

    return dict1[url]

print("Short URL:", ShortURL(url))
```

## How to Run
1. Clone the repository
git clone https://github.com/your-username/url-shortener.git

2. Navigate to the project folder
cd url-shortener

3. Run the script
python url_shortener.py

## Sample Output
Enter URL: https://google.com
Short URL: https://tinyurl.com/aB3dE9Xq

## Limitations
- Data is not persistent
- No collision handling
- No database or API support

## Future Improvements
- Add database support
- Handle duplicate short URLs
- Convert to Flask REST API
- Add URL expiry feature

## Author
Jayendrasingh Naikane
