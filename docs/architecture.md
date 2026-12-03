# Mimari ve Veri Modeli

## Genel Mimari

```
İstemci (curl / tarayıcı / Postman)
        │  HTTP + JSON
        ▼
Flask uygulaması (src/app.py) ── gunicorn (Docker/Cloud)
        │  sqlite3
        ▼
SQLite veritabanı (data.db)
```

- **Katmanlar:** HTTP uç noktaları (Flask route'ları) → doğrulama → SQLite erişimi.
- **Uygulama fabrikası:** `create_app(db_path)` testlerde izole geçici veritabanı kullanmayı sağlar.
- **Loglama:** Python `logging` ile bağış/dağıtım/kategori işlemleri loglanır; loglar bulut platformunun log ekranında izlenir.
- **Sağlık kontrolü:** `/health` uç noktası Docker HEALTHCHECK ve bulut izleme için kullanılır.

## Veri Modeli

| Tablo | Alanlar |
|---|---|
| categories | id (PK), name (UNIQUE) |
| donations | id (PK), donor_name, amount (>0), category_id (FK), donated_at, note |
| distributions | id (PK), beneficiary, amount (>0), category_id (FK), distributed_at, note |

İlişkiler: `categories 1 ── N donations`, `categories 1 ── N distributions`.
Kategori bakiyesi = Σ bağış − Σ dağıtım (`/summary`).

## API Uç Noktaları

| Metot | Yol | Açıklama |
|---|---|---|
| GET/POST | /categories | Kategori listele / ekle |
| GET/POST | /donations | Bağış listele / kaydet |
| GET/POST | /distributions | Dağıtım listele / kaydet |
| GET | /summary | Kategori bazlı özet |
| GET | /health | Sağlık kontrolü |

## DevOps Akışı

Git (feature branch → Pull Request → main) → GitHub Actions (pytest + docker build) → Docker image → Cloud (PaaS) deployment → loglar ve health check ile izleme.
