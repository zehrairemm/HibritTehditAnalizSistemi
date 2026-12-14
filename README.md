#  Hibrit Tehdit Analiz Sistemi (C# & Python)

Metin tabanlı mesajları (SMS, e-posta vb.) **oltalama (phishing) / güvenli** olarak sınıflandıran küçük bir deneme projesi.
Amacım, C# ile Python'ı birlikte çalıştırmayı ve temel bir makine öğrenmesi modelinin uçtan uca nasıl kurulduğunu öğrenmekti:
kullanıcı arayüzü C# konsol uygulamasında, model eğitimi ve tahmin Python'da.

> **Not:** Bu proje, yazılım öğrenmeye başladığım dönemde, yapay zeka araçları kullanmadan yazdığım ilk projelerimden biridir.
> Veri seti 10 örnek cümleden oluşan bir oyuncak veri setidir; model gerçek kullanım için değil, kurgunun nasıl çalıştığını göstermek içindir.

---

##  Özellikler
- **Metin Sınıflandırma:** Metinler kelime sayımı (Bag of Words, `CountVectorizer`) ile vektöre çevrilir.
- **Hibrit Mimari:** C# uygulaması, Python scriptlerini arka planda bir süreç (Process) olarak çalıştırır ve sonuçları dinamik olarak yorumlar.
- **Makine Öğrenmesi:** Multinomial Naive Bayes ile sınıflandırma yapılır ve tahminin olasılığı güven skoru olarak gösterilir.

---

##  Kullanılan Teknolojiler

**Programlama Dilleri**
- C#
- Python

**Python Kütüphaneleri**
- Pandas (veri işleme)
- Scikit-learn (model eğitimi ve vektörleştirme)
- Joblib (model kaydetme / yükleme)

**Platform**
- .NET CLI (Console Application)

---

##  Dosya Yapısı
- `GuvenlikArayuzu/Program.cs` → Kullanıcı girdisini alan ve Python modelini tetikleyen C# ana dosyası  
- `Model/model_egit.py` → CSV veri seti üzerinden makine öğrenmesi modelini eğiten Python betiği  
- `Model/tahmin_et.py` → Gelen metni analiz ederek sonucu döndüren Python betiği  
- `Model/mesajlar.csv` → Modelin eğitiminde kullanılan veri seti  

---

##  Kurulum ve Çalıştırma

Komutları proje kök klasöründe çalıştırın.

```bash
# 1. Python sanal ortamı ve bağımlılıklar
python3 -m venv .venv
.venv/bin/pip install pandas scikit-learn joblib

# 2. Modeli eğitin (Model/ altına spam_model.pkl ve vectorizer.pkl yazılır)
.venv/bin/python Model/model_egit.py

# 3. C# uygulamasını çalıştırın
dotnet run --project GuvenlikArayuzu
```

C# uygulaması `Model/tahmin_et.py` dosyasını çalıştığı klasörden yukarı doğru arayarak bulur; başka bir yerden
çalıştırıyorsanız `HIBRIT_PROJE_YOLU` ortam değişkeniyle proje klasörünü verebilirsiniz. `.venv` bulunamazsa sistemdeki `python3` kullanılır.

---

##  Sonradan yapılan düzeltmeler

- Kendi bilgisayarıma ait sabit klasör yolu koddan çıkarıldı.
- Mesaj Python'a `ProcessStartInfo.ArgumentList` ile aktarılıyor; tırnak işareti içeren metinler komutu bozmuyor.
- Eğitim betiği dosya yollarını kendi klasörüne göre çözüyor; derleme çıktıları (`bin/`, `obj/`) ve model dosyaları repodan çıkarıldı.

##  Geliştirilebilecekler

- Daha büyük ve dengeli bir veri seti
- Eğitim/test ayrımı ve doğruluk, precision, recall gibi metriklerle değerlendirme
- Türkçeye uygun ön işleme (küçük harfe çevirme, ek ayıklama) ve TF-IDF ile karşılaştırma
