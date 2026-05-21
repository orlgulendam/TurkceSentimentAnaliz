# 🧠 Türkçe Duygu Analizi

Fine-tuned BERTurk modeli ile Türkçe metinlerin duygusunu otomatik olarak analiz eden bir NLP uygulaması.

---

## 🎯 Proje Hakkında

Bu proje, Türkçe e-ticaret yorumları üzerinde fine-tune edilmiş bir BERT modeli kullanarak metinlerin duygusunu **Pozitif**, **Negatif** veya **Nötr** olarak sınıflandırır. Model, 30.000 dengeli Türkçe yorum üzerinde eğitilmiş ve **%96 doğruluk** oranına ulaşmıştır.

---

## ✨ Özellikler

- 🔍 Gerçek zamanlı Türkçe metin duygu analizi
- 📊 Güven skoru ile birlikte tahmin
- 📈 Analiz geçmişi ve istatistik dashboard'u
- 🥧 Pasta grafik ile dağılım görselleştirme
- 📉 Güven skoru trendi takibi
- 🌙 Karanlık tema arayüz

---

## 🏗️ Mimari

```
Türkçe Metin Girişi
        ↓
Tokenizer (BERTurk)
        ↓
Fine-tuned BERTurk Modeli
        ↓
Pozitif / Negatif / Nötr + Güven Skoru
        ↓
Streamlit Arayüzü
```

---

## 📊 Model Performansı

| Metrik | Değer |
|--------|-------|
| Accuracy | %96.0 |
| F1 Score | 0.960 |
| Eğitim Verisi | 30,000 yorum |
| Epoch Sayısı | 3 |
| Base Model | dbmdz/bert-base-turkish-cased |

### Eğitim Süreci

| Epoch | Training Loss | Val Loss | Accuracy | F1 |
|-------|--------------|----------|----------|----|
| 1 | 0.089 | 0.092 | %95.4 | 0.954 |
| 2 | 0.065 | 0.086 | %95.9 | 0.959 |
| 3 | 0.037 | 0.099 | **%96.0** | **0.960** |

---

## 🛠️ Kullanılan Teknolojiler

| Teknoloji | Amaç |
|-----------|------|
| `transformers` | BERTurk modeli ve fine-tuning |
| `torch` | Derin öğrenme altyapısı |
| `streamlit` | Web arayüzü |
| `plotly` | Grafik ve görselleştirme |
| `datasets` | Türkçe veri seti |
| `scikit-learn` | Metrik hesaplama |

---

## ⚙️ Kurulum

### 1. Repoyu klonla
```bash
git clone https://github.com/KULLANICI_ADIN/turkish-sentiment-analysis.git
cd turkish-sentiment-analysis
```

### 2. Gerekli kütüphaneleri kur
```bash
pip install -r requirements.txt
```
## 🤖 Model

Model Hugging Face'de barındırılmaktadır:
👉 https://huggingface.co/orlgulendam/turkce-sentiment-bertturk

### 3. Modeli indir veya eğit

**Hazır modeli kullan:**
Model dosyasını `turkish-sentiment-model-v2/` klasörüne koy.

**Modeli sıfırdan eğit:**
```bash
python train.py
```

### 4. Uygulamayı başlat
```bash
streamlit run sentiment_app.py
```

---

## 📁 Proje Yapısı

```
turkish-sentiment-analysis/
├── sentiment_app.py          # Streamlit arayüzü
├── train.py                  # Model eğitim kodu
├── requirements.txt          # Bağımlılıklar
├── README.md                 # Bu dosya
└── turkish-sentiment-model-v2/
    ├── config.json
    ├── model.safetensors
    └── tokenizer files
```

---

## 🗂️ Veri Seti

**Kaynak:** [winvoker/turkish-sentiment-analysis-dataset](https://huggingface.co/datasets/winvoker/turkish-sentiment-analysis-dataset)

| Sınıf | Eğitim Sayısı |
|-------|--------------|
| Pozitif | 10,000 |
| Negatif | 10,000 |
| Nötr | 20,000 (class weight dengelemesi için) |

Veri seti Türkçe e-ticaret sitelerinden (Trendyol, Hepsiburada) toplanmış ürün yorumlarından oluşmaktadır.

---

## ⚠️ Bilinen Sınırlamalar

- **Nötr sınıf:** "Fena değil", "idare eder" gibi olumsuzluk içeren nötr ifadeler bazen Negatif olarak sınıflandırılabiliyor. Bu durum dataset etiketlemesinden kaynaklanan bir sorundur.
- Model yalnızca Türkçe metinler için optimize edilmiştir.

---

## 🚀 Geliştirme Fikirleri

- [ ] Hugging Face Spaces'e deploy
- [ ] CSV yükleme ile toplu analiz
- [ ] Daha fazla Nötr veri ile yeniden eğitim
- [ ] Aspect-based sentiment (ürünün hangi özelliği hakkında?)
- [ ] REST API endpoint ekleme

---

## 👤 Geliştirici

**Gülendam** — Yazılım Mühendisliği 3. Sınıf

---

## 📄 Lisans

MIT License
