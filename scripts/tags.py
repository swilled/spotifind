import os, json
from dotenv import load_dotenv
import requests
import pandas as pd
import time

load_dotenv()

API_KEY = os.environ['API_KEY']

# load saved results (or start empty)
cache = json.load(open("../cache.json")) if os.path.exists("../cache.json") else {}

def get_tags(artist):
    if artist in cache:          # already looked up? use it
        return cache[artist]

    tags = []
    response = requests.get(f'http://ws.audioscrobbler.com/2.0/', params={
        "method": "artist.gettoptags",
        "artist": artist,
        "api_key": API_KEY,
        "format": "json"
    })
    junk = {"female vocalists", "seen live", "american", "british", "favorites"}
    data = response.json()
    if "error" in data:
        return []
    for dictionary in data['toptags']['tag']:
        if dictionary['count'] >= 20 and dictionary['name'].lower() not in junk:
            tags.append(dictionary['name'].lower())

    cache[artist] = tags         # remember it
    return tags


df = pd.read_csv("../cleaned_dataset.csv")
artists = df["Artist"].dropna().unique()
print(len(artists), "artists")

for i, a in enumerate(artists):
    if a not in cache:
        get_tags(a)
        time.sleep(0.25)
    if i % 100 == 0:
        json.dump(cache, open("../cache.json", "w"))
        print(i, "done")

json.dump(cache, open("../cache.json", "w"))

