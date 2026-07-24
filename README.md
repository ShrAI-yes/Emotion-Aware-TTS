# Project Workflow

1. Perform emotion classification on given text to identify one of the primary emotions (sadness, angry, joy, fear).
2. Select the speech parameters of the classified emotion based on [Wu, Wei & Zheng, Fang & Bao, Huanjun. (2006). Study on speaker verification on emotional speech. 10.21437/Interspeech.2006-191.](https://www.isca-archive.org/interspeech_2006/wu06_interspeech.pdf)    
3. Pass the text and the speech parameters as a prompt to the pretrained [Parler TTS](https://github.com/huggingface/parler-tts/tree/main) model.
4. The Emotion Aware Speech will be generated as "emotion_aware_tts.wav" file.

# Installation

Conda Python Environment: 3.11.15
```
pip install git+https://github.com/huggingface/parler-tts.git
pip uninstall -y torch torchvision torchaudio
pip install --force-reinstall --no-cache-dir torch torchaudio --index-url https://download.pytorch.org/whl/cu121
pip install emoji, lxml, contractions, datasets, evaluate
```

## Model Used
Fine-tuned RoBERTa Model on [Twitter Emotions Dataset](https://www.kaggle.com/datasets/bhavikjikadara/emotions-dataset). Obtained validation accuracy of 94.3% 