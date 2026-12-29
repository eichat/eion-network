# «Що шифрується» для питань на головній і схеми на /security/. Рядок = ключ. Після правок: python3 tools/enc-texts.py && python3 tools/build-lang-pages.py
import json, os, re
K = 'lead yes yes1 yes2 no no1 no2 no3 srv srv1 srv2 todo todo1 todo2 todo3 you peer server key msg cipher'.split()
RAW = {
'uk': '''Так, особисті чати, групи й дзвінки зашифровані наскрізно.
Зашифровано
Особисті чати й групи: текст, фото, відео, голосові, документи
Дзвінки
Не зашифровано
Канали: вони публічні, підписатися може будь-хто
Розмови з асистентом, коли він відповідає із сервера
Групи, де понад 255 пристроїв або в когось застаріла версія EION
Що бачить сервер
Хто кому пише й коли, хто в якій групі
Назву й розмір файлу, тривалість голосового
Чого ще немає
Кодів звірки: поки що ви не можете самі переконатися, що ключ співрозмовника не підмінено
Незалежного аудиту безпеки
Прямої секретності: якщо викрадуть ключ пристрою, ним можна розшифрувати те, що сервер ще зберігає
Ваш пристрій
Пристрій співрозмовника
Сервер EION
Ключ тут
Зустрінемось о сьомій?
Ключа немає''',
'en': '''Yes, direct chats, groups and calls are end-to-end encrypted.
Encrypted
Direct chats and groups: text, photos, videos, voice messages, documents
Calls
Not encrypted
Channels: they are public and anyone can subscribe
Conversations with the assistant when it answers from our server
Groups with more than 255 devices or where someone has an outdated EION version
What the server sees
Who writes to whom and when, who is in which group
A file’s name and size, a voice message’s length
What is still missing
Verification codes: for now you cannot check for yourself that your contact’s key has not been swapped
An independent security audit
Forward secrecy: a stolen device key can decrypt what the server still stores
Your device
Your contact’s device
EION server
The key is here
Shall we meet at seven?
No key''',
'ru': '''Да, личные чаты, группы и звонки зашифрованы сквозным шифрованием.
Зашифровано
Личные чаты и группы: текст, фото, видео, голосовые, документы
Звонки
Не зашифровано
Каналы: они публичные, подписаться может кто угодно
Разговоры с ассистентом, когда он отвечает с сервера
Группы, где больше 255 устройств или у кого-то устаревшая версия EION
Что видит сервер
Кто кому пишет и когда, кто в какой группе
Имя и размер файла, длительность голосового
Чего ещё нет
Кодов проверки: пока вы не можете сами убедиться, что ключ собеседника не подменён
Независимого аудита безопасности
Прямой секретности: если украдут ключ устройства, им можно расшифровать то, что сервер ещё хранит
Ваше устройство
Устройство собеседника
Сервер EION
Ключ здесь
Встретимся в семь?
Ключа нет''',
'de': '''Ja, Einzelchats, Gruppen und Anrufe sind Ende-zu-Ende-verschlüsselt.
Verschlüsselt
Einzelchats und Gruppen: Text, Fotos, Videos, Sprachnachrichten, Dokumente
Anrufe
Nicht verschlüsselt
Kanäle: Sie sind öffentlich, jeder kann sie abonnieren
Gespräche mit dem Assistenten, wenn er über unseren Server antwortet
Gruppen mit mehr als 255 Geräten oder mit einer veralteten EION-Version bei einem Mitglied
Was der Server sieht
Wer wem wann schreibt und wer in welcher Gruppe ist
Name und Größe einer Datei, Länge einer Sprachnachricht
Was noch fehlt
Prüfcodes: Derzeit lässt sich nicht selbst prüfen, ob der Schlüssel eines Kontakts ausgetauscht wurde
Eine unabhängige Sicherheitsprüfung
Forward Secrecy: Mit einem gestohlenen Geräteschlüssel lässt sich entschlüsseln, was der Server noch speichert
Gerät des Absenders
Gerät des Empfängers
EION-Server
Der Schlüssel ist hier
Treffen wir uns um sieben?
Kein Schlüssel''',
'fr': '''Oui, les discussions privées, les groupes et les appels sont chiffrés de bout en bout.
Chiffré
Discussions privées et groupes : texte, photos, vidéos, messages vocaux, documents
Appels
Non chiffré
Les chaînes : elles sont publiques et tout le monde peut s’abonner
Les échanges avec l’assistant quand il répond depuis notre serveur
Les groupes de plus de 255 appareils ou dont un membre a une version obsolète d’EION
Ce que voit le serveur
Qui écrit à qui et quand, qui est dans quel groupe
Le nom et la taille d’un fichier, la durée d’un message vocal
Ce qui manque encore
Les codes de vérification : pour l’instant, vous ne pouvez pas vérifier vous-même que la clé de votre contact n’a pas été remplacée
Un audit de sécurité indépendant
La confidentialité persistante : une clé d’appareil volée permet de déchiffrer ce que le serveur conserve encore
Votre appareil
L’appareil de votre contact
Serveur EION
La clé est ici
On se voit à sept heures ?
Pas de clé''',
'es': '''Sí, los chats privados, los grupos y las llamadas están cifrados de extremo a extremo.
Cifrado
Chats privados y grupos: texto, fotos, vídeos, mensajes de voz, documentos
Llamadas
Sin cifrar
Los canales: son públicos y cualquiera puede suscribirse
Las conversaciones con el asistente cuando responde desde nuestro servidor
Los grupos con más de 255 dispositivos o donde alguien tiene una versión antigua de EION
Lo que ve el servidor
Quién escribe a quién y cuándo, quién está en cada grupo
El nombre y el tamaño de un archivo, la duración de un mensaje de voz
Lo que aún falta
Códigos de verificación: por ahora no se puede comprobar que no han cambiado la clave de un contacto
Una auditoría de seguridad independiente
Secreto hacia adelante: con una clave de dispositivo robada se puede descifrar lo que el servidor aún guarda
Dispositivo del remitente
Dispositivo del destinatario
Servidor de EION
La clave está aquí
¿Quedamos a las siete?
Sin clave''',
'it': '''Sì, le chat private, i gruppi e le chiamate sono crittografati end-to-end.
Crittografato
Chat private e gruppi: testo, foto, video, messaggi vocali, documenti
Chiamate
Non crittografato
I canali: sono pubblici e chiunque può iscriversi
Le conversazioni con l’assistente quando risponde dal nostro server
I gruppi con più di 255 dispositivi o in cui qualcuno ha una versione vecchia di EION
Cosa vede il server
Chi scrive a chi e quando, chi è in quale gruppo
Nome e dimensione di un file, durata di un messaggio vocale
Cosa manca ancora
I codici di verifica: per ora non è possibile controllare da sé che la chiave di un contatto non sia stata sostituita
Una verifica di sicurezza indipendente
La forward secrecy: con la chiave rubata di un dispositivo si può decifrare ciò che il server conserva ancora
Dispositivo del mittente
Dispositivo del destinatario
Server EION
La chiave è qui
Ci vediamo alle sette?
Nessuna chiave''',
'pt': '''Sim, as conversas privadas, os grupos e as chamadas têm criptografia de ponta a ponta.
Criptografado
Conversas privadas e grupos: texto, fotos, vídeos, mensagens de voz, documentos
Chamadas
Sem criptografia
Canais: são públicos e qualquer pessoa pode se inscrever
Conversas com o assistente quando ele responde pelo nosso servidor
Grupos com mais de 255 dispositivos ou em que alguém usa uma versão antiga do EION
O que o servidor vê
Quem escreve para quem e quando, quem está em cada grupo
Nome e tamanho do arquivo, duração da mensagem de voz
O que ainda falta
Códigos de verificação: por enquanto você não consegue conferir por conta própria se a chave do seu contato foi trocada
Uma auditoria de segurança independente
Sigilo de encaminhamento: com uma chave de dispositivo roubada, dá para decifrar o que o servidor ainda guarda
Seu dispositivo
Dispositivo do seu contato
Servidor do EION
A chave está aqui
Vamos nos ver às sete?
Sem chave''',
'pl': '''Tak, czaty prywatne, grupy i połączenia są szyfrowane end-to-end.
Zaszyfrowane
Czaty prywatne i grupy: tekst, zdjęcia, filmy, wiadomości głosowe, dokumenty
Połączenia
Niezaszyfrowane
Kanały: są publiczne i każdy może je subskrybować
Rozmowy z asystentem, gdy odpowiada z naszego serwera
Grupy, w których jest ponad 255 urządzeń albo ktoś ma przestarzałą wersję EION
Co widzi serwer
Kto do kogo pisze i kiedy, kto jest w której grupie
Nazwę i rozmiar pliku, długość wiadomości głosowej
Czego jeszcze nie ma
Kodów weryfikacyjnych: na razie nie możesz samodzielnie sprawdzić, czy klucz rozmówcy nie został podmieniony
Niezależnego audytu bezpieczeństwa
Utajniania z wyprzedzeniem: skradzionym kluczem urządzenia można odszyfrować to, co serwer jeszcze przechowuje
Twoje urządzenie
Urządzenie rozmówcy
Serwer EION
Klucz jest tutaj
Spotkamy się o siódmej?
Brak klucza''',
'nl': '''Ja, privéchats, groepen en gesprekken zijn end-to-end versleuteld.
Versleuteld
Privéchats en groepen: tekst, foto’s, video’s, spraakberichten, documenten
Gesprekken
Niet versleuteld
Kanalen: ze zijn openbaar en iedereen kan zich abonneren
Gesprekken met de assistent als die vanaf onze server antwoordt
Groepen met meer dan 255 apparaten of waar iemand een verouderde EION-versie heeft
Wat de server ziet
Wie wanneer aan wie schrijft en wie in welke groep zit
De naam en grootte van een bestand, de lengte van een spraakbericht
Wat er nog ontbreekt
Verificatiecodes: het is nu nog niet mogelijk om zelf te controleren of de sleutel van een contact is verwisseld
Een onafhankelijke beveiligingsaudit
Forward secrecy: met een gestolen apparaatsleutel is te ontsleutelen wat de server nog bewaart
Apparaat van de afzender
Apparaat van de ontvanger
EION-server
De sleutel is hier
Zien we elkaar om zeven uur?
Geen sleutel''',
'tr': '''Evet, özel sohbetler, gruplar ve aramalar uçtan uca şifrelidir.
Şifreli
Özel sohbetler ve gruplar: metin, fotoğraf, video, sesli mesaj, belge
Aramalar
Şifreli değil
Kanallar: herkese açıktır, isteyen abone olabilir
Sunucumuzdan yanıt verdiğinde asistanla konuşmalar
255’ten fazla cihazın olduğu veya birinin eski EION sürümü kullandığı gruplar
Sunucu ne görür
Kimin kime ne zaman yazdığını, kimin hangi grupta olduğunu
Dosyanın adını ve boyutunu, sesli mesajın süresini
Henüz olmayanlar
Doğrulama kodları: kişinin anahtarının değiştirilmediğini şimdilik kendiniz kontrol edemezsiniz
Bağımsız güvenlik denetimi
İleri gizlilik: çalınan bir cihaz anahtarıyla sunucuda hâlâ duranların şifresi çözülebilir
Sizin cihazınız
Karşı tarafın cihazı
EION sunucusu
Anahtar burada
Yedide buluşalım mı?
Anahtar yok''',
'ar': '''نعم، المحادثات الخاصة والمجموعات والمكالمات مشفّرة من طرف إلى طرف.
مشفّر
المحادثات الخاصة والمجموعات: النصوص والصور والفيديو والرسائل الصوتية والمستندات
المكالمات
غير مشفّر
القنوات: فهي عامة ويمكن لأي شخص الاشتراك فيها
المحادثات مع المساعد عندما يجيب من خادمنا
المجموعات التي تضم أكثر من 255 جهازًا أو يستخدم أحد أعضائها إصدارًا قديمًا من EION
ما يراه الخادم
من يكتب لمن ومتى، ومن في أي مجموعة
اسم الملف وحجمه ومدة الرسالة الصوتية
ما لا يتوفر بعد
رموز التحقق: لا يمكنك حاليًا التأكد بنفسك من أن مفتاح جهة الاتصال لم يُستبدل
تدقيق أمني مستقل
السرية الأمامية: إذا سُرق مفتاح جهاز، يمكن به فك تشفير ما لا يزال الخادم يحتفظ به
جهازك
جهاز الطرف الآخر
خادم EION
المفتاح هنا
نلتقي في السابعة؟
لا يوجد مفتاح''',
'hi': '''हाँ, निजी चैट, समूह और कॉल एंड-टू-एंड एन्क्रिप्टेड हैं।
एन्क्रिप्टेड
निजी चैट और समूह: टेक्स्ट, फ़ोटो, वीडियो, वॉइस मैसेज, दस्तावेज़
कॉल
एन्क्रिप्टेड नहीं
चैनल: ये सार्वजनिक हैं, कोई भी सदस्य बन सकता है
सहायक से बातचीत, जब वह हमारे सर्वर से जवाब देता है
ऐसे समूह जिनमें 255 से ज़्यादा डिवाइस हों या किसी के पास EION का पुराना संस्करण हो
सर्वर क्या देखता है
कौन किसे और कब लिखता है, कौन किस समूह में है
फ़ाइल का नाम और आकार, वॉइस मैसेज की अवधि
जो अभी नहीं है
सत्यापन कोड: अभी आप खुद जाँच नहीं सकते कि आपके संपर्क की कुंजी बदली तो नहीं गई
स्वतंत्र सुरक्षा ऑडिट
फ़ॉरवर्ड सीक्रेसी: चोरी हुई डिवाइस कुंजी से वह सब डिक्रिप्ट हो सकता है जो सर्वर पर अभी रखा है
आपका डिवाइस
सामने वाले का डिवाइस
EION सर्वर
कुंजी यहाँ है
सात बजे मिलें?
कुंजी नहीं है''',
'bn': '''হ্যাঁ, ব্যক্তিগত চ্যাট, গ্রুপ ও কল এন্ড-টু-এন্ড এনক্রিপ্টেড।
এনক্রিপ্টেড
ব্যক্তিগত চ্যাট ও গ্রুপ: লেখা, ছবি, ভিডিও, ভয়েস মেসেজ, নথি
কল
এনক্রিপ্টেড নয়
চ্যানেল: এগুলো সবার জন্য উন্মুক্ত, যে কেউ সাবস্ক্রাইব করতে পারে
সহকারীর সঙ্গে কথোপকথন, যখন সে আমাদের সার্ভার থেকে উত্তর দেয়
যেসব গ্রুপে ২৫৫টির বেশি ডিভাইস আছে বা কারও EION সংস্করণ পুরোনো
সার্ভার কী দেখে
কে কাকে কখন লেখে, কে কোন গ্রুপে আছে
ফাইলের নাম ও আকার, ভয়েস মেসেজের দৈর্ঘ্য
যা এখনো নেই
যাচাই কোড: আপনার পরিচিতের চাবি বদলে দেওয়া হয়েছে কি না, তা আপাতত নিজে যাচাই করতে পারবেন না
স্বাধীন নিরাপত্তা নিরীক্ষা
ফরওয়ার্ড সিক্রেসি: ডিভাইসের চাবি চুরি হলে সার্ভারে এখনও যা আছে তা ডিক্রিপ্ট করা যায়
আপনার ডিভাইস
অপর পক্ষের ডিভাইস
EION সার্ভার
কী এখানে
সাতটায় দেখা হবে?
কী নেই''',
'id': '''Ya, obrolan pribadi, grup, dan panggilan dienkripsi ujung ke ujung.
Terenkripsi
Obrolan pribadi dan grup: teks, foto, video, pesan suara, dokumen
Panggilan
Tidak terenkripsi
Kanal: bersifat publik dan siapa pun bisa berlangganan
Percakapan dengan asisten saat ia menjawab dari server kami
Grup dengan lebih dari 255 perangkat atau yang anggotanya memakai versi EION lama
Yang dilihat server
Siapa menulis kepada siapa dan kapan, siapa ada di grup mana
Nama dan ukuran file, durasi pesan suara
Yang belum ada
Kode verifikasi: untuk saat ini Anda belum bisa memeriksa sendiri apakah kunci kontak Anda telah ditukar
Audit keamanan independen
Forward secrecy: kunci perangkat yang dicuri dapat mendekripsi apa yang masih disimpan server
Perangkat Anda
Perangkat lawan bicara
Server EION
Kunci ada di sini
Ketemu jam tujuh?
Tidak ada kunci''',
'vi': '''Có, trò chuyện riêng, nhóm và cuộc gọi đều được mã hóa đầu cuối.
Được mã hóa
Trò chuyện riêng và nhóm: văn bản, ảnh, video, tin nhắn thoại, tài liệu
Cuộc gọi
Không mã hóa
Kênh: công khai, ai cũng có thể đăng ký
Trò chuyện với trợ lý khi trợ lý trả lời từ máy chủ của chúng tôi
Nhóm có hơn 255 thiết bị hoặc có người dùng phiên bản EION cũ
Máy chủ thấy gì
Ai nhắn cho ai và khi nào, ai ở nhóm nào
Tên và dung lượng tệp, độ dài tin nhắn thoại
Những gì chưa có
Mã xác minh: hiện bạn chưa thể tự kiểm tra xem khóa của người kia có bị tráo hay không
Kiểm toán bảo mật độc lập
Bảo mật chuyển tiếp: khóa thiết bị bị đánh cắp có thể giải mã những gì máy chủ còn lưu
Thiết bị của bạn
Thiết bị của người kia
Máy chủ EION
Khóa ở đây
Bảy giờ gặp nhau nhé?
Không có khóa''',
'tl': '''Oo, end-to-end encrypted ang mga pribadong chat, grupo at tawag.
Naka-encrypt
Mga pribadong chat at grupo: text, larawan, video, voice message, dokumento
Mga tawag
Hindi naka-encrypt
Mga channel: pampubliko ang mga ito at puwedeng mag-subscribe ang kahit sino
Mga usapan sa assistant kapag sumasagot ito mula sa aming server
Mga grupong may higit sa 255 device o may miyembrong luma ang bersyon ng EION
Ano ang nakikita ng server
Kung sino ang sumusulat kanino at kailan, at kung sino ang nasa aling grupo
Pangalan at laki ng file, haba ng voice message
Ano ang wala pa
Mga verification code: sa ngayon, hindi mo pa masusuri nang mag-isa kung napalitan ang key ng kausap mo
Independiyenteng security audit
Forward secrecy: gamit ang nanakaw na key ng device, made-decrypt ang nakaimbak pa sa server
Device mo
Device ng kausap mo
Server ng EION
Narito ang key
Kita tayo ng alas-siyete?
Walang key''',
'th': '''ใช่ แชทส่วนตัว กลุ่ม และการโทรเข้ารหัสจากต้นทางถึงปลายทาง
เข้ารหัส
แชทส่วนตัวและกลุ่ม: ข้อความ รูปภาพ วิดีโอ ข้อความเสียง เอกสาร
การโทร
ไม่เข้ารหัส
ช่อง: เป็นสาธารณะ ใครก็ติดตามได้
การสนทนากับผู้ช่วยเมื่อตอบจากเซิร์ฟเวอร์ของเรา
กลุ่มที่มีมากกว่า 255 อุปกรณ์ หรือมีคนใช้ EION เวอร์ชันเก่า
สิ่งที่เซิร์ฟเวอร์เห็น
ใครเขียนถึงใครและเมื่อไร ใครอยู่ในกลุ่มใด
ชื่อและขนาดไฟล์ ความยาวข้อความเสียง
สิ่งที่ยังไม่มี
รหัสยืนยัน: ตอนนี้คุณยังตรวจสอบเองไม่ได้ว่ากุญแจของคู่สนทนาถูกสับเปลี่ยนหรือไม่
การตรวจสอบความปลอดภัยโดยหน่วยงานอิสระ
Forward secrecy: หากกุญแจอุปกรณ์ถูกขโมย จะใช้ถอดรหัสสิ่งที่เซิร์ฟเวอร์ยังเก็บอยู่ได้
อุปกรณ์ของคุณ
อุปกรณ์ของคู่สนทนา
เซิร์ฟเวอร์ EION
กุญแจอยู่ที่นี่
เจอกันหนึ่งทุ่มไหม
ไม่มีกุญแจ''',
'ja': '''はい。個人チャット、グループ、通話はエンドツーエンドで暗号化されています。
暗号化されるもの
個人チャットとグループ：テキスト、写真、動画、音声メッセージ、書類
通話
暗号化されないもの
チャンネル：公開されており、誰でも登録できます
サーバーから回答するときのアシスタントとの会話
端末が 255 台を超えるグループや、古い EION を使う人がいるグループ
サーバーに見えるもの
誰が誰にいつ送ったか、誰がどのグループにいるか
ファイルの名前とサイズ、音声メッセージの長さ
まだないもの
照合コード：相手の鍵がすり替えられていないことを、今はご自身で確かめられません
第三者によるセキュリティ監査
前方秘匿性：端末の鍵が盗まれると、サーバーにまだ残っている内容を復号できてしまいます
あなたの端末
相手の端末
EION サーバー
鍵はここ
七時に会う？
鍵なし''',
'ko': '''네, 개인 채팅과 그룹, 통화는 종단간 암호화됩니다.
암호화됨
개인 채팅과 그룹: 텍스트, 사진, 동영상, 음성 메시지, 문서
통화
암호화되지 않음
채널: 공개되어 있으며 누구나 구독할 수 있습니다
서버에서 답할 때의 어시스턴트와의 대화
기기가 255대를 넘거나 누군가 오래된 EION 버전을 쓰는 그룹
서버가 보는 것
누가 누구에게 언제 쓰는지, 누가 어느 그룹에 있는지
파일 이름과 크기, 음성 메시지 길이
아직 없는 것
확인 코드: 상대의 키가 바뀌지 않았는지 지금은 직접 확인할 수 없습니다
독립적인 보안 감사
순방향 비밀성: 기기 키를 도난당하면 서버에 아직 남아 있는 내용을 복호화할 수 있습니다
내 기기
상대방 기기
EION 서버
키는 여기에
일곱 시에 볼까?
키 없음''',
'zh': '''是的，私聊、群组和通话都采用端到端加密。
已加密
私聊和群组：文字、照片、视频、语音消息、文档
通话
未加密
频道：公开，任何人都可以订阅
助手由我们的服务器回答时的对话
设备超过 255 台，或有人使用旧版 EION 的群组
服务器能看到什么
谁在何时给谁发消息，谁在哪个群组
文件名和大小，语音消息时长
目前还没有
密钥验证码：您暂时无法自行确认对方的密钥没有被调换
独立安全审计
前向保密：设备密钥一旦被盗，可用来解密服务器仍保存的内容
您的设备
对方的设备
EION 服务器
密钥在这里
七点见？
没有密钥''',
}
T = {}
for l, x in RAW.items():
    v = x.split('\n'); assert len(v) == len(K), (l, len(v)); assert '—' not in x
    T[l] = dict(zip(K, v))

if __name__ == '__main__':
    assert len(T) == 21
    R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'locales')
    for l, t in T.items():
        p = os.path.join(R, l + '.json'); d = json.load(open(p, encoding='utf-8'))
        for k in K: d['enc_' + k] = t[k]
        c = '：' if l in ('ja', 'zh') else ' :' if l == 'fr' else ':'
        ul = lambda h, *i: f'<p><b>{t[h]}{c}</b></p><ul>' + ''.join(f'<li>{t[k]}</li>' for k in i) + '</ul>'
        d['faq'][2]['a'] = f"<p>{t['lead']}</p>" + ul('yes', 'yes1', 'yes2') + ul('no', 'no1', 'no2', 'no3') + ul('todo', 'todo1', 'todo2', 'todo3') + f'<p><a href="/security/">{d["hero_how"]}</a></p>'
        a = d['faq'][1]['a']
        if '<a' not in a:   # «Так.» беремо з давнішої відповіді
            yes = re.match(r'[^.。!।]+[.。!।]', a).group(0) if l != 'th' else 'ฟรี'
            d['faq'][1]['a'] = f'<p>{yes} {d["paid_lead"]}</p><p><a href="/pricing/">{d["tok_all_prices"]}</a></p>'
        open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
        print(l, d['faq'][1]['a'][:75])

    # Схема на /security/: українською й англійською в самій сторінці, решту мов підставляє service.js за data-enc
    LOCK = '<path d="M7 11V8a5 5 0 0 1 10 0v3M5 11h14v10H5z"/>'
    OPEN = '<path d="M7 11V8a5 5 0 0 1 9.6-2M5 11h14v10H5z"/>'
    EYE = '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>'
    TIME = '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'
    PHONE = '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>'
    SRV = '<rect x="3" y="4" width="18" height="7" rx="1.5"/><rect x="3" y="13" width="18" height="7" rx="1.5"/><path d="M7 7.500h.01M7 16.500h.01"/>'
    svg = lambda p: f'<svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'
    F = os.path.join(R, '..', 'security', 'index.html'); s = open(F, encoding='utf-8').read()
    for l in ('uk', 'en'):
        e = lambda k, tag='span', c='': f'<{tag}{c} data-enc="{k}">{T[l][k]}</{tag}>'
        node = lambda i, t, b, k, c='': f'<div class="enc-node{c}">{svg(i)}{e(t, "b")}<div class="enc-msg">{b}</div>{e(k, "small")}</div>'
        arrow = '<div class="enc-arrow" aria-hidden="true">→</div>'
        cipher = '<code dir="ltr" aria-hidden="true">q7Xv 2mZk 9Hc4 tR1w</code>'
        card = lambda c, i, t, *li: f'<div class="enc-card {c}">{svg(i)}{e(t, "h2")}<ul>' + ''.join(e(k, 'li') for k in li) + '</ul></div>'
        h = ('<div class="enc"><div class="enc-flow">' + node(PHONE, 'you', e('msg'), 'key') + arrow + node(SRV, 'server', cipher, 'cipher', ' enc-mid') + arrow + node(PHONE, 'peer', e('msg'), 'key')
             + '</div><div class="enc-cards">' + card('ok', LOCK, 'yes', 'yes1', 'yes2') + card('no', OPEN, 'no', 'no1', 'no2', 'no3') + card('', EYE, 'srv', 'srv1', 'srv2') + card('', TIME, 'todo', 'todo1', 'todo2', 'todo3') + '</div></div>')
        s, n = re.subn(rf'<!--enc-{l}-->.*?<!--/enc-->', lambda m: f'<!--enc-{l}-->{h}<!--/enc-->', s, flags=re.S); assert n == 1, l
    open(F, 'w', encoding='utf-8').write(s)
