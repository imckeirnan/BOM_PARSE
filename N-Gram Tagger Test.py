from nltk.corpus import wordnet as wn
from nltk.wsd import lesk
from nltk.corpus import treebank
import re, string, pprint
import nltk
import os
from nltk.tag import UnigramTagger, BigramTagger,TrigramTagger, RegexpTagger

patterns = [
    (r'.*ing$', 'VGB'),
    (r'.*ed$', 'VBD'),
    (r'.*es$', 'VBZ'),
    (r'.*ould$', 'MD'),
    (r'.*\'s$', 'NN$'),
    (r'.*s$', 'NNS'),
    (r'^-?[0-9]+(.[0-9]+)?$', 'CD'),
    (r'.*', 'NN')
]
rt = RegexpTagger(patterns)

tagType = "universal"

data = treebank.tagged_sents()
trainData = data[:3600]
testData = data[3600:]


ut = UnigramTagger(data)
bt = BigramTagger(data)
tt = TrigramTagger(data)

def combined_tagger(train_data, taggers, backoff=None):
    for tagger in taggers:
        backoff = tagger(train_data,backoff=backoff)
    return backoff

ct = combined_tagger(train_data=trainData, taggers=[UnigramTagger,BigramTagger,TrigramTagger],backoff=rt)

#print(ut.accuracy(testData))
#print(f'combined -> {ct.accuracy(testData)}')


sample = "what are the fruits of my labor in birth. How might the rich build a rich form of life"
sentences = nltk.sent_tokenize(sample)
print(sentences)
tokens = [nltk.word_tokenize(sent) for sent in sentences]
print(tokens)
#pos_sents = [nltk.pos_tag(nltk.word_tokenize(sen), tagset= tagType) for sen in sentences] 
pos_sents = [ct.tag(sen) for sen in tokens]

print (pos_sents)
sentences = [nltk.word_tokenize(s) for s in sentences]
#pos_sents = nltk.pos_tag((token for token in sentences), tagset= 'universal')

def dissambWN(sents, tagsents):
    synSet=[]
    for sent in tagsents:
        sentstr = " ".join(w[0] for w in sent)
        print("Sentence: " + sentstr)
        for word, tag in sent:
            print(f'word: {word} | tag {tag} --> {wn.tag2pos(tag)}')
            wnTag = wn.tag2pos(tag)
            if wnTag is None:
                word_syn = (word, tag)
            else:
                word_syn = (lesk(sentstr.lower(), word, wnTag), tag)
            if word_syn is None:
                word_syn = (word, tag)
            print(word_syn)
            synSet.append(word_syn)
    return synSet
        

try:
    dissamb_tokens = dissambWN(pos_sents, pos_sents)
except Exception as e:
    print(e)
    nltk.download('wordnet')
    nltk.download('universal_tagset')
print(str(dissamb_tokens[0][0]))
    