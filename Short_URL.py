import random
import string

dict1={} 
dict2={}  
url=input("Enter URL: ")

def ShortURL(url):
    char=string.ascii_letters + string.digits
    randomtxt=""

    for i in range(1, 9):
        randomtxt=randomtxt+random.choice(char)

    short_url="https://tinyurl.com/"+randomtxt

    if url not in dict1:
        dict1[url]=short_url
        dict2[short_url]=url

    return dict1[url]

print("Short URL:", ShortURL(url))
