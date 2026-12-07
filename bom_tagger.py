from nltk.corpus import wordnet as wn
from nltk.wsd import lesk
from nltk.corpus import treebank
import re, string, pprint
import nltk
import os
from nltk.tag import UnigramTagger, BigramTagger,TrigramTagger, RegexpTagger

class cust_tagger():
    def __init__(self, train_data=None):
        self.patterns = [
        (r'.*ing$', 'VGB'),
        (r'.*ed$', 'VBD'),
        (r'.*es$', 'VBZ'),
        (r'.*ould$', 'MD'),
        (r'.*\'s$', 'NN$'),
        (r'.*s$', 'NNS'),
        (r'^-?[0-9]+(.[0-9]+)?$', 'CD'),
        (r'.*', 'NN')
        ]
        self.rt = RegexpTagger(self.patterns)
        if train_data is None:
            train_data = treebank.tagged_sents()
        self.ut = UnigramTagger(train_data)
        self.bt = BigramTagger(train_data)
        self.tt = TrigramTagger(train_data)
        self.ct = self.combined_tagger(train_data=train_data, taggers=[UnigramTagger,BigramTagger,TrigramTagger],backoff=self.rt)
    def combined_tagger(self, train_data, taggers, backoff=None):
        for tagger in taggers:
            backoff = tagger(train_data,backoff=backoff)
        print('tagger trained')
        return backoff



