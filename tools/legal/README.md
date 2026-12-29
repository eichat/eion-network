# Перекладачам

Назви з застосунку (вживати саме їх):

- **fr**: Sponsored = Sponsorisé; What’s this? = Qu’est-ce que c’est ?; Wallet = Portefeuille; Cancel subscription = Résilier l’abonnement; Profile settings = Paramètres du profil; A copy of my data = Une copie de mes données; Delete account = Supprimer le compte; Sticker packs = Packs de stickers; Coins = Pièces
- **es**: Sponsored = Publicidad; What’s this? = ¿Qué es esto?; Wallet = Cartera; Cancel subscription = Cancelar suscripción; Profile settings = Ajustes del perfil; A copy of my data = Una copia de mis datos; Delete account = Eliminar cuenta; Sticker packs = Paquetes de stickers; Coins = Monedas
- **it**: Sponsored = Sponsorizzato; What’s this? = Cos’è?; Wallet = Portafoglio; Cancel subscription = Annulla abbonamento; Profile settings = Impostazioni profilo; A copy of my data = Una copia dei miei dati; Delete account = Elimina account; Sticker packs = Pacchetti di sticker; Coins = Monete
- **pt**: Sponsored = Patrocinado; What’s this? = O que é isto?; Wallet = Carteira; Cancel subscription = Cancelar subscrição; Profile settings = Configurações do perfil; A copy of my data = Uma cópia dos meus dados; Delete account = Eliminar conta; Sticker packs = Pacotes de stickers; Coins = Moedas
- **pl**: Sponsored = Reklama; What’s this? = Co to jest?; Wallet = Portfel; Cancel subscription = Anuluj subskrypcję; Profile settings = Ustawienia profilu; A copy of my data = Kopia moich danych; Delete account = Usuń konto; Sticker packs = Zestawy naklejek; Coins = Monety
- **nl**: Sponsored = Gesponsord; What’s this? = Wat is dit?; Wallet = Portemonnee; Cancel subscription = Abonnement opzeggen; Profile settings = Profielinstellingen; A copy of my data = Een kopie van mijn gegevens; Delete account = Account verwijderen; Sticker packs = Stickerpakketten; Coins = Munten
- **tr**: Sponsored = Reklam; What’s this? = Bu nedir?; Wallet = Cüzdan; Cancel subscription = Aboneliği iptal et; Profile settings = Profil ayarları; A copy of my data = Verilerimin bir kopyası; Delete account = Hesabı sil; Sticker packs = Çıkartma paketleri; Coins = Jeton
- **id**: Sponsored = Iklan; What’s this? = Apa ini?; Wallet = Dompet; Cancel subscription = Batalkan langganan; Profile settings = Pengaturan profil; A copy of my data = Salinan data saya; Delete account = Hapus akun; Sticker packs = Paket stiker; Coins = Koin
- **vi**: Sponsored = Quảng cáo; What’s this? = Đây là gì?; Wallet = Ví; Cancel subscription = Huỷ gói đăng ký; Profile settings = Cài đặt hồ sơ; A copy of my data = Bản sao dữ liệu của tôi; Delete account = Xóa tài khoản; Sticker packs = Bộ nhãn dán; Coins = Xu
- **tl**: Sponsored = Sponsored; What’s this? = Ano ito?; Wallet = Wallet; Cancel subscription = Kanselahin ang subscription; Profile settings = Mga setting ng profile; A copy of my data = Kopya ng aking data; Delete account = Tanggalin ang account; Sticker packs = Mga sticker pack; Coins = Coins
- **ar**: Sponsored = إعلان; What’s this? = ما هذا؟; Wallet = المحفظة; Cancel subscription = إلغاء الاشتراك; Profile settings = إعدادات الملف الشخصي; A copy of my data = نسخة من بياناتي; Delete account = حذف الحساب; Sticker packs = حزم الملصقات; Coins = العملات
- **hi**: Sponsored = विज्ञापन; What’s this? = यह क्या है?; Wallet = वॉलेट; Cancel subscription = सदस्यता रद्द करें; Profile settings = प्रोफ़ाइल सेटिंग्स; A copy of my data = मेरे डेटा की कॉपी; Delete account = खाता हटाएं; Sticker packs = स्टिकर पैक; Coins = सिक्के
- **bn**: Sponsored = বিজ্ঞাপন; What’s this? = এটা কী?; Wallet = ওয়ালেট; Cancel subscription = সাবস্ক্রিপশন বাতিল করুন; Profile settings = প্রোফাইল সেটিংস; A copy of my data = আমার ডেটার কপি; Delete account = অ্যাকাউন্ট মুছুন; Sticker packs = স্টিকার প্যাক; Coins = কয়েন
- **th**: Sponsored = โฆษณา; What’s this? = นี่คืออะไร?; Wallet = กระเป๋าเงิน; Cancel subscription = ยกเลิกการสมัคร; Profile settings = การตั้งค่าโปรไฟล์; A copy of my data = สำเนาข้อมูลของฉัน; Delete account = ลบบัญชี; Sticker packs = ชุดสติกเกอร์; Coins = เหรียญ
- **ja**: Sponsored = 広告; What’s this? = これは何？; Wallet = ウォレット; Cancel subscription = 定期購入を解約; Profile settings = プロフィール設定; A copy of my data = 自分のデータのコピー; Delete account = アカウントを削除; Sticker packs = ステッカーパック; Coins = コイン
- **ko**: Sponsored = 광고; What’s this? = 이게 뭔가요?; Wallet = 지갑; Cancel subscription = 구독 취소; Profile settings = 프로필 설정; A copy of my data = 내 데이터 사본; Delete account = 계정 삭제; Sticker packs = 스티커 팩; Coins = 코인
- **zh**: Sponsored = 广告; What’s this? = 这是什么？; Wallet = 钱包; Cancel subscription = 取消订阅; Profile settings = 个人资料设置; A copy of my data = 我的数据副本; Delete account = 删除账号; Sticker packs = 表情包; Coins = 金币

## Rules
Source: `tools/legal/en/{pricing,refunds,delete-account,security,terms,privacy}.txt`, one segment per line. Write `tools/legal/<lang>/<same name>.txt`.
- Exactly one output line per source line, same order, no blank or extra lines, no numbering added.
- In `security.txt` replace source lines 4-20 with the single line `@4-20` (they come from the site locale).
- Keep every HTML tag and attribute exactly as is (`<b>`, `<a href=...>`, `<code>`); translate only the visible text. Keep `<code>encrypted: true</code>`.
- Keep all numbers, prices, dates and times. Local digit grouping is fine; use Western digits 0-9. Keep "$".
- Legal precision comes first: do not add, drop, soften or strengthen any statement. "will be able" stays future, "may" stays "may".
- Only a plain hyphen "-" as a dash, never an em or en dash.
- Natural, plain language as a native speaker would write it, polite form of address, consistent terms in all six files. Fully translate (no English left except brand and technical names).
- Do not translate: EION, EIM, Premium, Google Play, App Store, company names, algorithm names, Oleksandr Chemerys, FOP (keep it in brackets, with "individual entrepreneur" translated).
- The page link texts (Refund Policy, Terms of Service, Privacy Policy) should match the h1 (line 1) of that page.
- Sentences that quote a menu path or button use the app names listed above. Coins and Wallet everywhere as in the app.
- `tools/legal/de/` and `tools/legal/ru/` are finished examples of the format.
Check: `python3 tools/check-legal.py <lang>` must print `помилок: 0`. A flagged number that is spelled differently for a good grammatical reason: rewrite so the digits stay.
