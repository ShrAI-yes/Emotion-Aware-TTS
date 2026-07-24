import numpy as np
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification

from TextClean import clean_text

class Main:
    def __init__(self):
        self.device = torch.device('cuda:0' if torch.cuda.is_available() else 'cpu')
        print(f'Device set to {self.device}')
        print('Loading FT RoBERTa model...')
        self.tokenizer = AutoTokenizer.from_pretrained('roberta_emotion_classifier_ft')
        model = AutoModelForSequenceClassification.from_pretrained('roberta_emotion_classifier_ft')
        self.model = model.to(self.device)
        model.eval()

    def predict_emotion(self,text: str) -> str:
        text = clean_text(text)
        labels = {
            0: "Sadness",
            1: "Joy",
            2: "Fear",
            3: "Anger"
        }

        input_tokens = self.tokenizer(
            text=text,
            return_tensors='pt',
            truncation=True,
            padding=True,
            max_length=128
        ).to(self.device)

        with torch.no_grad():
            outputs = self.model(**input_tokens)

        probs = torch.sigmoid(outputs.logits).cpu().numpy()[0]
        predicted_class = int(np.argmax(probs))

        return labels[predicted_class]
