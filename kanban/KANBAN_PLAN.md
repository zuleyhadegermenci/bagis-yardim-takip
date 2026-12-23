# Kanban Planı – Bağış ve Yardım Takip Sistemi (8 Hafta)

Etiketler: Development, Git, Testing, CI/CD, Docker, Cloud, Monitoring, Documentation

Her kart: **Description**, **Acceptance Criteria**, **Evidence**. Başlangıçta hepsi To Do; ilerledikçe To Do → In Progress → Done.

> Not: 1-3. hafta kartları ayrıntılı, 4-8. hafta kartları başlangıç için genel düzeydedir; ilerledikçe detaylandırın.


## Hafta 1

### [Development] Gereksinimlerin belirlenmesi
- **Description:** Bağış ve yardım takip sisteminin fonksiyonel gereksinimleri (FR1-FR5) yazılır.
- **Acceptance Criteria:**
  - [ ] README'de 5 gereksinim listelenmiş
  - [ ] 3-5 temel fonksiyon belirlenmiş
  - [ ] Gereksinimler commit'lenmiş
- **Evidence:** README.md commit bağlantısı

### [Git] Git deposunun kurulması
- **Description:** GitHub/GitLab'da repo açılır, .gitignore ve klasör yapısı eklenir.
- **Acceptance Criteria:**
  - [ ] Repo oluşturulmuş ve erişilebilir
  - [ ] main dalı mevcut
  - [ ] .gitignore eklenmiş
- **Evidence:** Repository URL, ilk commit

### [Documentation] README ilk sürümü
- **Description:** README'ye proje tanımı, fonksiyonlar ve kurulum adımları yazılır.
- **Acceptance Criteria:**
  - [ ] Proje tanımı var
  - [ ] Kurulum ve çalıştırma adımları var
  - [ ] Fonksiyon listesi var
- **Evidence:** README.md commit bağlantısı

### [Development] Mimari ve veri modeli tasarımı
- **Description:** Uygulama mimarisi, tablolar ve ilişkiler docs/architecture.md'de belgelenir.
- **Acceptance Criteria:**
  - [ ] 3 tablo ve ilişkileri tanımlı
  - [ ] API uç noktaları listelenmiş
  - [ ] Dosya repoda
- **Evidence:** docs/architecture.md commit bağlantısı

### [Documentation] Kanban panosunun kurulması
- **Description:** Panoda To Do/In Progress/Done sütunları ve etiketler oluşturulur, 8 haftalık kartlar eklenir.
- **Acceptance Criteria:**
  - [ ] 3 sütun mevcut
  - [ ] Development ve DevOps kartları To Do'da
  - [ ] Pano URL'si OnlineBeykoz'a bildirilmiş
- **Evidence:** Kanban Board URL, Hafta 1 snapshot


## Hafta 2

### [Development] Flask iskeleti ve SQLite şeması
- **Description:** Flask uygulaması ve veritabanı tabloları oluşturulur.
- **Acceptance Criteria:**
  - [ ] Uygulama yerel çalışıyor
  - [ ] Tablolar otomatik oluşuyor
  - [ ] /health 200 dönüyor
- **Evidence:** Commit, çalışan uygulama ekran görüntüsü

### [Development] Fonksiyon 1: Yardım kategorisi
- **Description:** Kategori ekleme ve listeleme uç noktaları kodlanır.
- **Acceptance Criteria:**
  - [ ] POST /categories kayıt ekliyor
  - [ ] Aynı isim 409 dönüyor
  - [ ] GET /categories listeliyor
- **Evidence:** Commit bağlantısı, curl çıktısı

### [Development] Fonksiyon 2: Bağış kaydı
- **Description:** Bağış ekleme ve listeleme uç noktaları kodlanır.
- **Acceptance Criteria:**
  - [ ] Geçerli bağış kaydediliyor
  - [ ] Negatif tutar ve geçersiz kategori reddediliyor
  - [ ] Liste çalışıyor
- **Evidence:** Commit bağlantısı, curl çıktısı

### [Development] Fonksiyon 3: Dağıtım takibi
- **Description:** Yardım dağıtım kaydı ve listeleme uç noktaları kodlanır.
- **Acceptance Criteria:**
  - [ ] Geçerli dağıtım kaydediliyor
  - [ ] Doğrulama kuralları çalışıyor
  - [ ] Liste çalışıyor
- **Evidence:** Commit bağlantısı, curl çıktısı

### [Development] Fonksiyon 4: Özet rapor
- **Description:** Kategori bazında bağış, dağıtım ve bakiye hesaplayan /summary yazılır.
- **Acceptance Criteria:**
  - [ ] Bakiye = bağış - dağıtım doğru hesaplanıyor
  - [ ] Toplamlar doğru
  - [ ] Kategorisiz durumda boş liste dönüyor
- **Evidence:** Commit bağlantısı, /summary çıktısı


## Hafta 3

### [Git] Feature branch ve Pull Request akışı
- **Description:** Her fonksiyon için ayrı dal açılır, Pull Request ile main'e birleştirilir.
- **Acceptance Criteria:**
  - [ ] En az 2 feature branch
  - [ ] En az 2 PR merge edilmiş
  - [ ] Anlamlı commit mesajları
- **Evidence:** PR bağlantıları, branch listesi

### [Development] Fonksiyonların entegrasyonu
- **Description:** Kategori, bağış, dağıtım ve rapor akışı uçtan uca birlikte denenir.
- **Acceptance Criteria:**
  - [ ] Senaryo: kategori>bağış>dağıtım>özet çalışıyor
  - [ ] Tutarsızlık yok
- **Evidence:** Entegrasyon demo çıktısı, commit

### [Development] Hata düzeltme ve iyileştirmeler (1)
- **Description:** Entegrasyonda bulunan hatalar ve doğrulama eksikleri giderilir.
- **Acceptance Criteria:**
  - [ ] Bulunan hatalar issue olarak kayıtlı
  - [ ] Düzeltmeler PR ile birleştirilmiş
- **Evidence:** Issue ve PR bağlantıları


## Hafta 4

### [Testing] Otomatik testler (pytest)
- **Description:** Temel fonksiyonlar için en az 3 otomatik test yazılır.
- **Acceptance Criteria:**
  - [ ] En az 3 test mevcut
  - [ ] Testler yerelde geçiyor
  - [ ] Hatalı girdi testleri var
- **Evidence:** pytest çıktısı, commit

### [CI/CD] CI pipeline (GitHub Actions)
- **Description:** Push ve PR'da testleri çalıştıran workflow kurulur.
- **Acceptance Criteria:**
  - [ ] ci.yml repoda
  - [ ] Pipeline her push'ta çalışıyor
  - [ ] Başarılı çalıştırma var
- **Evidence:** Actions çalıştırma bağlantısı


## Hafta 5

### [Docker] Dockerfile yazımı
- **Description:** Uygulama için Dockerfile ve HEALTHCHECK hazırlanır.
- **Acceptance Criteria:**
  - [ ] Dockerfile repoda
  - [ ] Image hatasız build ediliyor
  - [ ] Veri için volume tanımlı
- **Evidence:** Dockerfile commit, build çıktısı

### [Docker] Container çalıştırma ve doğrulama
- **Description:** Image'dan container çalıştırılıp uç noktalar test edilir.
- **Acceptance Criteria:**
  - [ ] docker run ile uygulama açılıyor
  - [ ] /health ok dönüyor
  - [ ] README'de Docker adımları var
- **Evidence:** docker run/curl çıktısı

### [CI/CD] Pipeline'a Docker build adımı
- **Description:** CI'a docker build işi eklenir.
- **Acceptance Criteria:**
  - [ ] Docker build job'ı çalışıyor
  - [ ] Hata varsa pipeline kırmızı
- **Evidence:** Actions çalıştırma bağlantısı


## Hafta 6

### [Cloud] Bulut platformu seçimi
- **Description:** Render/Railway/Azure vb. bir PaaS seçilir ve gerekçesi yazılır.
- **Acceptance Criteria:**
  - [ ] Platform seçilmiş
  - [ ] Hesap ve proje açılmış
  - [ ] Gerekçe README/docs'ta
- **Evidence:** Platform proje ekran görüntüsü

### [Cloud] Cloud deployment
- **Description:** Uygulama seçilen platforma dağıtılır.
- **Acceptance Criteria:**
  - [ ] Uygulama herkese açık URL'de çalışıyor
  - [ ] /health canlıda ok
  - [ ] URL README'de
- **Evidence:** Canlı URL, deployment logu


## Hafta 7

### [CI/CD] Sürekli dağıtım (CD)
- **Description:** main'e merge sonrası otomatik deploy kurulur.
- **Acceptance Criteria:**
  - [ ] Merge sonrası deploy tetikleniyor
  - [ ] Başarılı deploy kaydı var
- **Evidence:** Deploy geçmişi, Actions bağlantısı

### [Monitoring] Loglama
- **Description:** Önemli işlemler loglanır ve bulut log ekranından izlenir.
- **Acceptance Criteria:**
  - [ ] Bağış/dağıtım logları görünüyor
  - [ ] Hata durumları loglanıyor
- **Evidence:** Bulut log ekran görüntüsü

### [Monitoring] Health check ve izleme
- **Description:** /health üzerinden periyodik sağlık kontrolü ve metrik izleme yapılır.
- **Acceptance Criteria:**
  - [ ] Platform health check tanımlı
  - [ ] Servis durumu panelde görünüyor
- **Evidence:** Health check/metrik ekran görüntüsü

### [Development] Hata düzeltme ve iyileştirmeler (2)
- **Description:** Canlıda bulunan hatalar giderilir, küçük iyileştirmeler yapılır.
- **Acceptance Criteria:**
  - [ ] Hatalar issue ile takipli
  - [ ] Düzeltmeler canlıya alınmış
- **Evidence:** Issue/PR bağlantıları


## Hafta 8

### [Testing] Fonksiyonel testler ve son kontroller
- **Description:** Tüm fonksiyonlar canlı ortamda uçtan uca denenir.
- **Acceptance Criteria:**
  - [ ] Tüm FR'ler canlıda doğrulanmış
  - [ ] Tüm testler geçiyor
- **Evidence:** Test sonuçları, canlı demo notları

### [Documentation] Dokümantasyonun tamamlanması
- **Description:** README ve architecture.md güncellenir, bağlantılar eklenir.
- **Acceptance Criteria:**
  - [ ] Kurulum/çalıştırma güncel
  - [ ] Canlı URL ve Kanban URL'si var
  - [ ] Mimari güncel
- **Evidence:** README ve docs commit

### [Documentation] Final sunum ve canlı demo
- **Description:** Final sunumu hazırlanır, canlı demo prova edilir.
- **Acceptance Criteria:**
  - [ ] Demo akışı hazır
  - [ ] Done kartları kanıtlarıyla gösterilebilir
- **Evidence:** Sunum dosyası, demo kaydı


## Haftalık Rutin (Her Hafta Sonu)
1. Panoyu güncelle (biten kartlar Done'a, kanıt/link ekle).
2. Pano ekran görüntüsü al: `Kanban_Week_0X.png`.
3. Önceki haftalarla birlikte ZIP'le: `Kanban_History_Week_01-0X.zip`.
4. OnlineBeykoz'a yükle: PNG + ZIP + Board URL (URL her hafta aynı).
5. Sunum (3-5 dk): Done, In Progress, Issues/Problems, To Do, Technical Evidence.

## Önerilen Pano Kurulumu (GitHub Projects)
- Yeni Project > Board şablonu; sütunlar: To Do, In Progress, Done.
- CSV'deki her satırı issue olarak ekleyin (Title, Label, Description + Acceptance Criteria checklist + Evidence).
- Not: GitHub Projects CSV'yi doğrudan içe aktarmaz; Trello'da CSV import veya `gh issue create` ile toplu eklenebilir.
