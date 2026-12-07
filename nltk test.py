from nltk.corpus import wordnet as wn
from nltk.wsd import lesk
import re, string, pprint
import nltk
import os

tagType = "en-ptb"


sample = "what are the fruits of my labor in birth. How might the rich build a rich form of life"
sentences = nltk.sent_tokenize(sample)
pos_sents = [nltk.pos_tag(nltk.word_tokenize(sen), tagset= tagType) for sen in sentences]
print (pos_sents)
sentences = [nltk.word_tokenize(s) for s in sentences]
#pos_sents = nltk.pos_tag((token for token in sentences), tagset= 'universal')

def dissambWN(sents, tagsents):
    synSet=[]
    for sent in tagsents:
        sentstr = " ".join(w[0] for w in sent)
        print("Sentence: " + sentstr)
        for word, tag in sent:
            print(f'word: {word} | tag {tag} --> {wn.tag2pos(tag, tagset = tagType)}')
            wnTag = wn.tag2pos(tag, tagset=tagType)
            if wnTag is None:
                word_syn = word
            else:
                word_syn = lesk(sentstr.lower(), word, wnTag)
            print(word_syn)
            synSet.append(word_syn)
    return synSet
        

try:
    print(dissambWN(pos_sents, pos_sents))
except Exception as e:
    print(e)
    nltk.download('wordnet')
    nltk.download('universal_tagset')
    