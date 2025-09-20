import praw, requests
from time import sleep

whitelist = ["musthave1", "musthave2"] #must have both words
blacklist = ["mustnothave1", "musthave2"]
whitelist_loose = ["canhave1", "canhave2"] #can have either word
def filter(text):
    for word in whitelist:
        if word not in text.lower():
            return False
    for word in blacklist:
        if word in text.lower():
            return False
    for word in whitelist_loose:
        if word in text.lower():
            return True
    return False

client = praw.Reddit(client_id="",         # your client id
                               client_secret="",      # your client secret
                               user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/100.0.4896.60 Safari/537.36")
borrow = client.subreddit("") #subreddit name

titles, bodies, urls = [], [], []

while 1:
    for post in borrow.new():
        with open("sent.txt", "r") as sentfile:
            if post.url in sentfile.read():
                break
        if filter(post.title):
            with open("sent.txt", "a") as sentfile:
                sentfile.write(post.url+"\n")
            titles.append(post.title)
            bodies.append(post.selftext)
            urls.append(post.url)
    titles = titles[::-1]
    bodies = bodies[::-1]
    urls = urls[::-1]
    for i in range(0, len(titles)):
        requests.post("https://discord.com/APIKEY", data={"content": "```"+titles[i]+"```"+"\n"+bodies[i]+"\n\n"+urls[i]})
    titles, bodies, urls = [], [], []
    sleep(300)