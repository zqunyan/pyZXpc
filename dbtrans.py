from tinydb import TinyDB, Query
import pyperclip

db = TinyDB('assets.json')
Asset = Query()

data = db.all()
# print(data)

result = ''
for item in data:
    details = []
    details.append(str(item['zxId']))
    details.append(item['assetId'])
    details.append(item['assetName'])
    details.append(item['specification'])
    details.append(item['unit'])
    details.append(item['user'])
    details.append(item['location'])
    details.append(item['remark'])
    s = '\t'.join(details)
    print(s)
    result += s + '\n'

pyperclip.copy(result)
