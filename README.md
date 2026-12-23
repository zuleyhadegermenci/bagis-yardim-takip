# Bağış ve Yardım Takip Sistemi

[![CI](https://github.com/zuleyhadegermenci/bagis-yardim-takip/actions/workflows/ci.yml/badge.svg)](https://github.com/zuleyhadegermenci/bagis-yardim-takip/actions/workflows/ci.yml)

Sivil toplum kuruluşları için bağış kayıtlarının ve yardım dağıtımlarının takip edildiği küçük bir web servisi (REST API).

**Canlı uygulama:** https://bagis-yardim-takip.onrender.com

**Teknolojiler:** Python 3.12, Flask, SQLite, pytest, Docker, GitHub Actions, Render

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
python -m pip install -r requirements.txt
python -m src.app                # http://localhost:5000
```

### Testler

```bash
python -m pytest -v
```

### Docker

```bash
docker build -t bagis-yardim-takip .
docker run -p 8000:8000 -v bagis-data:/data bagis-yardim-takip
curl http://localhost:8000/health
```

## Örnek Kullanım

Yerelde (`localhost:5000`) ya da canlı adreste aynı istekler çalışır.

```bash
curl -X POST localhost:5000/categories -H "Content-Type: application/json" -d '{"name":"Gıda"}'
curl -X POST localhost:5000/donations -H "Content-Type: application/json" \
     -d '{"donor_name":"Ayşe","amount":500,"category_id":1}'
curl -X POST localhost:5000/distributions -H "Content-Type: application/json" \
     -d '{"beneficiary":"Aile A","amount":200,"category_id":1}'
curl localhost:5000/summary
```

Windows PowerShell ile canlı uygulamayı deneme:

```powershell
Invoke-RestMethod -Method Post -Uri https://bagis-yardim-takip.onrender.com/categories -ContentType "application/json" -Body '{"name":"Gida"}'
Invoke-RestMethod -Uri https://bagis-yardim-takip.onrender.com/summary
```

## CI/CD ve Bulut Dağıtımı

```
git push (main) ──► GitHub Actions: pytest ──► Docker build + health check
                └─► Render: Docker imajı build edilir ──► canlı yayın
```

- **CI:** Her push ve pull request'te testler çalışır, ardından Docker imajı build edilip container içinde `/health` kontrol edilir (`.github/workflows/ci.yml`).
- **CD:** Render, `main` dalındaki her commit'te imajı otomatik yeniden build edip yayına alır (Auto-Deploy).
- **İzleme:** Render, `/health` yolunu düzenli olarak kontrol eder. Gunicorn istek ve hata logları Render Logs sekmesinde görülür.
- **Not:** Ücretsiz plan, hareketsizlikten sonra servisi uyutur (ilk istek 30–60 sn sürebilir) ve SQLite verisi kalıcı değildir; yeniden deploy veya uyku sonrası veriler sıfırlanabilir.

## Bağlantılar

 
 GitHub Projects panosu: https://github.com/users/zuleyhadegermenci/projects/1

- Kanban panosu: https://trello.com/b/jNcWPvaE/bagis-takip-kanban
- Canlı uygulama (Render): https://bagis-yardim-takip.onrender.com
- Mimari: [docs/architecture.md](docs/architecture.md)
- CI: `.github/workflows/ci.yml`
