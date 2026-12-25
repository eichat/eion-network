# Приклад розмови в плитці «AI-асистент» на головній. Після правок: python3 tools/ai-texts.py && python3 tools/build-lang-pages.py
import json, os
T = {
'uk': ('Напиши коротке привітання подрузі з днем народження', 'З днем народження! Нехай рік принесе теплі зустрічі, добрі новини й багато сміху 🎉'),
'en': ('Write a short birthday message for a friend', 'Happy birthday! May the year bring warm meetings, good news and plenty of laughter 🎉'),
'ru': ('Напиши короткое поздравление подруге с днём рождения', 'С днём рождения! Пусть год принесёт тёплые встречи, хорошие новости и много смеха 🎉'),
'de': ('Schreib einen kurzen Geburtstagsgruß für eine Freundin', 'Alles Gute zum Geburtstag! Das neue Jahr bringe dir schöne Begegnungen, gute Nachrichten und viel Lachen 🎉'),
'fr': ('Écris un court message d’anniversaire pour une amie', 'Joyeux anniversaire ! Que cette année t’apporte de belles rencontres, de bonnes nouvelles et beaucoup de rires 🎉'),
'es': ('Escribe una felicitación corta de cumpleaños para una amiga', '¡Feliz cumpleaños! Que este año te traiga bonitos encuentros, buenas noticias y muchas risas 🎉'),
'it': ('Scrivi un breve augurio di compleanno per un’amica', 'Buon compleanno! Che quest’anno ti porti begli incontri, buone notizie e tante risate 🎉'),
'pt': ('Escreva uma mensagem curta de aniversário para uma amiga', 'Feliz aniversário! Que este ano traga bons encontros, boas notícias e muitas risadas 🎉'),
'pl': ('Napisz krótkie życzenia urodzinowe dla przyjaciółki', 'Wszystkiego najlepszego! Niech ten rok przyniesie ciepłe spotkania, dobre wieści i dużo śmiechu 🎉'),
'nl': ('Schrijf een korte verjaardagswens voor een vriendin', 'Gefeliciteerd! Dat dit jaar je mooie ontmoetingen, goed nieuws en veel plezier mag brengen 🎉'),
'tr': ('Bir arkadaşım için kısa bir doğum günü mesajı yaz', 'Doğum günün kutlu olsun! Yeni yaşın sıcak buluşmalar, güzel haberler ve bol kahkaha getirsin 🎉'),
'ar': ('اكتب تهنئة قصيرة لصديقة بعيد ميلادها', 'عيد ميلاد سعيد! أتمنى أن يحمل لك هذا العام لقاءات دافئة وأخبارًا سارّة وكثيرًا من الضحك 🎉'),
'hi': ('दोस्त के लिए जन्मदिन का छोटा सा संदेश लिखो', 'जन्मदिन मुबारक! यह साल प्यारी मुलाकातें, अच्छी खबरें और ढेर सारी हँसी लाए 🎉'),
'bn': ('বন্ধুর জন্মদিনের জন্য ছোট একটি শুভেচ্ছা লেখো', 'শুভ জন্মদিন! নতুন বছরটি সুন্দর সাক্ষাৎ, ভালো খবর আর অনেক হাসি নিয়ে আসুক 🎉'),
'id': ('Tulis ucapan ulang tahun singkat untuk teman', 'Selamat ulang tahun! Semoga tahun ini membawa pertemuan hangat, kabar baik, dan banyak tawa 🎉'),
'vi': ('Viết lời chúc sinh nhật ngắn cho một người bạn', 'Chúc mừng sinh nhật! Chúc bạn một năm nhiều cuộc gặp ấm áp, tin vui và thật nhiều tiếng cười 🎉'),
'tl': ('Sumulat ng maikling pagbati sa kaarawan ng kaibigan', 'Maligayang kaarawan! Nawa’y maghatid ang taong ito ng masasayang pagkikita, magandang balita at maraming tawanan 🎉'),
'th': ('เขียนคำอวยพรวันเกิดสั้น ๆ ให้เพื่อน', 'สุขสันต์วันเกิด! ขอให้ปีนี้มีแต่การพบเจอที่อบอุ่น ข่าวดี และเสียงหัวเราะ 🎉'),
'ja': ('友だちへの短い誕生日メッセージを書いて', 'お誕生日おめでとう！すてきな出会いとうれしい知らせ、たくさんの笑顔にあふれる一年になりますように 🎉'),
'ko': ('친구에게 보낼 짧은 생일 축하 메시지를 써 줘', '생일 축하해! 올 한 해 따뜻한 만남과 좋은 소식, 웃음이 가득하길 바라 🎉'),
'zh': ('给朋友写一段简短的生日祝福', '生日快乐！愿新的一岁有温暖的相聚、好消息和许多欢笑 🎉'),
}
assert len(T) == 21
R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'locales')
for l, (q, a) in T.items():
    p = os.path.join(R, l + '.json'); d = json.load(open(p, encoding='utf-8'))
    d['ai_q'], d['ai_a'] = q, a
    open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
