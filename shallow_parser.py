import functools
import json
from pattern import text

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

def patch_pattern():
    original_read = text._read
    @functools.wraps(original_read)
    def patched_read(*args, **kwargs):
        try:
            for r in original_read(*args, **kwargs):
                yield r
        except RuntimeError:
            pass
    text._read = patched_read

patch_pattern()
from pattern.en import parsetree

def write_counter_json(counter_obj,file_name):
    json_obj = {str(k):v for k, v in counter_obj.getInstanceCounter().items()}
    json_obj = dict(sorted(json_obj.items(), key=lambda item: item[1],reverse=True))
    with open(f'{file_name}.json','w') as jsonfile:
        json.dump(json_obj,jsonfile,indent=4)
        print(f'Tokens written to {file_name}.json')

with open('TokenList.json','r') as jsonfile:
    jsonData = json.load(jsonfile)
sentences = '. '.join(jsonData["sentences"])
tree = parsetree(sentences)
chunk_set = [s.chunks for s in tree]

chunk_set_nosent = []
for sent in chunk_set:
    for c in sent:
        chunk_set_nosent.append(c)
print(len(chunk_set_nosent))
print(chunk_set_nosent[:20])
chunk_counter = InstanceCounter()
chunk_POS_counter = InstanceCounter()
for c in chunk_set_nosent:
    chunk_counter.addVal(f'({str(c.type)}->{str(c)}')
    chunk_POS_counter.addVal(c.type)
#write_counter_json(chunk_POS_counter,'Chunk_POS_Counter_Dict')
#write_counter_json(chunk_counter,'Chunk_Counter_Dict')
for sent_tree in tree:
    break
    for chunk in sent_tree.chunks:
        print(f'{chunk.type} --> {[(word.string,word.type) for word in chunk.words]}')


