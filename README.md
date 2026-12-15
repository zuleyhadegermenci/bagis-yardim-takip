# Bağış ve Yardım Takip Sistemi

Sivil toplum kuruluşları için bağış kayıtlarının ve yardım dağıtımlarının takip edildiği küçük bir web servisi (REST API).

**Teknolojiler:** Python 3.12, Flask, SQLite, pytest, Docker, GitHub Actions

## Temel Fonksiyonlar

1. **Yardım kategorisi yönetimi** – kategori ekleme ve listeleme (`/categories`)
2. **Bağış kaydı** – bağışçı, tutar, kategori ve tarih ile bağış ekleme/listeleme (`/donations`)
3. **Dağıtım takibi** – yardımın kime, ne kadar, hangi kategoriden verildiğinin kaydı (`/distributions`)
4. **Özet rapor** – kategori bazında toplanan, dağıtılan ve kalan tutar (`/summary`)
5. **Sağlık kontrolü** – servis ve veritabanı durumu (`/health`)

## Fonksiyonel Gereksinimler

- FR1: Sistem yeni yardım kategorisi eklemeli; aynı isimli kategori reddedilmeli.
- FR2: Sistem bağış kaydı almalı; tutar 0'dan büyük, kategori geçerli olmalı.
- FR3: Sistem yardım dağıtımını kaydetmeli; tutar 0'dan büyük, kategori geçerli olmalı.
- FR4: Sistem kategori bazında bağış, dağıtım ve bakiye özetini sunmalı.
- FR5: Sistem `/health` ile çalışma durumunu bildirmeli.

## Kurulum ve Çalıştırma

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m src.app                # http://localhost:5000
```

### Testler

```bash
pytest -v
```

### Docker

```bash
docker build -t bagis-yardim-takip .
docker run -p 8000:8000 -v bagis-data:/data bagis-yardim-takip
curl http://localhost:8000/health
```

## Örnek Kullanım

```bash
curl -X POST localhost:5000/categories -H "Content-Type: application/json" -d '{"name":"Gıda"}'
curl -X POST localhost:5000/donations -H "Content-Type: application/json" \
     -d '{"donor_name":"Ayşe","amount":500,"category_id":1}'
curl -X POST localhost:5000/distributions -H "Content-Type: application/json" \
     -d '{"beneficiary":"Aile A","amount":200,"category_id":1}'
curl localhost:5000/summary
```

## Bağlantılar

- Kanban panosu: https://trello.com/b/jNcWPvaE/bagis-takip-kanban
- Canlı uygulama: https://bagis-yardim-takip.onrender.com
- Mimari: [docs/architecture.md](docs/architecture.md)
- CI: `.github/workflows/ci.yml`
  
