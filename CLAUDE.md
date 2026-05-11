# Pulse — Competitive Intelligence SaaS

## Project Vision

Pulse is a competitive intelligence platform for global FinTech companies.
Product and strategy managers use Pulse to track competitors and industry news,
receive AI-powered analysis, and get actionable recommendations — all in one place.

**Language:** English (product UI and all code)
**Pricing:** USD
**Stage:** Early-stage MVP, building iteratively

---

## Target User

- **Role:** Product managers, strategy managers, and competitive intelligence analysts at FinTech companies
- **Pain point:** Manually tracking competitor moves across news, blogs, and social media is slow and fragmented
- **Goal:** Get a daily digest of what competitors are doing, understand the implications, and know what to do next

---

## Technical Stack

| Layer | Technology |
|---|---|
| Language | Python 3.11+ |
| Web Framework | FastAPI |
| Database (dev) | SQLite |
| Database (prod) | Supabase (Postgres) |
| Frontend | Jinja2 templates + Alpine.js |
| Scraping | feedparser, httpx, BeautifulSoup4 |
| AI | Anthropic SDK (Claude), Google Gemini SDK |
| Scheduler | APScheduler |
| Email | Resend |
| Payments | Lemon Squeezy |
| Package Manager | pip + requirements.txt |

---

## Planned Folder Structure

> Bu yapı henüz oluşturulmadı. Geliştirme ilerledikçe her klasör açılacak.

```
pulse/
├── CLAUDE.md                  # Bu dosya
├── README.md
├── requirements.txt
├── .env.example               # Örnek ortam değişkenleri (gerçek değerler .env'de, git'e eklenmez)
├── main.py                    # FastAPI app entry point
│
├── app/
│   ├── api/                   # FastAPI route handlers (endpoints)
│   ├── core/                  # Config, settings, startup logic
│   ├── models/                # SQLAlchemy ORM models
│   ├── schemas/               # Pydantic request/response schemas
│   ├── services/              # Business logic (scraping, AI, email, payments)
│   ├── scheduler/             # APScheduler jobs
│   └── templates/             # Jinja2 HTML templates
│       └── static/            # CSS, JS (Alpine.js), images
│
└── tests/                     # Pytest tests, mirroring app/ structure
```

---

## Development Principles

### Genel Prensipler
- **Test first, then ship:** Her yeni özellik için önce test yaz, sonra implement et (TDD tercih edilir)
- **Small commits:** Her commit tek bir mantıksal değişikliği kapsamalı; büyük değişiklikleri parçala
- **English code, Turkish comments:** Tüm değişken, fonksiyon, sınıf isimleri İngilizce. Açıklama gereken yerlerde Türkçe yorum kabul edilebilir
- **No over-engineering:** Şu an gerekli olmayan şeyi ekleme. MVP önce, soyutlama sonra
- **Security first:** `.env` dosyası git'e hiçbir zaman eklenmez; API anahtarları kod içinde asla görünmez

### Kod Kalitesi
- Fonksiyonlar tek bir şey yapmalı
- Pydantic schema'ları request/response sınırlarını korur; iç servisler arası raw dict geçirme
- Her endpoint için en az bir integration test
- Hata mesajları kullanıcıya anlamlı olmalı, stack trace asla expose edilmemeli

### Bağımlılık Yönetimi
- Yeni bir paket eklemeden önce mevcut stack ile çözüp çözemeyeceğini sorgula
- `requirements.txt`'e eklenen her paket için ne işe yaradığını commit mesajında belirt

---

## Working Rules (Claude için Çalışma Kuralları)

1. **Onay al:** Her büyük değişiklikten (yeni dosya, yeni klasör, yeni bağımlılık, şema değişikliği) önce kullanıcıya sor ve onay bekle
2. **Gereksiz dosya oluşturma:** Sadece şu an gerekli olan dosyayı yaz; ileride lazım olabilir diye önceden oluşturma
3. **Mevcut çözümü kullan:** Yeni bir paket önermeden önce stack'te zaten var olan araçla yapılıp yapılamayacağını kontrol et
4. **Açıklayıcı ol:** Kullanıcı Python biliyor ama web framework'lere yeni; FastAPI/web kavramlarını kısa ama net anlat
5. **Küçük adımlar:** Tek seferde dev miktarda kod yazma; parça parça ilerle ve her adımı kullanıcıyla doğrula
6. **Geri alınabilir ol:** Silme veya bozma riski olan işlemlerde önce uyar, sonra uygula
7. **Plan first, execute second:** Birden fazla dosya değiştirecek veya 50+ satır kod yazacak her görevde önce 3-5 maddelik plan yaz, onay al, sonra uygula
8. **Token discipline:** Cevaplar kısa ve net. Gereksiz açıklama, tekrar, dolgu cümle yok. Kullanıcı detay isterse açıklarsın.
9. **Show file changes summary:** Görev sonunda değiştirilen/eklenen dosyaları madde madde, tek satırda listele

---

## Subagent Strategy

Pulse projesinde uzmanlık alanlarına göre subagent kullanılacak. Henüz oluşturulmadı;
sıradaki adımda `.claude/agents/` altında 6 ajan tanımlanacak:

| Agent | Sorumluluk | Kapsam |
|---|---|---|
| `architect` | Mimari kararlar, plan yapma, görev dağıtımı | Read-only |
| `backend-py` | FastAPI route'ları, modeller, business logic | `app/api`, `app/models`, `app/services` |
| `scraper` | RSS, web scraping, dedupe | `app/services/scraper` |
| `prompt-eng` | AI prompt'ları, kalibrasyon, test | `app/services/ai`, `tests/ai` |
| `frontend` | Jinja2 templates, CSS, Alpine.js | `app/templates`, `static/` |
| `tester` | Pytest testleri, QA | `tests/` |

**Kural:** Tek dosyalık basit değişiklikler için subagent kullanma — direkt yap.
Birden fazla dosya/klasör değişen işlerde `architect` ile başla, o görev dağıtsın.

---

## Environment Variables (Required)

> Gerçek değerler `.env` dosyasında tutulur. Aşağıdaki liste `.env.example` için referanstır.

```
# App
APP_SECRET_KEY=

# Database
DATABASE_URL=sqlite:///./pulse.db   # dev
# DATABASE_URL=postgresql://...     # prod (Supabase)

# AI
ANTHROPIC_API_KEY=
GEMINI_API_KEY=

# Email
RESEND_API_KEY=

# Payments
LEMON_SQUEEZY_API_KEY=
LEMON_SQUEEZY_WEBHOOK_SECRET=
```

---

## Communication Style

- Cevaplar Türkçe (kullanıcı Türkçe yazıyor); dosya ve kod İngilizce
- Teknik terimler İngilizce kalsın: "endpoint", "schema", "router", "decorator" vb. Türkçeye çevirme
- Kullanıcı web framework'lere yeni; "route", "decorator", "dependency injection" gibi kavramlar ilk geçtiklerinde 1-2 cümle açıklansın
- Hatalar açık dille raporlansın: "X yapmaya çalıştım, Y hatası geldi, sebebi muhtemelen Z"

---

## Current Status

- [ ] Project scaffolding (folder structure, FastAPI boilerplate)
- [ ] User auth (register, login, JWT)
- [ ] Competitor & news source management (CRUD)
- [ ] RSS/scraping pipeline
- [ ] AI analysis & recommendations
- [ ] Email digest
- [ ] Payments (Lemon Squeezy)
- [ ] Production deployment (Supabase + hosting)
