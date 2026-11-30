#!/usr/bin/env python3
# 채널 RSS(최근 15개)에서 recipes.json에 아직 없는 Shorts와 설명란 레시피를 출력한다.
# 출력된 레시피를 recipes.json의 "shorts"에 옮기고, 레시피가 없는 영상은 "checked"에 id를 넣는다.
# usage: python3 bar/tools/new_shorts.py
import json
import pathlib
import urllib.request
import xml.etree.ElementTree as ET

BAR = pathlib.Path(__file__).resolve().parent.parent
NS = {'a': 'http://www.w3.org/2005/Atom', 'm': 'http://search.yahoo.com/mrss/',
      'yt': 'http://www.youtube.com/xml/schemas/2015'}

book = json.loads((BAR / 'recipes.json').read_text())
known = set(book['checked']) | {r['video'] for r in book['classics'] + book['shorts'] if 'video' in r}
feed = f'https://www.youtube.com/feeds/videos.xml?channel_id={book["source"]["channelId"]}'
root = ET.fromstring(urllib.request.urlopen(feed, timeout=30).read())

new = 0
for e in root.findall('a:entry', NS):
    vid = e.find('yt:videoId', NS).text
    if vid in known:
        continue
    new += 1
    print(f'== {vid}  {e.find("a:published", NS).text[:10]}  {e.find("a:title", NS).text}')
    print(f'   https://www.youtube.com/shorts/{vid}')
    print((e.find('m:group/m:description', NS).text or '(no description)').strip(), '\n')
print(f'{new} new Shorts' if new else 'Up to date: every Short in the feed is in recipes.json.')
