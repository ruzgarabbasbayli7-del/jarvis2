# FRIDAY AI – Google Gemini versiyası

Tony Stark-ın süni intellekti **FRIDAY**-nin Google Gemini API ilə işləyən versiyası.

## Quraşdırma

### 1. Lazımi kitabxanaları quraşdırın

```bash
pip install -r requirements.txt
```

### 2. Gemini API açarı alın

1. Bu linkə daxil olun: https://aistudio.google.com/app/apikey
2. "Create API key" düyməsinə basın
3. Açarınızı kopyalayın

### 3. API açarını əlavə edin

`.env.example` faylını `.env` adı ilə kopyalayın:

```bash
cp .env.example .env
```

Sonra `.env` faylını açın və açarınızı yazın:

```
GEMINI_API_KEY=AIzaSy...sizin_real_acarınız
```

### 4. Proqramı işə salın

```bash
python friday.py
```

## İstifadə

Proqram işə düşəndən sonra sadəcə yazın. FRIDAY sizinlə Azərbaycan dilində (və digər dillərdə) danışacaq.

Çıxmaq üçün: `çıkış` və ya `exit`

## Qeyd (APK üçün)

Bu proqram Python-dadır. APK-ya çevirmək üçün ən asan yollar:

1. **Kivy + Buildozer** (Android üçün)
2. **BeeWare / Briefcase**
3. Online Python → APK converter-lər (məsələn: python-for-android)

Əgər web versiyası (HTML + JS) istəyirsinizsə, deyin – onu da hazırlaya bilərəm, web-i daha asan APK-ya çevirmək olur (Capacitor / Cordova ilə).

## Müəllif

FRIDAY – Tony Stark-ın AI-sı  
Hazırlayan: Sizin üçün
