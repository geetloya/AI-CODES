import nltk
import spacy
#Load spaCy's English model for tokenization
nlp = spacy.load("en_core_web_sm")

def tokenize (sentence) :
    # NLTK: splits on whitespace and punctuation rules
    nltk_tokens = nltk.word_tokenize(sentence)
    

    # spaCy: uses trained model to split intelligently
    spacy_tokens - [token.text for token in nlp(sentence)]
    

    return nltk_tokens, spacy_tokens

# All test sentences stored in one list
sentences = [
    "The quick brown fox jumps over the lazy dog.",  # simple sentence
    "Let's go to the park, it's a beautiful day!",  #contractions
    "Mr. Smith went to Washington D.C.",             # abbreviations
    "He's going to the U.S.A.",                     # both together
]


# Loop through each sentence and compare NLTK vs spaCy output
for i in range(len(sentences)):
    nltk_tok, spacy_tok - tokenize(sentences[i])
    print(f"\nSentence {i+1}: {senences[i]}")
    print(f" NLTK  : {nltk_tok}')
    print(f" spaCy : {spacy_tok}')
