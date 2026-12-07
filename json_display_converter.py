import json
class InstanceCounter:
    def __init__(self):
        self.tags = []
        self.instanceCounter = {}
        self.total = 0
    def addVal(self, val):
        if val not in self.tags:
            self.tags.append(val)
            self.instanceCounter[val]= 1
        else:
            self.instanceCounter[val] += 1
        self.total += 1
    def getInstanceCounter(self):
        return self.instanceCounter
    def checkTag(self, val):
        if val in self.tags:
            return True
        return False
    def getTags(self):
        return self.tags
    def getTotal(self):
        return self.total

def write_counter_json(counter_obj,file_name):
    json_obj = {str(k):v for k, v in counter_obj.getInstanceCounter().items()}
    json_obj = dict(sorted(json_obj.items(), key=lambda item: item[1],reverse=True))
    with open(f'\JSON_Display\{file_name}.json','w') as jsonfile:
        json.dump(json_obj,jsonfile,indent=4)
        print(f'Tokens written to {file_name}.json')
with open('Chunk_Counter_Dict.json','r') as jsonfile:
    jsonData = json.load(jsonfile)

print(len(jsonData))
'''
noun_total = 0
compl_total = 0
for n,f in jsonData.items():
    if len(n.split()) > 1 and n != "Almighty Lord God Father Savior": 
        noun_total += 1
        compl_total += f * (len(n.split()) - 1)
print(f'noun total: {noun_total}\ninstance total: {compl_total}')
'''
'''
word_counter = InstanceCounter()
for word in jsonData["wordTokens_nonsent"]:
    word_counter.addVal(word)
counter = 0
for w, f in word_counter.getInstanceCounter().items():
    if f > 1:
        counter +=1
print([(w,f) for w,f in word_counter.getInstanceCounter().items() if f > 100])
print(len(word_counter.getTags()))
'''
'''
json_obj_temp = {}
for gram in jsonData:
    re = 0
    inst = 0
    print(gram)
    for k,v in jsonData[gram].items():
        if v > 2:
            re += v
        inst += 1
    json_obj_temp[gram] = re/inst
print(json_obj_temp)


json_obj = [{'label':str(key), 'Occurrence': v } for key,v in jsonData.items()]
with open(f'JSON_Display\Chunk_POS_Counter_Dict.json','w') as jsonfile:
        json.dump(json_obj,jsonfile,indent=4)
        print(f'Tokens written to Grams_Dict_Master.json')
print(json_obj)
'''