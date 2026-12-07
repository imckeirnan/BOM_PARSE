import nltk, os
from nltk.corpus import wordnet as wn
import re, string, pprint
from nltk.tag import UnigramTagger, BigramTagger,TrigramTagger, RegexpTagger
from bom_tagger import cust_tagger
from nltk.wsd import lesk
import json
import math

#Open File from targetPath
targetPath = 'Book_of_Mormon_(1830) TRIMMED.txt'
targetFile = open(targetPath, "r", encoding="utf-8")
#print(targetFile.read(100))

lines = targetFile.readlines()
print(f'lines #:{len(lines)}')
step = 500
start = 0
end = start + step #(step)
lines = lines[start:]
def write_grams_json():
    bi_gramc = {str(k):v for k, v in bi_gram.getInstanceCounter().items()}
    tri_gramc = {str(k):v for k, v in tri_gram.getInstanceCounter().items()}
    quad_gramc = {str(k):v for k, v in quad_gram.getInstanceCounter().items()}
    quin_gramc = {str(k):v for k, v in quin_gram.getInstanceCounter().items()}
    sex_gramc = {str(k):v for k, v in sex_gram.getInstanceCounter().items()}
    sept_gramc = {str(k):v for k, v in sept_gram.getInstanceCounter().items()}
    oct_gramc = {str(k) : v for k, v in oct_gram.getInstanceCounter().items()}
    print(type(oct_gramc))
    with open(f'Grams_Dict{int((end/step))-1}.json','w') as jsonfile:
        grams_json_obj = {
        "bi_gram": bi_gramc,
        "tri_gram": tri_gramc,
        "quad_gram": quad_gramc,
        "quin_gram": quin_gramc,
        "sex_gram": sex_gramc,
        "sept_gram": sept_gramc,
        "oct_gram": oct_gramc
        }
        json.dump(grams_json_obj,jsonfile,indent=4)
        print('Tokens written to Grams_Dict.json')
def write_counter_json(counter_obj,file_name):
    json_obj = {str(k):v for k, v in counter_obj.getInstanceCounter().items()}
    json_obj = dict(sorted(json_obj.items(), key=lambda item: item[1],reverse=True))
    with open(f'{file_name}.json','w') as jsonfile:
        json.dump(json_obj,jsonfile,indent=4)
        print(f'Tokens written to {file_name}.json')
###print ('\n---------\n')
PropNouns = ['Nephi']
properNounIgnore = 'Who Mine Whither Though Kings Now That Chief If They He In Even And Behold I Ship Book O This It Books King Sons Great Yea Wo Will Touch As Then Sleek Him Because Of Let Take Call My Forasmuch Say What Believest Did Fools Remove Shared Wright Hallowed Pray Verily Thus'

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
def printl(data, label=''):
    print('---------------------------------\n----- '+ str(label) + ' -----')
    try:
        if type(data[0]) is list:
            for d in data:
                print(d)
            return
    except:
        pass
    print(data)   
    print('---------------------------------')     
def wordCounter(tokens):
    counter = 0
    try:
        for sent in tokens:
            for word in sent:
                counter += 1
    except Exception as e:
        printl(e, 'Counter Exception')
    return counter

charPattern = ".|, " + string.punctuation
def checkSpecialChar(c):
    #print('type: ' + str(type(c)) +'|'+ c +'|\n') #test flag
    c = str(c)
    if c in charPattern:
        return False
    else:
        return True

def dissambWN(tagsents):
    synSet=[]
    for sent in tagsents:
        sentstr = " ".join(w[0] for w in sent)
        #print("Sentence: " + sentstr)
        for word, tag in sent:
            #print(f'word: {word} | tag {tag} --> {wn.tag2pos(tag)}')
            wnTag = wn.tag2pos(tag)
            syn = lesk(sentstr.lower(), word, wnTag)
            if wnTag is None or syn is None:
                word_syn = (word, tag)
            else:
                word_syn = (syn, tag)
            if word_syn is None:
                word_syn = (word, tag)
            #print(word_syn)
            synSet.append(word_syn)
    return synSet

def removeSpecialCharactersAfterTokenization(tokens):    
    #filteredTokens = filter(checkSpecialChar, (c for sent in tokens for c in sent)) --- working
    filteredTokens = list(list(filter(checkSpecialChar, (c for c in sent))) for sent in tokens)
    return list(filteredTokens)

def pullNewLine(line):
    if '\n' in line:
        if line[-2:-1] == '-':
            line = line[:-2] + lines[i+1]
            lines.pop(i+1)
            line = pullNewLine(line) #recursive loop over concatenated next line
        else:
            line = line[:-1]
    return line
    
#remove \n and concatenate line '-'
for i in range(len(lines)):
    try:
        line = lines[i]
    except IndexError:
        break
    except:
        print(Exception)
    lines[i] = pullNewLine(line)
print('New Line Pulled')

#parse sentence tokens and word token arr
def writeTokens(d):
    try:
        tagger = cust_tagger()
        sentences = nltk.sent_tokenize(' '.join(d))
        sentences = [s for s in sentences if 'CHAPTER' not in s] #remove Chapter Titles
        wordTokens = [nltk.word_tokenize(sentence) for sentence in sentences]
        print('Tokens Created')
        #pos_tagged_sents = [tagger.ct.tag(sen) for sen in wordTokens]
        #print('POS Tag Complete')
        filteredWordTokens = removeSpecialCharactersAfterTokenization(wordTokens) #Remove Special Characters
        print('Word Tokens Filtered (Spec. Char)')
        pos_tagged_sents = [tagger.ct.tag(sen) for sen in filteredWordTokens]
        print('POS Tag Complete')
        wordTokens_nonsent = [] #lower case list of all words 
        for s in filteredWordTokens:
            for w in s:
                wordTokens_nonsent.append(w.lower()) 
    except Exception as e: #download dependencies as needed 
        nltk.download('punkt_tab')
        print(f"\nException: {e}\n")
        sentences = nltk.sent_tokenize(' '.join(lines))
    with open('TokenList.json','w') as jsonfile:
        json_obj = {
            "sentences": sentences,
            "wordTokens": wordTokens,
            "filteredWordTokens": filteredWordTokens,
            "wordTokens_nonsent": wordTokens_nonsent,
            "pos_tagged_sents": pos_tagged_sents
        }
        json.dump(json_obj,jsonfile, indent=4)
        print('Tokens written to TokenList.json')
writeTokens(lines) ################################################ WRITE TOKENS TO JSON
with open('TokenList.json','r') as jsonfile:
    jsonData = json.load(jsonfile)
sentences = jsonData["sentences"]
wordTokens = jsonData["wordTokens"]
filteredWordTokens = jsonData["filteredWordTokens"]
wordTokens_nonsent = jsonData["wordTokens_nonsent"]
pos_tagged_sents = jsonData["pos_tagged_sents"]
print('Tokens Read from TokensList.json')
dissamb_tokens = dissambWN(pos_tagged_sents)
print('Tokens DissAmb complete')

#check Proper Nouns 
properNounCounter = InstanceCounter()
properNounMult = ['Holy Spirit','Red Sea','Almighty Lord God Father Savior', 'Most High','Holy Ghost']
for i in range(len(wordTokens)):
    s = wordTokens[i]
    for n in range(len(s)):
        flag = True
        w = s[n]
        if w in properNounCounter.getTags():
            properNounCounter.addVal(w)
        elif n == 0:
            continue
        elif w[0].isupper() and w not in properNounIgnore and s[n-1] not in [':','\'','\"', '—', ';']:
            for P in properNounMult:
                if (w in P and s[n-1] not in P):
                    properNounCounter.addVal(P)
                    flag = False
                elif s[n-1] in P:
                    flag = False
            if flag:
                properNounCounter.addVal(w)
print('proper nouns counted')
def pos_counter(tokens, pos):
    c = 0
    for sent in tokens:
        for word in sent:
            if word[1] == pos:
                c+=1
    return c
POSCount = ['MD','CC','IN']

prop_count_result = 0
temp = properNounCounter.getInstanceCounter()
for n in temp:
    prop_count_result += temp[n]

#remove proper nouns and common gramms 
common_gram_counter = InstanceCounter()
def rem_proper_nouns(word_tokens): #returns lower case list of all words with proper nouns tagged by index to counter
    non_sent_cat = []
    for sent in word_tokens:
        w = 0
        while w < len(sent):
            if properNounCounter.checkTag(sent[w]):
                non_sent_cat.append(f'p{properNounCounter.getTags().index(sent[w])}')
            elif properNounCounter.checkTag(' '.join(sent[w:w+1])):
                non_sent_cat.append(f'p{properNounCounter.getTags().index(sent[w])}')
                del word_tokens[w+1]
            elif sent[w] in 'Almighty Lord God Father Savior' and sent[w].lower() not in 'themighta':
                non_sent_cat.append(f'p{properNounCounter.getTags().index('Almighty Lord God Father Savior')}')
            else:
                non_sent_cat.append(sent[w])
            w += 1
    return non_sent_cat
def rem_common_grams(not_sent):
    #################### fix p6(God) on final run
    common_grams = ['and it shall come to pass','and it came to pass','it came to pass', 'had came to pass',
                    'came to pass','come to pass','the commandments of', 'plates of brass','p6 p6 p6', 
                    'records which were engraven upon','this manner of langage',
                    'of the things which','manner of language','if it so be that','fruit of thy loins',
                    'engraven upon', 'the house of p6','the house of', 'according to the', 'of the p6',
                    'the lamb of p6', 
                    'out of the land of','the land of','space of many days','spake unto me saying','spake unto me',
                    'all the face of the earth','twelve apostles of the lamb','children of men',
                    'of the vineyard', 'the words of','blood of the lamb','the power of the Holy Ghost',
                    'i say unto you','the people of', 'the holy ghost', 'I have spoken','The armies of the','face of the land',
                    'by the power of','the reign of the']
    temp = []
    i = 0
    found = False
    tempCounter = 0
    while i < len(not_sent):
        for g in common_grams:
            length = len(g.split(' '))
            if ' '.join(not_sent[i:i+length]).lower() == g:
                #print(' '.join(not_sent[i:i+length]).lower())
                #print(not_sent[i+1:i+length])
                common_gram_counter.addVal(g)
                temp.append(f'g{common_grams.index(g)}')
                tempCounter +=1
                del not_sent[i+1:i+length]
                found = True
                break
        
        if not found:
            #if not_sent[i] == 'pass':
                #pass
                #print(f'flag: {not_sent[i-5:i+5]}')
                #print(f'{' '.join(not_sent[i-1:i+length-1]).lower()}')
            temp.append(not_sent[i])
            tempCounter +=1
        found = False
        i +=1
    return temp
def remove_pos(non_sent):
    pos_words = ['and','it','to','for']
non_sent_prop_rem = rem_proper_nouns(filteredWordTokens)
print('proper nouns removed')
non_sent_prop_rem = rem_common_grams(non_sent_prop_rem)
print('common grams counted and removed')        



def gram_sort(e):
    return e[1]

pos_count_result = 0
for p in POSCount:
    pos_count_result += pos_counter(pos_tagged_sents, p)
print(type(properNounCounter.getInstanceCounter()))
temp = 0
bi_gram = InstanceCounter()
tri_gram = InstanceCounter()
quad_gram = InstanceCounter()
quin_gram = InstanceCounter()
sex_gram = InstanceCounter()
sept_gram = InstanceCounter()
oct_gram = InstanceCounter()
gram_set = [tri_gram,quad_gram,quin_gram,sex_gram,sept_gram,oct_gram]
#gram_set = [tri_gram, quad_gram,sex_gram,]
def countGrams(start, end):
    i = start
    print(f'counting {start} to {end}')
    
    while i < len(non_sent_prop_rem) and i < end:
        try:
            #print(tuple([wordTokens_nonsent[i], wordTokens_nonsent[i+1]]))
            #bi_gram.addVal(tuple([non_sent_prop_rem[i], non_sent_prop_rem[i+1]]))
            tri_gram.addVal(tuple([non_sent_prop_rem[i], non_sent_prop_rem[i+1],non_sent_prop_rem[i+2]]))
            quad_gram.addVal(tuple([non_sent_prop_rem[i], non_sent_prop_rem[i+1],non_sent_prop_rem[i+2],non_sent_prop_rem[i+3]]))
            quin_gram.addVal(tuple([non_sent_prop_rem[i+z] for z in range(5)]))
            sex_gram.addVal(tuple([non_sent_prop_rem[i+z] for z in range(6)]))
            sept_gram.addVal(tuple([non_sent_prop_rem[i+z] for z in range(7)]))
            oct_gram.addVal(tuple([non_sent_prop_rem[i+z] for z in range(8)]))
        except:
            pass
        i +=1
#for n in range(100):
#    countGrams(math.floor(n*(len(non_sent_prop_rem)/100)),math.floor((n+1)*(len(non_sent_prop_rem)/100)))
#write_grams_json()
#print('N-Grams Counted')

def gram_list(counter_obj,lower_limit):
    temp = [[t,v] for t, v in counter_obj.getInstanceCounter().items() if v > lower_limit]
    temp.sort(reverse=True,key = gram_sort)
    return temp
def count_syns(dissamb_list):
    syn_counter = InstanceCounter()
    for w in dissamb_list:
        syn_counter.addVal(f'({str(w[0]).lower()}, {w[1]})')
    return syn_counter
def gen_word_counter(t_list):
    word_counter = InstanceCounter()
    for a in t_list:
        word_counter.addVal(a)
    return word_counter
def rem_POS(pos_tagged):
    temp = []
    pos_rem = ['IN','CC','DT','PRP']
    for sent in pos_tagged:
        for a in sent:
            if a[1] not in pos_rem:
                temp.append(a)
    return temp
def gen_pos_counter(pos_tagged):
    pos_counter_class = InstanceCounter()
    for sent in pos_tagged:
        for a in sent:
            pos_counter_class.addVal(a[1])
    return pos_counter_class

printl(wordCounter(filteredWordTokens),'Word Tokens')
printl(len(non_sent_prop_rem),'Non-Sent Cat Length')
#printl(prop_count_result,'Propper Noun Counter')
#printl(pos_count_result, "Conjunction Count")


for gram in gram_set:
    break
    printl(len(non_sent_prop_rem) - len(gram.getTags()), f'{gram_set.index(gram)+2}-Gram')
    print(gram_list(gram,1)[:10])
printl(common_gram_counter.getInstanceCounter(),"Word Cat")
printl(properNounCounter.getInstanceCounter(),'Proper Noun Counter')
printl(prop_count_result, 'Number of Proper Nouns')
printl(f'length: {len(dissamb_tokens)}\n{dissamb_tokens[:40]}', 'dissambWN')
print('\n\n')
#print(non_sent_prop_rem[non_sent_prop_rem.index('engraven')-10:non_sent_prop_rem.index('engraven')+10])
#print(non_sent_prop_rem[non_sent_prop_rem.index('g1')-10:non_sent_prop_rem.index('g1')+10])



print(len(rem_POS(pos_tagged_sents)))
pos_counter_class = gen_pos_counter(pos_tagged_sents)
print(len(pos_counter_class.getTags()))
write_counter_json(pos_counter_class,'POS_Count_Dict')
write_counter_json(properNounCounter,'Proper_Noun_Dict')
'''
syn_counter = count_syns(dissamb_tokens)
filtered_word_tokens_counter = gen_word_counter(wordTokens_nonsent)
print(len(filtered_word_tokens_counter.getTags()))
print(len(syn_counter.getTags()))
write_counter_json(filtered_word_tokens_counter,'filtered_word_tokens_counter')
write_counter_json(syn_counter,'Syn_Dict')
write_counter_json(common_gram_counter,'Common_Grams_Dict')


'''
