import json, sys
p = json.load(open('posts.json'))
CH = {'tt': '6b11ed168541f09ecb37f19a', 'ig': '6b104ce58541f09ecb1f3701', 'pin': '6b104d068541f09ecb1f383b'}
def args(x):
    a = dict(channelId=CH[x['ch']], schedulingType='automatic', mode='customScheduled', dueAt=x['due'], text=x['text'])
    a['assets'] = [{'image': {'url': u, 'metadata': {'altText': f"SUPERZ. {x['name']} – papírkollázs illatjegyekkel"}}} for u in x['files']]
    if x['ch'] == 'tt': a['metadata'] = {'tiktok': {'title': x['title']}}
    elif x['ch'] == 'ig': a['metadata'] = {'instagram': {'type': 'post', 'shouldShareToFeed': True, 'isAiGenerated': False}}
    else: a['metadata'] = {'pinterest': {'boardServiceId': '245798160852126701', 'title': x['pin_title'], 'url': x['url']}}
    return a
dates = sys.argv[1:]
for x in p:
    if x['date'] in dates: print(json.dumps(args(x), ensure_ascii=False))
