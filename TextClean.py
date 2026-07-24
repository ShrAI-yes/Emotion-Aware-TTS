import emoji
import re
import string
import contractions
from bs4 import BeautifulSoup


def remove_special_chars(text):
    text = emoji.demojize(str(text))
    text = re.sub(r'\:(.*?)\:', '', text)
    text = str(text).lower()
    text = re.sub(r'\[.*?\]', '', text)

    text = BeautifulSoup(text, 'lxml').get_text()
    text = re.sub(r"https?://\S+|www\.\S+", '', text)

    text = re.sub('<.*?>+', '', text)
    text = re.sub('\n', '', text)
    text = re.sub(r'\w*\d\w*', '', text)
    text = re.sub(r"[^a-zA-Z?.!,¿']+", " ", text)
    return text

def fix_contractions(text):
    apstrophes = ["’", "‘", "´", "`", "\u2019"]
    for _ in apstrophes:
        text = text.replace(_, "'")

    text = contractions.fix(text)
    text = re.sub('[%s]' % re.escape(string.punctuation), '', text)
    text = re.sub(r"([?.!,¿])", r" \1 ", text)
    text = re.sub(r'\s+', ' ', text)
    return text

def remove_space(text):
    text = text.strip()
    text = text.split()
    return " ".join(text)

def clean_text(text):
    text = remove_special_chars(text)
    text = fix_contractions(text)
    text = remove_space(text)
    return text