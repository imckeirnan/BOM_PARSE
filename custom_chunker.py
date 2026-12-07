from nltk.corpus import treebank_chunk
from nltk.chunk import RegexpChunkParser
from pattern3.en import parsetree

data = treebank_chunk.chunked_sents()
train_data = data[:4000]
train_data = data[4000:]

sent = 'the quick fox jumped over the lazy dog'

tagged_simp_sent = tag(sent)
print(tagged_simp_sent)

