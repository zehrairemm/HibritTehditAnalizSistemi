
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import joblib
import os

# Dosya yolları bu betiğin bulunduğu klasöre göre (hangi klasörden çalıştırılırsa çalıştırılsın)
current_dir = os.path.dirname(os.path.abspath(__file__))

# VERİ SETİ
df = pd.read_csv(os.path.join(current_dir, 'mesajlar.csv'))



vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df['text'])
y = df['label']


clf = MultinomialNB()
clf.fit(X, y)


joblib.dump(clf, os.path.join(current_dir, 'spam_model.pkl'))
joblib.dump(vectorizer, os.path.join(current_dir, 'vectorizer.pkl'))

print("Model başarıyla eğitildi ve kaydedildi!")
print("Dosyalar: spam_model.pkl, vectorizer.pkl")