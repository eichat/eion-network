# Тексти сторінки гри (/dome/, /uk/dome/ …). Один рядок = один ключ, порядок як у K. Назви місць - ті самі, що в застосунку.
K = 'seo_t seo_d day night fight_t fight_p step fist aim st_t bra bra_p sho sho_p mag mag_p city_t shop bar fort work dump arena tower yard look_t look_p path_t p1 gua gua_p p2 q1 a1 q2 a2 more'.split()
PLACES = 'zone1 zone2 shop bar fort work dump arena tower yard'.split()
RAW = {
'uk': ('Нетрі|Промзона|Магазин|Наливайка|Ворожка|Майстерня|Смітник|Арена|Вежа банд|Звалище металу', '''КУПОЛ - покрокова бойова гра в месенджері EION
Безкоштовна рольова гра всередині EION: покрокові бої, зброя, магія, банди й місто під куполом. Для Android і Linux.
День
Ніч
Тут перемагає хитріший
Ходите по черзі, і кожна дія коштує очок. Підійти й ударити, відступити за завал чи кинути каменюку здалеку? Очок на все не вистачить.
крок
удар кулаком
прицільний удар
Ким станете ви
Боєць
Сила й витривалість. Підходить упритул і б'є боляче.
Стрілець
Спритність і точність. Тримає відстань і дістає здалеку.
Маг
Інтелект і закляття. Засліплює, лякає та лікує своїх.
Заходьте, вас уже чекають
Зброя, одяг і господар, з яким краще не торгуватися.
Чай після бійки, балачки й пошук суперника.
Навчить заклять, якщо вистачить розуму.
Зі старого мотлоху тут роблять корисні речі.
Хтось викинув, а вам згодиться.
Група на групу або всі проти всіх.
Прапори банд, рейтинги й той, хто все вирішує.
Брухт, мідь, а інколи й справжня знахідка.
Вийдіть у бій козаком, самураєм чи лицарем
Десятки образів з різних країн. Вони міняють лише вигляд і не дають переваги в бою.
Від новачка до власної банди
Слабенький боєць, перші бійки з ботами й щурами, перші речі зі смітника.
Вартовий
Стереже кожен новий рівень. Здолали його - ідете далі.
З 9-го рівня: Арена, амулети та банди з власним прапором і чатом.
Гра справді безкоштовна?
Так. Речі й закляття купують за кредити, а кредити заробляють у грі: перемогами, знахідками, новими рівнями. Якщо кредитів бракує, можна заплатити монетами EION, але це не обов'язково.
З ким тут битися?
З ботами й щурами, з друзями або з іншими гравцями. Подайте заявку на бій і зачекайте суперника в Наливайці.
Більше про гру'''),
'ru': ('Трущобы|Промзона|Магазин|Наливайка|Гадалка|Мастерская|Свалка|Арена|Башня банд|Свалка металла', '''КУПОЛ - пошаговая боевая игра в мессенджере EION
Бесплатная ролевая игра внутри EION: пошаговые бои, оружие, магия, банды и город под куполом. Для Android и Linux.
День
Ночь
Здесь побеждает хитрейший
Ходите по очереди, и каждое действие стоит очков. Подойти и ударить, отступить за завал или бросить камень издалека? Очков на всё не хватит.
шаг
удар кулаком
прицельный удар
Кем станете вы
Боец
Сила и выносливость. Подходит вплотную и бьёт больно.
Стрелок
Ловкость и точность. Держит дистанцию и достаёт издалека.
Маг
Интеллект и заклинания. Ослепляет, пугает и лечит своих.
Заходите, вас уже ждут
Оружие, одежда и хозяин, с которым лучше не торговаться.
Чай после драки, болтовня и поиск соперника.
Научит заклинаниям, если хватит ума.
Из старого хлама здесь делают полезные вещи.
Кто-то выбросил, а вам пригодится.
Группа на группу или все против всех.
Флаги банд, рейтинги и тот, кто всё решает.
Лом, медь, а иногда и настоящая находка.
Выходите на бой казаком, самураем или рыцарем
Десятки образов из разных стран. Они меняют только внешность и не дают преимущества в бою.
От новичка до своей банды
Слабенький боец, первые драки с ботами и крысами, первые вещи со свалки.
Страж
Стережёт каждый новый уровень. Победили его - идёте дальше.
С 9-го уровня: Арена, амулеты и банды со своим флагом и чатом.
Игра правда бесплатная?
Да. Вещи и заклинания покупают за кредиты, а кредиты зарабатывают в игре: победами, находками, новыми уровнями. Если кредитов не хватает, можно заплатить монетами EION, но это не обязательно.
С кем здесь драться?
С ботами и крысами, с друзьями или с другими игроками. Подайте заявку на бой и подождите соперника в Наливайке.
Подробнее об игре'''),
'en': ('Slums|Industrial zone|Shop|Dive Bar|Fortune-Teller|Workshop|Dump|Arena|Gang Tower|Scrap yard', '''DOME: a turn-based fighting game inside EION
A free role-playing game inside the EION messenger: turn-based fights, weapons, magic, gangs and a city under a dome. For Android and Linux.
Day
Night
Here the cunning win
You take turns, and every action costs points. Step in and strike, fall back behind the rubble or throw a rock from afar? You won’t have enough points for everything.
step
punch
aimed punch
Who will you become
Brawler
Strength and endurance. Gets up close and hits hard.
Shooter
Agility and precision. Keeps a distance and strikes from afar.
Mage
Intellect and spells. Blinds and scares enemies, heals allies.
Come in, they’re expecting you
Weapons, clothes and an owner you’d better not haggle with.
Tea after a brawl, small talk and new opponents.
Teaches you spells, if you’re clever enough.
Old junk becomes something useful here.
Someone threw it out, you’ll find a use for it.
Group against group, or everyone for themselves.
Gang flags, rankings and the man who decides everything.
Scrap, copper and sometimes a real find.
Fight as a Cossack, a samurai or a knight
Dozens of looks from different countries. They change only your appearance and give no advantage in a fight.
From rookie to a gang of your own
A weak fighter, first brawls with bots and rats, first gear from the dump.
The Guardian
Guards every new level. Beat him and move on.
From level 9: the Arena, amulets and gangs with their own flag and chat.
Is the game really free?
Yes. Gear and spells are bought with credits, and credits are earned in the game: by winning, finding things and levelling up. If you’re short of credits you can pay with EION coins, but you don’t have to.
Who do I fight?
Bots and rats, friends or other players. Post a challenge and wait for an opponent in the Dive Bar.
More about the game'''),
'de': ('Slums|Industriegebiet|Laden|Kneipe|Wahrsagerin|Werkstatt|Müllkippe|Arena|Bandenturm|Schrottplatz', '''KUPPEL: rundenbasiertes Kampfspiel im Messenger EION
Kostenloses Rollenspiel in EION: rundenbasierte Kämpfe, Waffen, Magie, Banden und eine Stadt unter der Kuppel. Für Android und Linux.
Tag
Nacht
Hier gewinnt, wer schlauer ist
Ihr zieht abwechselnd, und jede Aktion kostet Punkte. Rangehen und zuschlagen, hinter die Trümmer zurückweichen oder aus der Ferne einen Stein werfen? Für alles reichen die Punkte nicht.
Schritt
Faustschlag
gezielter Schlag
Wer willst du sein
Schläger
Stärke und Ausdauer. Geht nah ran und schlägt hart zu.
Schütze
Geschick und Genauigkeit. Hält Abstand und trifft aus der Ferne.
Magier
Intelligenz und Zauber. Blendet und erschreckt Gegner, heilt Verbündete.
Komm rein, du wirst schon erwartet
Waffen, Kleidung und ein Besitzer, mit dem man besser nicht feilscht.
Tee nach der Prügelei, Geplauder und neue Gegner.
Bringt dir Zauber bei, wenn du klug genug bist.
Aus altem Kram wird hier etwas Nützliches.
Jemand hat es weggeworfen, du kannst es brauchen.
Gruppe gegen Gruppe oder jeder gegen jeden.
Bandenflaggen, Ranglisten und der Mann, der alles entscheidet.
Schrott, Kupfer und manchmal ein echter Fund.
Kämpfe als Kosak, Samurai oder Ritter
Dutzende Kostüme aus verschiedenen Ländern. Sie ändern nur das Aussehen und bringen keinen Vorteil im Kampf.
Vom Neuling zur eigenen Bande
Ein schwacher Kämpfer, erste Prügeleien mit Bots und Ratten, erste Sachen von der Müllkippe.
Der Wächter
Er bewacht jede neue Stufe. Besiege ihn und es geht weiter.
Ab Stufe 9: Arena, Amulette und Banden mit eigener Flagge und eigenem Chat.
Ist das Spiel wirklich kostenlos?
Ja. Ausrüstung und Zauber kaufst du mit Credits, und die verdienst du im Spiel: durch Siege, Funde und neue Stufen. Fehlen dir Credits, kannst du mit EION-Münzen zahlen, musst es aber nicht.
Gegen wen kämpfe ich?
Gegen Bots und Ratten, Freunde oder andere Spieler. Stelle eine Herausforderung ein und warte in der Kneipe auf einen Gegner.
Mehr über das Spiel'''),
'fr': ('Bas-fonds|Zone industrielle|Boutique|Troquet|Voyante|Atelier|Décharge|Arène|Tour des gangs|Casse', '''DÔME : jeu de combat au tour par tour dans EION
Un jeu de rôle gratuit dans la messagerie EION : combats au tour par tour, armes, magie, gangs et une ville sous un dôme. Pour Android et Linux.
Jour
Nuit
Ici, c’est le plus malin qui gagne
Chacun joue à son tour et chaque action coûte des points. Avancer et frapper, se replier derrière les gravats ou lancer une pierre de loin ? Vous n’aurez pas assez de points pour tout.
pas
coup de poing
coup ciblé
Qui allez-vous devenir
Bagarreur
Force et endurance. Il s’approche et frappe fort.
Tireur
Agilité et précision. Il garde ses distances et touche de loin.
Mage
Intelligence et sorts. Il aveugle, effraie et soigne les siens.
Entrez, on vous attend
Des armes, des vêtements et un patron avec qui mieux vaut ne pas marchander.
Un thé après la bagarre, des discussions et de nouveaux adversaires.
Elle vous apprendra des sorts, si vous êtes assez malin.
Ici, les vieilleries deviennent utiles.
Quelqu’un l’a jeté, vous en ferez quelque chose.
Groupe contre groupe ou chacun pour soi.
Drapeaux des gangs, classements et l’homme qui décide de tout.
De la ferraille, du cuivre et parfois une vraie trouvaille.
Combattez en cosaque, en samouraï ou en chevalier
Des dizaines de tenues de différents pays. Elles ne changent que l’apparence et ne donnent aucun avantage au combat.
De débutant à chef de gang
Un combattant faible, les premières bagarres contre des bots et des rats, les premiers objets de la décharge.
Le Gardien
Il garde chaque nouveau niveau. Battez-le et continuez.
Dès le niveau 9 : l’Arène, les amulettes et les gangs avec leur drapeau et leur chat.
Le jeu est-il vraiment gratuit ?
Oui. L’équipement et les sorts s’achètent en crédits, et les crédits se gagnent en jouant : victoires, trouvailles, nouveaux niveaux. S’il vous en manque, vous pouvez payer en pièces EION, mais ce n’est pas obligatoire.
Contre qui se bat-on ?
Des bots et des rats, des amis ou d’autres joueurs. Lancez un défi et attendez un adversaire au Troquet.
En savoir plus sur le jeu'''),
'es': ('Barrios bajos|Zona industrial|Tienda|Taberna|Adivina|Taller|Vertedero|Arena|Torre de bandas|Desguace', '''CÚPULA: juego de combate por turnos dentro de EION
Un juego de rol gratis dentro del mensajero EION: combates por turnos, armas, magia, bandas y una ciudad bajo una cúpula. Para Android y Linux.
Día
Noche
Aquí gana el más astuto
Se juega por turnos y cada acción cuesta puntos. ¿Acercarte y golpear, retirarte tras los escombros o lanzar una piedra desde lejos? No tendrás puntos para todo.
paso
puñetazo
golpe dirigido
En quién te convertirás
Luchador
Fuerza y resistencia. Se acerca y pega fuerte.
Tirador
Agilidad y precisión. Guarda la distancia y acierta de lejos.
Mago
Inteligencia y hechizos. Ciega y asusta al rival, cura a los suyos.
Pasa, te están esperando
Armas, ropa y un dueño con el que es mejor no regatear.
Té después de la pelea, charla y nuevos rivales.
Te enseñará hechizos, si eres lo bastante listo.
Aquí los trastos viejos se vuelven útiles.
Alguien lo tiró y a ti te servirá.
Grupo contra grupo o todos contra todos.
Banderas de las bandas, clasificaciones y quien lo decide todo.
Chatarra, cobre y a veces un verdadero hallazgo.
Lucha como cosaco, samurái o caballero
Decenas de trajes de distintos países. Solo cambian el aspecto y no dan ventaja en el combate.
De novato a tener tu propia banda
Un luchador débil, las primeras peleas con bots y ratas, las primeras cosas del vertedero.
El Guardián
Vigila cada nuevo nivel. Véncelo y sigue adelante.
Desde el nivel 9: la Arena, amuletos y bandas con su propia bandera y chat.
¿El juego es gratis de verdad?
Sí. El equipo y los hechizos se compran con créditos, y los créditos se ganan jugando: con victorias, hallazgos y nuevos niveles. Si te faltan, puedes pagar con monedas EION, pero no es obligatorio.
¿Contra quién se lucha?
Contra bots y ratas, amigos u otros jugadores. Publica un desafío y espera rival en la Taberna.
Más sobre el juego'''),
'it': ('Bassifondi|Zona industriale|Negozio|Bettola|Indovina|Officina|Discarica|Arena|Torre delle bande|Sfasciacarrozze', '''CUPOLA: gioco di combattimento a turni dentro EION
Un gioco di ruolo gratuito dentro il messenger EION: combattimenti a turni, armi, magia, bande e una città sotto una cupola. Per Android e Linux.
Giorno
Notte
Qui vince il più furbo
Si gioca a turni e ogni azione costa punti. Avvicinarsi e colpire, ritirarsi dietro le macerie o lanciare una pietra da lontano? I punti non bastano per tutto.
passo
pugno
colpo mirato
Chi diventerai
Lottatore
Forza e resistenza. Si avvicina e colpisce duro.
Tiratore
Agilità e precisione. Tiene le distanze e colpisce da lontano.
Mago
Intelletto e incantesimi. Acceca e spaventa i nemici, cura i compagni.
Entra, ti stanno aspettando
Armi, vestiti e un padrone con cui è meglio non contrattare.
Un tè dopo la rissa, due chiacchiere e nuovi avversari.
Ti insegna gli incantesimi, se sei abbastanza sveglio.
Qui le cianfrusaglie diventano utili.
Qualcuno l’ha buttato, a te servirà.
Gruppo contro gruppo o tutti contro tutti.
Bandiere delle bande, classifiche e chi decide tutto.
Rottami, rame e a volte una vera scoperta.
Combatti da cosacco, samurai o cavaliere
Decine di costumi da diversi paesi. Cambiano solo l’aspetto e non danno vantaggi in combattimento.
Da novellino a una banda tutta tua
Un combattente debole, le prime risse con bot e ratti, i primi oggetti dalla discarica.
Il Guardiano
Sorveglia ogni nuovo livello. Battilo e vai avanti.
Dal livello 9: l’Arena, gli amuleti e le bande con bandiera e chat proprie.
Il gioco è davvero gratuito?
Sì. Equipaggiamento e incantesimi si comprano con i crediti, e i crediti si guadagnano giocando: vittorie, ritrovamenti, nuovi livelli. Se non bastano puoi pagare con le monete EION, ma non è obbligatorio.
Contro chi si combatte?
Contro bot e ratti, amici o altri giocatori. Lancia una sfida e aspetta un avversario nella Bettola.
Scopri di più sul gioco'''),
'pt': ('Favela|Zona industrial|Loja|Boteco|Cartomante|Oficina|Lixão|Arena|Torre das gangues|Ferro-velho', '''CÚPULA: jogo de luta por turnos dentro do EION
Um RPG gratuito dentro do mensageiro EION: lutas por turnos, armas, magia, gangues e uma cidade sob uma cúpula. Para Android e Linux.
Dia
Noite
Aqui vence o mais esperto
Cada um joga na sua vez, e toda ação custa pontos. Chegar perto e bater, recuar para trás dos escombros ou jogar uma pedra de longe? Não há pontos para tudo.
passo
soco
golpe mirado
Quem você vai ser
Lutador
Força e resistência. Chega perto e bate forte.
Atirador
Agilidade e precisão. Mantém distância e acerta de longe.
Mago
Inteligência e feitiços. Cega e assusta o inimigo, cura os aliados.
Entre, já estão esperando você
Armas, roupas e um dono com quem é melhor não pechinchar.
Chá depois da briga, conversa e novos adversários.
Ensina feitiços, se você for esperto o bastante.
Aqui a tralha velha vira coisa útil.
Alguém jogou fora, mas para você vai servir.
Grupo contra grupo ou todos contra todos.
Bandeiras das gangues, rankings e quem decide tudo.
Sucata, cobre e, às vezes, um verdadeiro achado.
Lute como cossaco, samurai ou cavaleiro
Dezenas de visuais de vários países. Eles só mudam a aparência e não dão vantagem na luta.
De novato à sua própria gangue
Um lutador fraco, as primeiras brigas com bots e ratos, os primeiros itens do lixão.
O Guardião
Ele guarda cada novo nível. Vença e siga em frente.
A partir do nível 9: a Arena, amuletos e gangues com bandeira e chat próprios.
O jogo é mesmo gratuito?
Sim. Itens e feitiços são comprados com créditos, e os créditos se ganham jogando: vitórias, achados, novos níveis. Se faltarem créditos, dá para pagar com moedas EION, mas não é obrigatório.
Contra quem eu luto?
Contra bots e ratos, amigos ou outros jogadores. Publique um desafio e espere um adversário no Boteco.
Mais sobre o jogo'''),
'pl': ('Slumsy|Strefa przemysłowa|Sklep|Knajpa|Wróżka|Warsztat|Wysypisko|Arena|Wieża gangów|Złomowisko', '''KOPUŁA: turowa gra walki w komunikatorze EION
Darmowa gra fabularna w EION: turowe walki, broń, magia, gangi i miasto pod kopułą. Na Androida i Linuksa.
Dzień
Noc
Tu wygrywa sprytniejszy
Gracie na zmianę, a każda akcja kosztuje punkty. Podejść i uderzyć, cofnąć się za gruzy czy rzucić kamieniem z daleka? Na wszystko punktów nie starczy.
krok
cios pięścią
cios mierzony
Kim się staniesz
Zabijaka
Siła i wytrzymałość. Podchodzi blisko i bije mocno.
Strzelec
Zręczność i celność. Trzyma dystans i trafia z daleka.
Mag
Intelekt i zaklęcia. Oślepia i straszy wrogów, leczy swoich.
Wejdź, już na ciebie czekają
Broń, ubrania i właściciel, z którym lepiej się nie targować.
Herbata po bójce, pogawędki i nowi przeciwnicy.
Nauczy cię zaklęć, jeśli starczy ci rozumu.
Ze starych gratów powstają tu przydatne rzeczy.
Ktoś wyrzucił, a tobie się przyda.
Grupa na grupę albo wszyscy przeciw wszystkim.
Flagi gangów, rankingi i ten, kto o wszystkim decyduje.
Złom, miedź, a czasem prawdziwe znalezisko.
Walcz jako Kozak, samuraj albo rycerz
Dziesiątki strojów z różnych krajów. Zmieniają tylko wygląd i nie dają przewagi w walce.
Od nowicjusza do własnego gangu
Słaby wojownik, pierwsze bójki z botami i szczurami, pierwsze rzeczy z wysypiska.
Strażnik
Pilnuje każdego nowego poziomu. Pokonaj go i idź dalej.
Od 9. poziomu: Arena, amulety i gangi z własną flagą i czatem.
Czy gra naprawdę jest darmowa?
Tak. Rzeczy i zaklęcia kupuje się za kredyty, a kredyty zdobywa się w grze: za zwycięstwa, znaleziska i nowe poziomy. Jeśli ich brakuje, można zapłacić monetami EION, ale nie trzeba.
Z kim się tu walczy?
Z botami i szczurami, ze znajomymi albo z innymi graczami. Zgłoś walkę i poczekaj na przeciwnika w Knajpie.
Więcej o grze'''),
'nl': ('Sloppenwijk|Industrieterrein|Winkel|Kroeg|Waarzegster|Werkplaats|Vuilnisbelt|Arena|Bendetoren|Schroothoop', '''KOEPEL: beurtelings vechtspel in de messenger EION
Een gratis rollenspel in EION: gevechten om de beurt, wapens, magie, bendes en een stad onder een koepel. Voor Android en Linux.
Dag
Nacht
Hier wint de slimste
Jullie zijn om de beurt en elke actie kost punten. Erop af en slaan, je terugtrekken achter het puin of van veraf een steen gooien? Voor alles heb je niet genoeg punten.
stap
vuistslag
gerichte slag
Wie word jij
Vechter
Kracht en uithoudingsvermogen. Komt dichtbij en slaat hard.
Schutter
Behendigheid en precisie. Houdt afstand en raakt van veraf.
Magiër
Intellect en spreuken. Verblindt en verjaagt vijanden, geneest vrienden.
Kom binnen, ze wachten al op je
Wapens, kleding en een eigenaar met wie je beter niet afdingt.
Thee na het vechten, een praatje en nieuwe tegenstanders.
Leert je spreuken, als je slim genoeg bent.
Van oude rommel maken ze hier iets nuttigs.
Iemand gooide het weg, jij kunt het gebruiken.
Groep tegen groep of ieder voor zich.
Bendevlaggen, ranglijsten en de man die alles beslist.
Schroot, koper en soms een echte vondst.
Vecht als kozak, samoerai of ridder
Tientallen outfits uit verschillende landen. Ze veranderen alleen je uiterlijk en geven geen voordeel in een gevecht.
Van groentje tot je eigen bende
Een zwakke vechter, de eerste gevechten met bots en ratten, de eerste spullen van de vuilnisbelt.
De Wachter
Bewaakt elk nieuw niveau. Versla hem en ga verder.
Vanaf niveau 9: de Arena, amuletten en bendes met een eigen vlag en chat.
Is het spel echt gratis?
Ja. Spullen en spreuken koop je met credits, en credits verdien je in het spel: met overwinningen, vondsten en nieuwe niveaus. Kom je tekort, dan kun je met EION-munten betalen, maar dat hoeft niet.
Tegen wie vecht ik?
Tegen bots en ratten, vrienden of andere spelers. Plaats een uitdaging en wacht in de Kroeg op een tegenstander.
Meer over het spel'''),
'tr': ('Varoşlar|Sanayi bölgesi|Mağaza|Meyhane|Falcı|Atölye|Çöplük|Arena|Çete kulesi|Hurdalık', '''KUBBE: EION içinde sıra tabanlı dövüş oyunu
EION mesajlaşma uygulamasında ücretsiz rol yapma oyunu: sıra tabanlı dövüşler, silahlar, büyü, çeteler ve kubbe altında bir şehir. Android ve Linux için.
Gündüz
Gece
Burada kurnaz olan kazanır
Sırayla oynanır ve her hareket puan harcar. Yaklaşıp vurmak mı, molozların arkasına çekilmek mi, yoksa uzaktan taş atmak mı? Puanın hepsine yetmez.
adım
yumruk
nişanlı yumruk
Sen kim olacaksın
Dövüşçü
Güç ve dayanıklılık. Yaklaşır ve sert vurur.
Nişancı
Çeviklik ve isabet. Mesafeyi korur, uzaktan vurur.
Büyücü
Zekâ ve büyüler. Düşmanı kör eder, korkutur; dostları iyileştirir.
İçeri gel, seni bekliyorlar
Silahlar, giysiler ve pazarlık etmesen iyi olacak bir dükkân sahibi.
Kavgadan sonra çay, sohbet ve yeni rakipler.
Yeterince zekiysen sana büyü öğretir.
Eski ıvır zıvır burada işe yarar hâle gelir.
Biri atmış, senin işine yarar.
Grup gruba ya da herkes herkese karşı.
Çete bayrakları, sıralamalar ve her şeye karar veren adam.
Hurda, bakır ve bazen gerçek bir buluntu.
Kazak, samuray ya da şövalye olarak dövüş
Farklı ülkelerden onlarca kıyafet. Yalnızca görünüşü değiştirir, dövüşte üstünlük sağlamaz.
Acemilikten kendi çetene
Zayıf bir dövüşçü, botlar ve farelerle ilk kavgalar, çöplükten ilk eşyalar.
Bekçi
Her yeni seviyeyi o korur. Onu yen ve yoluna devam et.
9. seviyeden itibaren: Arena, muskalar ve kendi bayrağı ile sohbeti olan çeteler.
Oyun gerçekten ücretsiz mi?
Evet. Eşyalar ve büyüler krediyle alınır; kredi de oyunda kazanılır: galibiyetlerle, buluntularla, yeni seviyelerle. Kredin yetmezse EION parasıyla ödeyebilirsin ama zorunlu değil.
Kiminle dövüşülür?
Botlar ve farelerle, arkadaşlarınla ya da diğer oyuncularla. Dövüş ilanı ver ve rakibini Meyhane’de bekle.
Oyun hakkında daha fazlası'''),
'ar': ('الأحياء الفقيرة|المنطقة الصناعية|المتجر|المقهى|العرّافة|الورشة|المكبّ|الحلبة|برج العصابات|ساحة الخردة', '''القبة: لعبة قتال بالأدوار داخل EION
لعبة أدوار مجانية داخل تطبيق المراسلة EION: معارك بالأدوار وأسلحة وسحر وعصابات ومدينة تحت القبة. لأجهزة Android وLinux.
نهار
ليل
هنا يفوز الأذكى
تلعبان بالتناوب، وكل حركة تكلّف نقاطًا. هل تقترب وتضرب، أم تتراجع خلف الركام، أم ترمي حجرًا من بعيد؟ لن تكفيك النقاط لكل شيء.
خطوة
لكمة
لكمة مصوّبة
من ستكون
المقاتل
قوة وتحمّل. يقترب ويضرب بشدة.
الرامي
رشاقة ودقة. يحافظ على المسافة ويصيب من بعيد.
الساحر
ذكاء وتعاويذ. يعمي الخصوم ويخيفهم ويعالج رفاقه.
تفضّل، إنهم بانتظارك
أسلحة وملابس وصاحب متجر من الأفضل ألا تساومه.
شاي بعد العراك وأحاديث وخصوم جدد.
تعلّمك التعاويذ إن كنت ذكيًا بما يكفي.
هنا تتحوّل الخردة القديمة إلى أشياء مفيدة.
رماها أحدهم، وستنفعك أنت.
مجموعة ضد مجموعة، أو الجميع ضد الجميع.
أعلام العصابات والتصنيفات ومن يقرر كل شيء.
خردة ونحاس، وأحيانًا لقية حقيقية.
قاتل بزي قوزاقي أو ساموراي أو فارس
عشرات الأزياء من بلدان مختلفة. تغيّر المظهر فقط ولا تمنح أي أفضلية في القتال.
من مبتدئ إلى عصابتك الخاصة
مقاتل ضعيف، وأولى المعارك مع الروبوتات والجرذان، وأولى الأغراض من المكبّ.
الحارس
يحرس كل مستوى جديد. اهزمه وتابع طريقك.
من المستوى 9: الحلبة والتمائم وعصابات لها علمها ودردشتها الخاصة.
هل اللعبة مجانية حقًا؟
نعم. تُشترى الأغراض والتعاويذ بالرصيد، ويُكسب الرصيد داخل اللعبة: بالانتصارات واللقى والمستويات الجديدة. إن لم يكفك الرصيد يمكنك الدفع بعملات EION، لكن ذلك ليس إلزاميًا.
مع من أتقاتل؟
مع الروبوتات والجرذان، أو الأصدقاء، أو لاعبين آخرين. أعلن عن نزال وانتظر خصمك في المقهى.
المزيد عن اللعبة'''),
'hi': ('झुग्गियाँ|औद्योगिक क्षेत्र|दुकान|ढाबा|ज्योतिषी|कार्यशाला|कूड़ाघर|अखाड़ा|गैंग टावर|कबाड़ का अड्डा', '''गुंबद: EION के अंदर बारी-बारी वाला लड़ाई का गेम
EION मैसेंजर के अंदर मुफ़्त रोल-प्लेइंग गेम: बारी-बारी की लड़ाइयाँ, हथियार, जादू, गैंग और गुंबद के नीचे बसा शहर। Android और Linux के लिए।
दिन
रात
यहाँ चालाक जीतता है
सब बारी-बारी से चलते हैं और हर चाल के अंक लगते हैं। पास जाकर मारें, मलबे के पीछे हटें या दूर से पत्थर फेंकें? सब कुछ करने लायक अंक नहीं मिलेंगे।
कदम
मुक्का
निशाना लगाकर मुक्का
आप क्या बनेंगे
लड़ाका
ताकत और सहनशक्ति। पास आता है और ज़ोर से मारता है।
निशानेबाज़
फुर्ती और सटीकता। दूरी रखता है और दूर से मारता है।
जादूगर
बुद्धि और मंत्र। दुश्मन को अंधा करता और डराता है, अपनों को ठीक करता है।
अंदर आइए, आपका इंतज़ार हो रहा है
हथियार, कपड़े और ऐसा मालिक जिससे मोलभाव न करना ही बेहतर है।
लड़ाई के बाद चाय, गपशप और नए प्रतिद्वंद्वी।
मंत्र सिखाती है, अगर आप में उतनी समझ हो।
यहाँ पुराना कबाड़ काम की चीज़ बन जाता है।
किसी ने फेंका, आपके काम आएगा।
टोली बनाम टोली या सब एक-दूसरे के ख़िलाफ़।
गैंगों के झंडे, रैंकिंग और वह जो सब कुछ तय करता है।
कबाड़, ताँबा और कभी-कभी असली ख़ज़ाना।
कोसैक, समुराई या नाइट बनकर लड़ें
अलग-अलग देशों के दर्जनों रूप। ये सिर्फ़ दिखावट बदलते हैं, लड़ाई में कोई फ़ायदा नहीं देते।
नौसिखिए से अपने गैंग तक
एक कमज़ोर लड़ाका, बॉट और चूहों से पहली लड़ाइयाँ, कूड़ाघर से पहली चीज़ें।
पहरेदार
हर नए स्तर की रखवाली करता है। उसे हराइए और आगे बढ़िए।
स्तर 9 से: अखाड़ा, ताबीज़ और अपने झंडे व चैट वाले गैंग।
क्या गेम सच में मुफ़्त है?
हाँ। सामान और मंत्र क्रेडिट से ख़रीदे जाते हैं, और क्रेडिट गेम में ही कमाए जाते हैं: जीत, खोज और नए स्तरों से। क्रेडिट कम पड़ें तो EION सिक्कों से भुगतान कर सकते हैं, पर यह ज़रूरी नहीं है।
यहाँ किससे लड़ना है?
बॉट और चूहों से, दोस्तों से या दूसरे खिलाड़ियों से। लड़ाई की चुनौती डालिए और ढाबे में प्रतिद्वंद्वी का इंतज़ार कीजिए।
गेम के बारे में और'''),
'bn': ('বস্তি|শিল্পাঞ্চল|দোকান|ঢাবা|গণক|কারখানা|ভাগাড়|অ্যারেনা|গ্যাং টাওয়ার|লোহার ভাগাড়', '''গম্বুজ: EION-এর ভেতরে পালাভিত্তিক লড়াইয়ের গেম
EION মেসেঞ্জারের ভেতরে বিনামূল্যের রোল-প্লেয়িং গেম: পালাভিত্তিক লড়াই, অস্ত্র, জাদু, গ্যাং আর গম্বুজের নিচের শহর। Android ও Linux-এর জন্য।
দিন
রাত
এখানে চতুররাই জেতে
পালা করে চাল দিতে হয়, আর প্রতিটি কাজে পয়েন্ট খরচ হয়। কাছে গিয়ে মারবেন, ধ্বংসস্তূপের আড়ালে সরবেন, নাকি দূর থেকে পাথর ছুড়বেন? সবকিছুর জন্য পয়েন্ট কুলাবে না।
পা ফেলা
ঘুসি
নিশানা করা ঘুসি
আপনি কী হবেন
লড়াকু
শক্তি ও সহনশীলতা। কাছে এসে জোরে মারে।
শুটার
ক্ষিপ্রতা ও নিখুঁত নিশানা। দূরত্ব রেখে দূর থেকে আঘাত করে।
জাদুকর
বুদ্ধি ও মন্ত্র। শত্রুকে অন্ধ করে, ভয় দেখায়, সঙ্গীদের সারিয়ে তোলে।
ভেতরে আসুন, সবাই অপেক্ষায় আছে
অস্ত্র, পোশাক আর এমন এক মালিক যার সঙ্গে দরাদরি না করাই ভালো।
মারামারির পর চা, আড্ডা আর নতুন প্রতিপক্ষ।
মন্ত্র শেখাবে, যদি বুদ্ধিতে কুলায়।
পুরোনো জঞ্জাল এখানে কাজের জিনিস হয়ে ওঠে।
কেউ ফেলে দিয়েছে, আপনার কাজে লাগবে।
দল বনাম দল কিংবা সবাই সবার বিরুদ্ধে।
গ্যাংয়ের পতাকা, র‍্যাঙ্কিং আর যিনি সব ঠিক করেন।
লোহালক্কড়, তামা আর মাঝে মাঝে সত্যিকারের দামি কিছু।
কসাক, সামুরাই বা নাইট সেজে লড়ুন
নানা দেশের বহু সাজ। এগুলো শুধু চেহারা বদলায়, লড়াইয়ে বাড়তি সুবিধা দেয় না।
নবাগত থেকে নিজের গ্যাং
এক দুর্বল যোদ্ধা, বট আর ইঁদুরের সঙ্গে প্রথম লড়াই, ভাগাড় থেকে প্রথম জিনিস।
প্রহরী
প্রতিটি নতুন লেভেল পাহারা দেয়। তাকে হারিয়ে এগিয়ে যান।
লেভেল ৯ থেকে: অ্যারেনা, তাবিজ আর নিজস্ব পতাকা ও চ্যাটসহ গ্যাং।
গেমটা কি সত্যিই বিনামূল্যে?
হ্যাঁ। জিনিস ও মন্ত্র ক্রেডিট দিয়ে কেনা হয়, আর ক্রেডিট খেলেই আয় করা যায়: জিতে, জিনিস খুঁজে পেয়ে, নতুন লেভেলে উঠে। ক্রেডিট কম পড়লে EION কয়েন দিয়ে দাম দেওয়া যায়, তবে তা বাধ্যতামূলক নয়।
কার সঙ্গে লড়ব?
বট ও ইঁদুর, বন্ধু কিংবা অন্য খেলোয়াড়দের সঙ্গে। লড়াইয়ের ডাক দিন আর ঢাবায় প্রতিপক্ষের জন্য অপেক্ষা করুন।
গেমটি সম্পর্কে আরও'''),
'id': ('Kawasan Kumuh|Kawasan industri|Toko|Warung|Peramal|Bengkel|Tempat sampah|Arena|Menara geng|Tempat besi tua', '''KUBAH: game pertarungan bergiliran di dalam EION
Game RPG gratis di dalam aplikasi pesan EION: pertarungan bergiliran, senjata, sihir, geng, dan kota di bawah kubah. Untuk Android dan Linux.
Siang
Malam
Di sini yang cerdik yang menang
Kalian bermain bergantian, dan setiap aksi memakan poin. Maju dan memukul, mundur ke balik puing, atau melempar batu dari jauh? Poinnya tidak cukup untuk semuanya.
langkah
pukulan
pukulan terarah
Anda akan jadi siapa
Petarung
Kekuatan dan daya tahan. Mendekat lalu memukul keras.
Penembak
Kelincahan dan ketepatan. Menjaga jarak dan menyerang dari jauh.
Penyihir
Kecerdasan dan mantra. Membutakan dan menakuti lawan, menyembuhkan kawan.
Silakan masuk, Anda sudah ditunggu
Senjata, pakaian, dan pemilik yang sebaiknya jangan ditawar.
Teh setelah berkelahi, obrolan, dan lawan baru.
Mengajari mantra, kalau Anda cukup cerdas.
Barang rongsokan di sini jadi berguna.
Dibuang orang, berguna untuk Anda.
Kelompok lawan kelompok, atau semua lawan semua.
Bendera geng, peringkat, dan orang yang menentukan segalanya.
Besi tua, tembaga, dan kadang temuan sungguhan.
Bertarunglah sebagai Kosak, samurai, atau kesatria
Puluhan kostum dari berbagai negara. Hanya mengubah penampilan dan tidak memberi keuntungan dalam pertarungan.
Dari pemula sampai punya geng sendiri
Petarung lemah, perkelahian pertama melawan bot dan tikus, barang pertama dari tempat sampah.
Sang Penjaga
Ia menjaga setiap level baru. Kalahkan dia dan lanjutkan.
Mulai level 9: Arena, jimat, dan geng dengan bendera serta obrolan sendiri.
Apakah game ini benar-benar gratis?
Ya. Barang dan mantra dibeli dengan kredit, dan kredit didapat di dalam game: dari kemenangan, temuan, dan level baru. Jika kredit kurang, Anda bisa membayar dengan koin EION, tetapi tidak wajib.
Saya bertarung melawan siapa?
Bot dan tikus, teman, atau pemain lain. Pasang tantangan dan tunggu lawan di Warung.
Selengkapnya tentang game'''),
'vi': ('Khu ổ chuột|Khu công nghiệp|Cửa hàng|Quán nhậu|Thầy bói|Xưởng|Bãi rác|Đấu trường|Tháp băng nhóm|Bãi sắt vụn', '''MÁI VÒM: game chiến đấu theo lượt trong EION
Game nhập vai miễn phí trong ứng dụng nhắn tin EION: đánh theo lượt, vũ khí, phép thuật, băng nhóm và thành phố dưới mái vòm. Cho Android và Linux.
Ngày
Đêm
Ở đây kẻ khôn hơn sẽ thắng
Hai bên đi theo lượt và mỗi hành động đều tốn điểm. Áp sát ra đòn, lùi sau đống đổ nát hay ném đá từ xa? Bạn sẽ không đủ điểm cho tất cả.
bước đi
cú đấm
đấm có ngắm
Bạn sẽ trở thành ai
Võ sĩ
Sức mạnh và sức bền. Áp sát và đánh rất đau.
Xạ thủ
Nhanh nhẹn và chính xác. Giữ khoảng cách, đánh từ xa.
Pháp sư
Trí tuệ và phép thuật. Làm mù, dọa đối thủ và chữa cho đồng đội.
Mời vào, mọi người đang đợi bạn
Vũ khí, quần áo và một ông chủ tốt nhất đừng mặc cả.
Trà sau trận đánh, chuyện trò và đối thủ mới.
Dạy bạn phép thuật, nếu bạn đủ thông minh.
Đồ cũ ở đây biến thành thứ hữu ích.
Người ta vứt đi, bạn lại cần đến.
Nhóm đấu nhóm, hoặc tất cả đấu với nhau.
Cờ băng nhóm, bảng xếp hạng và người quyết định mọi chuyện.
Sắt vụn, đồng và đôi khi là món đồ quý thật sự.
Ra trận trong vai Cossack, samurai hay hiệp sĩ
Hàng chục trang phục từ nhiều nước. Chúng chỉ đổi ngoại hình, không tạo lợi thế khi đánh.
Từ lính mới đến băng nhóm của riêng bạn
Một võ sĩ yếu ớt, những trận đầu với bot và chuột, những món đồ đầu tiên từ bãi rác.
Người gác
Canh giữ từng cấp độ mới. Hạ được hắn thì đi tiếp.
Từ cấp 9: Đấu trường, bùa hộ mệnh và băng nhóm có cờ và phòng chat riêng.
Game có thật sự miễn phí không?
Có. Đồ và phép thuật mua bằng tín dụng, còn tín dụng kiếm được trong game: nhờ chiến thắng, nhặt đồ và lên cấp. Nếu thiếu, bạn có thể trả bằng xu EION, nhưng không bắt buộc.
Tôi đánh với ai?
Với bot và chuột, bạn bè hoặc người chơi khác. Đăng lời thách đấu và chờ đối thủ ở Quán nhậu.
Tìm hiểu thêm về game'''),
'tl': ('Iskwater|Industriyal na sona|Tindahan|Karinderya|Manghuhula|Talyer|Tambakan|Arena|Tore ng mga gang|Tambakan ng bakal', '''SIMBORYO: turn-based na larong labanan sa loob ng EION
Libreng role-playing game sa loob ng EION messenger: turn-based na laban, sandata, mahika, mga gang at lungsod sa ilalim ng simboryo. Para sa Android at Linux.
Araw
Gabi
Dito, ang tuso ang nananalo
Salitan ang galaw at may bayad na puntos ang bawat kilos. Lalapit at susuntok, aatras sa likod ng guho, o babato mula sa malayo? Hindi kakasya ang puntos sa lahat.
hakbang
suntok
asintadong suntok
Magiging sino ka
Basagulero
Lakas at tibay. Lumalapit at malakas sumuntok.
Tagabaril
Liksi at katumpakan. Dumidistansya at tumatama mula sa malayo.
Salamangkero
Talino at mga engkanto. Binubulag at tinatakot ang kalaban, ginagamot ang kakampi.
Tuloy ka, hinihintay ka na nila
Sandata, damit at may-aring mas mabuting huwag tawaran.
Tsaa pagkatapos ng away, kuwentuhan at bagong kalaban.
Tuturuan ka ng engkanto, kung sapat ang talino mo.
Dito, nagiging kapaki-pakinabang ang lumang kalat.
May nagtapon, pero magagamit mo.
Grupo laban sa grupo, o lahat laban sa lahat.
Mga bandila ng gang, ranggo at ang taong nagpapasya sa lahat.
Bakal, tanso at minsan, tunay na natagpuang yaman.
Lumaban bilang Cossack, samurai o kabalyero
Dose-dosenang itsura mula sa iba’t ibang bansa. Hitsura lang ang binabago at walang dagdag na lamang sa laban.
Mula baguhan hanggang sariling gang
Mahinang mandirigma, unang away sa mga bot at daga, unang gamit mula sa tambakan.
Ang Bantay
Binabantayan niya ang bawat bagong level. Talunin siya at tumuloy ka.
Mula level 9: ang Arena, mga anting-anting at mga gang na may sariling bandila at chat.
Libre ba talaga ang laro?
Oo. Credits ang pambili ng gamit at engkanto, at kinikita ang credits sa laro: sa panalo, sa mga natatagpuan at sa bagong level. Kung kulang, puwede kang magbayad ng EION coins, pero hindi ito kailangan.
Sino ang kalaban ko?
Mga bot at daga, mga kaibigan o ibang manlalaro. Mag-post ng hamon at hintayin ang kalaban sa Karinderya.
Higit pa tungkol sa laro'''),
'th': ('สลัม|เขตอุตสาหกรรม|ร้านค้า|ร้านข้างทาง|หมอดู|โรงช่าง|กองขยะ|สนามประลอง|หอคอยแก๊ง|ลานเศษเหล็ก', '''โดม: เกมต่อสู้แบบผลัดตาใน EION
เกมสวมบทบาทฟรีในแอปแชท EION: การต่อสู้แบบผลัดตา อาวุธ เวทมนตร์ แก๊ง และเมืองใต้โดม สำหรับ Android และ Linux
กลางวัน
กลางคืน
ที่นี่คนฉลาดกว่าคือผู้ชนะ
ผลัดกันเดิน และทุกการกระทำต้องใช้แต้ม จะเข้าไปชก ถอยไปหลังซากปรักหักพัง หรือขว้างหินจากระยะไกล แต้มไม่พอทำทุกอย่างแน่นอน
ก้าว
หมัด
หมัดเล็งเป้า
คุณจะเป็นใคร
นักสู้
พละกำลังและความอึด เข้าประชิดแล้วชกหนัก
มือยิง
ความคล่องแคล่วและความแม่นยำ รักษาระยะและโจมตีจากไกล
นักเวท
สติปัญญาและคาถา ทำให้ศัตรูตาบอดและหวาดกลัว รักษาพวกพ้อง
เชิญเข้ามา มีคนรอคุณอยู่
อาวุธ เสื้อผ้า และเจ้าของร้านที่อย่าต่อราคาจะดีกว่า
น้ำชาหลังการต่อสู้ วงสนทนา และคู่ต่อสู้คนใหม่
สอนคาถาให้ ถ้าคุณฉลาดพอ
ของเก่าไร้ค่ากลายเป็นของมีประโยชน์ที่นี่
คนอื่นทิ้ง แต่คุณได้ใช้
กลุ่มปะทะกลุ่ม หรือทุกคนสู้กันเอง
ธงแก๊ง อันดับ และคนที่ตัดสินทุกอย่าง
เศษเหล็ก ทองแดง และบางครั้งก็เจอของดีจริง ๆ
ลงสนามเป็นคอสแซค ซามูไร หรืออัศวิน
ชุดหลายสิบแบบจากหลากหลายประเทศ เปลี่ยนแค่รูปลักษณ์ ไม่ได้เปรียบในการต่อสู้
จากมือใหม่สู่แก๊งของคุณเอง
นักสู้อ่อนแอ ศึกแรกกับบอตและหนู ของชิ้นแรกจากกองขยะ
ผู้เฝ้า
เฝ้าทุกเลเวลใหม่ เอาชนะเขาแล้วไปต่อ
ตั้งแต่เลเวล 9: สนามประลอง เครื่องราง และแก๊งที่มีธงกับห้องแชทของตัวเอง
เกมนี้ฟรีจริงหรือ
จริง ของและคาถาซื้อด้วยเครดิต ซึ่งหาได้ในเกมจากชัยชนะ ของที่ค้นเจอ และการขึ้นเลเวล หากเครดิตไม่พอ จ่ายด้วยเหรียญ EION ได้ แต่ไม่บังคับ
ฉันจะสู้กับใคร
บอตและหนู เพื่อน หรือผู้เล่นคนอื่น ประกาศท้าสู้แล้วรอคู่ต่อสู้ที่ร้านข้างทาง
ดูเพิ่มเติมเกี่ยวกับเกม'''),
'ja': ('スラム|工業地帯|ショップ|居酒屋|占い師|工房|ゴミ捨て場|アリーナ|ギャングの塔|スクラップ置き場', '''ドーム：EION の中で遊べるターン制バトルゲーム
メッセンジャー EION の中で遊べる無料 RPG。ターン制バトル、武器、魔法、ギャング、そしてドームの下の街。Android と Linux に対応。
昼
夜
ここでは賢い者が勝つ
交代で行動し、どの行動にもポイントが必要です。近づいて殴るか、がれきの陰に下がるか、遠くから石を投げるか。すべてをやるにはポイントが足りません。
一歩
パンチ
狙ったパンチ
あなたは何になる？
ファイター
力とスタミナ。間合いを詰めて強く殴ります。
シューター
素早さと正確さ。距離を取り、遠くから攻めます。
魔法使い
知力と呪文。敵の目をくらませ、怯えさせ、仲間を癒やします。
どうぞ中へ、みんなお待ちかねです
武器に服、そして値切らないほうがいい店主。
けんかの後のお茶、おしゃべり、次の対戦相手探し。
頭がよければ呪文を教えてくれます。
古いガラクタが役に立つ物に変わります。
誰かが捨てた物も、あなたには使えます。
グループ対グループ、または全員が敵。
ギャングの旗、ランキング、そしてすべてを決める男。
鉄くず、銅、ときには本物の掘り出し物。
コサック、侍、騎士の姿で戦おう
さまざまな国の衣装が数十種類。変わるのは見た目だけで、戦いが有利になることはありません。
新人から自分のギャングへ
弱いファイター、ボットやネズミとの最初のけんか、ゴミ捨て場で拾った最初の装備。
番人
新しいレベルの前には必ず番人がいます。倒せば先へ進めます。
レベル 9 から：アリーナ、お守り、自分たちの旗とチャットを持つギャング。
本当に無料ですか？
はい。装備や呪文はクレジットで買い、クレジットは勝利、拾い物、レベルアップなどゲームの中で手に入ります。足りないときは EION コインでも払えますが、必須ではありません。
誰と戦うのですか？
ボットやネズミ、友だち、ほかのプレイヤーです。対戦を申し込んで、居酒屋で相手を待ちましょう。
ゲームについて詳しく'''),
'ko': ('빈민가|공업 지대|상점|선술집|점쟁이|작업장|쓰레기장|아레나|갱단 탑|고철장', '''돔: EION 속 턴제 전투 게임
메신저 EION 안에서 즐기는 무료 롤플레잉 게임. 턴제 전투, 무기, 마법, 갱단, 그리고 돔 아래의 도시. Android 및 Linux 지원.
낮
밤
여기서는 영리한 쪽이 이깁니다
번갈아 움직이고 모든 행동에는 포인트가 듭니다. 다가가서 때릴까요, 잔해 뒤로 물러날까요, 멀리서 돌을 던질까요? 전부 하기에는 포인트가 모자랍니다.
한 걸음
주먹
조준 주먹
당신은 누가 될까요
싸움꾼
힘과 지구력. 바짝 붙어 세게 때립니다.
사수
민첩함과 정확함. 거리를 두고 멀리서 공격합니다.
마법사
지능과 주문. 적의 눈을 가리고 겁주며 동료를 치료합니다.
들어오세요, 다들 기다리고 있어요
무기와 옷, 그리고 흥정하지 않는 편이 좋은 주인.
싸움 뒤의 차 한 잔, 수다, 새로운 상대.
머리가 된다면 주문을 가르쳐 줍니다.
낡은 잡동사니가 쓸모 있는 물건이 됩니다.
누군가 버린 것도 당신에게는 쓸모가 있습니다.
편을 갈라 싸우거나 모두가 적이 됩니다.
갱단 깃발, 순위, 그리고 모든 것을 결정하는 사람.
고철과 구리, 가끔은 진짜 보물.
코사크, 사무라이, 기사로 싸워 보세요
여러 나라의 의상 수십 가지. 겉모습만 바뀌며 전투에서 이점은 없습니다.
신참에서 나만의 갱단까지
약한 싸움꾼, 봇과 쥐를 상대로 한 첫 싸움, 쓰레기장에서 주운 첫 장비.
파수꾼
새 레벨마다 지키고 서 있습니다. 이기면 앞으로 나아갑니다.
9레벨부터: 아레나, 부적, 자기 깃발과 채팅방이 있는 갱단.
정말 무료인가요?
네. 장비와 주문은 크레딧으로 사고, 크레딧은 승리와 발굴, 레벨 업으로 게임 안에서 얻습니다. 모자라면 EION 코인으로 낼 수 있지만 꼭 그럴 필요는 없습니다.
누구와 싸우나요?
봇과 쥐, 친구 또는 다른 플레이어와 싸웁니다. 대결을 신청하고 선술집에서 상대를 기다리세요.
게임 더 알아보기'''),
'zh': ('贫民窟|工业区|商店|小酒馆|算命婆|作坊|垃圾场|竞技场|帮派塔|废铁场', '''穹顶：EION 里的回合制格斗游戏
通讯应用 EION 内的免费角色扮演游戏：回合制战斗、武器、魔法、帮派和一座穹顶之下的城市。支持 Android 和 Linux。
白天
夜晚
在这里，聪明的人才会赢
双方轮流行动，每个动作都要消耗点数。上前出拳，退到瓦砾后面，还是从远处扔石头？点数可不够你全做一遍。
走一步
出拳
瞄准出拳
你会成为谁
斗士
力量与耐力。贴身近战，拳拳到肉。
射手
敏捷与精准。保持距离，从远处攻击。
法师
智力与咒语。致盲并吓退敌人，治疗同伴。
请进，大家都在等你
武器、衣服，还有一位最好别跟他讲价的老板。
打完架喝杯茶，聊聊天，找下一个对手。
只要你够聪明，她就教你咒语。
旧破烂在这里变成有用的东西。
别人扔掉的，你用得上。
分组对战，或者人人为敌。
帮派旗帜、排行榜，还有决定一切的那个人。
废铁、铜，有时还有真正的宝贝。
以哥萨克、武士或骑士的形象出战
来自不同国家的几十种造型。只改变外观，不会在战斗中带来优势。
从新手到拥有自己的帮派
一个弱小的斗士，与机器人和老鼠的头几场架，从垃圾场捡来的第一件装备。
守卫
每个新等级都由他把守。打败他，继续前进。
9 级起：竞技场、护身符，以及拥有自己旗帜和聊天室的帮派。
游戏真的免费吗？
是的。装备和咒语用积分购买，积分靠玩游戏赚取：打赢、淘到东西、升级。积分不够时可以用 EION 金币支付，但并非必须。
我会和谁对战？
机器人和老鼠、朋友或其他玩家。发布挑战，然后在小酒馆等对手。
了解更多游戏内容'''),
}
T = {}
for l, (pl, tx) in RAW.items():
    p, x = pl.split('|'), tx.split('\n')
    assert len(p) == len(PLACES) and len(x) == len(K), (l, len(p), len(x))
    assert '—' not in tx
    T[l] = {**{'n_' + k: v for k, v in zip(PLACES, p)}, **dict(zip(K, x))}
if __name__ == '__main__':
    print(len(T), 'мов по', len(K) + len(PLACES))
