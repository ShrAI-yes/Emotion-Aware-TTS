from transformers import AutoTokenizer

class Tokenizer:
    _instance = None

    def __init__(self):
        self.tokenizer = AutoTokenizer.from_pretrained("FacebookAI/roberta-base")

    @classmethod
    def get(cls):
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def tokenize(self,text):
        vectors = self.tokenizer(
            text=text,
            truncation=True,
            padding="max_length",
            max_length=128
        )
        return vectors