# Sentiment Analysis Web App
### QSkill Internship - Python Development | Slab 2

## Features
- Detects Positive / Negative / Neutral sentiment
- Shows Polarity score (-1 to +1)
- Shows Subjectivity score (0 to 1)
- Word, Sentence, Character count
- Example texts to try
- Clean modern UI

## Tech Stack
- Python
- Flask
- TextBlob
- HTML / CSS / JavaScript

## How to Run

### Step 1 - Install dependencies
```
pip install flask textblob
python -m textblob.download_corpora
```

### Step 2 - Run the app
```
python app.py
```

### Step 3 - Open in browser
```
http://localhost:5000
```

## Project Structure
```
sentiment_app/
├── app.py
├── requirements.txt
├── README.md
└── templates/
    └── index.html
```
