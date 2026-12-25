#!/usr/bin/env python3
"""Generate S2 static content: characters, national-spirit ideas, RU/EN localisation,
and generic spirit sprite icons for Operation Postern.

Run from the repository root:  python3 tools/generate_s2_content.py
Static outputs (edit the data tables below and re-run):
  OperationPostern/common/characters/postern_<tag>.txt
  OperationPostern/common/ideas/postern_<tag>.txt
  OperationPostern/localisation/{russian,english}/postern_<tag>_l_*.yml (UTF-8 BOM)
  OperationPostern/interface/postern_sprites.gfx
  OperationPostern/gfx/interface/postern/<icon>.tga

Format notes (HOI4 1.20): characters live in a top-level `characters = {}` block and must be
recruited from history/countries (S3); no portraits are referenced, so the engine assigns
random generic portraits from the vanilla pools. Ideas live in `ideas = { country = { ... } }`.
Ideology values are vanilla *subtypes* (see docs/S2_NOTES.md). German fascists use the generic
`fascism_ideology` subtype; no nazism/gen_nazism subtype and no real Nazi leaders are used.
"""

import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MOD = ROOT / "OperationPostern"

# ---------------------------------------------------------------------------
# Characters: (suffix, EN name, RU name, gender m/f, ideology subtype or None,
#              kind L=country_leader P=political_advisor C=army_chief advisor,
#              EN desc, RU desc)
# ---------------------------------------------------------------------------
CHARACTERS = {
"GER": [
 ("wilhelm_iii","Wilhelm III","Вильгельм III","m","moderatism","L","Constitutional emperor since 1919, balancing the Reichstag and the army.","Конституционный кайзер с 1919 года, балансирует между рейхстагом и армией."),
 ("ludwig_von_arnim","Ludwig von Arnim","Людвиг фон Арним","m","conservatism","L","Conservative Reich Chancellor of the parliamentary coalition.","Консервативный рейхсканцлер парламентской коалиции."),
 ("anselm_rauch","Anselm Rauch","Ансельм Раух","m","fascism_ideology","L","Founder of National Renewal, a fictional revanchist demagogue and former artillery officer.","Основатель Национального обновления, вымышленный реваншистский демагог и бывший артиллерийский офицер."),
 ("gustav_von_altmann","Gustav von Altmann","Густав фон Альтман","m","despotism","L","Hardline general of the old officer corps, candidate for a military cabinet.","Жёсткий генерал старого офицерского корпуса, кандидат в военный кабинет."),
 ("kurt_fischer","Kurt Fischer","Курт Фишер","m","marxism","L","Communist organiser weakened by the monarchy's survival after 1919.","Коммунистический организатор, ослабленный сохранением монархии после 1919 года."),
 ("otto_geissler","Otto Geissler","Отто Гейсслер","m",None,"P","Veteran civil servant and quiet broker of coalition deals.","Опытный чиновник и тихий посредник коалиционных сделок."),
],
"RUS": [
 ("alexei_ii","Alexei II","Алексей II","m","moderatism","L","Constitutional Emperor since 1925, ruling through the Duma but courted by three cliques.","Конституционный император с 1925 года, правит через Думу, но окружён тремя кликами."),
 ("sergei_volkov","Sergei Volkov","Сергей Волков","m","liberalism","L","Liberal head of the Duma ministry and defender of the 1917 constitution.","Либеральный глава думского министерства и защитник конституции 1917 года."),
 ("nikolai_romanovich","Nikolai Romanovich","Николай Романович","m","despotism","L","Hardline dynast who would trade the Duma for an uncrowned dictatorship.","Жёсткий династ, готовый обменять Думу на неограниченное правление."),
 ("veniamin","Metropolitan Veniamin","Митрополит Вениамин","m",None,"P","Voice of the church clique at court, close to the generals.","Голос церковной клики при дворе, близкой к генералитету."),
 ("pavel_korvin","General Pavel Korvin","Генерал Павел Корвин","m",None,"C","Army chief of the church-and-generals clique, hero of the Galician campaigns.","Главнокомандующий армией, герой галицийских кампаний, фигура церковно-генеральской клики."),
 ("anna_morozova","Anna Morozova","Анна Морозова","f",None,"P","Industrialist voice of the young imperialists demanding action in the west and east.","Промышленница из молодых империалистов, требующих действий на западе и востоке."),
],
"FRA": [
 ("albert_lebrun","Albert Lebrun","Альбер Лебрен","m","centrism","L","President of the Republic, a cautious arbiter between parliament and the army.","Президент республики, осторожный арбитр между парламентом и армией."),
 ("henri_marchand","Henri Marchand","Анри Маршан","m","liberalism","L","Prime minister of the republican centre, haunted by February unrest.","Премьер республиканского центра, потрясённый февральскими волнениями."),
 ("lucien_dubois","Lucien Dubois","Люсьен Дюбуа","m","fascism_ideology","L","Fictional nationalist demagogue preaching a strong France against Germany.","Вымышленный националистический демагог, проповедующий сильную Францию против Германии."),
 ("andre_martin","Andre Martin","Андре Мартин","m","marxism","L","Communist deputy organising the unemployed of the northern industrial towns.","Коммунистический депутат, организующий безработных северных промышленных городов."),
 ("claire_benoit","Claire Benoit","Клер Бенуа","f",None,"P","Journalist and republican adviser warning against both communism and dictatorship.","Журналистка и республиканский советник, предостерегающая и от коммунизма, и от диктатуры."),
],
"ENG": [
 ("george_v","George V","Георг V","m","moderatism","L","Aging king of a strained empire; his death will force a succession crisis in 1936.","Стареющий король перенапряжённой империи; его смерть вызовет кризис престолонаследия в 1936 году."),
 ("stanley_baldwin","Stanley Baldwin","Стэнли Болдуин","m","conservatism","L","Prime minister holding the empire together by caution and compromise.","Премьер-министр, удерживающий империю осторожностью и компромиссами."),
 ("edward_viii","Edward VIII","Эдуард VIII","m","centrism","L","Prince of Wales and heir, a focal point for every court faction.","Наследник престола и точка сборки всех придворных фракций."),
 ("archibald_reed","Archibald Reed","Арчибальд Рид","m","fascism_ideology","L","Fictional authoritarian agitator blaming decline on parliament and empire fatigue.","Вымышленный авторитарный агитатор, винящий в упадке парламент и имперскую усталость."),
 ("eleanor_ashford","Eleanor Ashford","Элеоноор Эшфорд","f",None,"P","Labour intellectual advising on unemployment and imperial retrenchment.","Интеллектуал от лейбористов, советующий по безработице и сокращению империи."),
],
"ITA": [
 ("victor_emmanuel_iii","Victor Emmanuel III","Виктор Эммануил III","m","oligarchism","L","King who tolerates the regime but keeps the army's loyalty for the crown.","Король, допускающий режим, но удерживающий верность армии короне."),
 ("benito_mussolini","Benito Mussolini","Бенито Муссолини","m","fascism_ideology","L","Head of government in Fascist Italy, seeking Adriatic and Mediterranean primacy.","Глава правительства фашистской Италии, ищущий primato на Адриатике и Средиземноморье."),
 ("pietro_badoglio","Pietro Badoglio","Пьетро Бадольо","m","despotism","L","Marshal and royal alternative if the party adventure ends in disaster.","Маршал и королевская альтернатива на случай катастрофы партийной авантюры."),
 ("marco_ferretti","Marco Ferretti","Марко Ферретти","m",None,"P","Foreign-policy adviser weighing the Adriatic against the Mediterranean.","Советник по внешней политике, взвешивающий Адриатику против Средиземноморья."),
 ("giulia_romano","Giulia Romano","Джулия Романо","f",None,"P","Education official shaping the regime's youth organisations.","Чиновник просвещения, формирующий молодёжные организации режима."),
],
"POL": [
 ("ignacy_moscicki","Ignacy Moscicki","Игнацы Мосцицкий","m","centrism","L","President of a republic caught between Berlin and Petrograd.","Президент республики, зажатой между Берлином и Петроградом."),
 ("marian_koscialkowski","Marian Koscialkowski","Мариан Косцялковский","m","liberalism","L","Prime minister trying to hold the Sanacja camp and parliament together.","Премьер, пытающийся удержать лагерь санации и парламент вместе."),
 ("edward_rydz_smigly","Edward Rydz-Smigly","Эдвард Рыдз-Смиглы","m","despotism","L","Marshal and de facto military arbiter of Polish politics.","Маршал и фактический военный арбитр польской политики."),
 ("roman_dmowski","Roman Dmowski","Роман Дмовский","m","oligarchism","L","National-democratic elder preaching an ethnically compact Poland.","Старейшина национал-демократов, проповедующий этнически компактную Польшу."),
 ("anna_zawadzka","Anna Zawadzka","Анна Завадзка","f",None,"P","Social activist advising on the minorities question in the eastern borderlands.","Общественная деятельница, советующая по вопросу меньшинств в восточных окраинах."),
],
"CZE": [
 ("edvard_benes","Edvard Benes","Эдвард Бенеш","m","liberalism","L","President and architect of collective security against Berlin.","Президент и архитектор коллективной безопасности против Берлина."),
 ("milan_hodza","Milan Hodza","Милан Годжа","m","conservatism","L","Prime minister balancing Czechs, Slovaks and the German minority.","Премьер, балансирующий чехов, словаков и немецкое меньшинство."),
 ("wilhelm_jaksch","Wilhelm Jaksch","Вильгельм Якш","m","socialism","L","Sudeten German social democrat seeking autonomy inside the republic.","Судетский немецкий социал-демократ, ищущий автономии внутри республики."),
 ("jan_masaryk","Jan Masaryk","Ян Масарик","m",None,"P","Diplomat son of the founder-president, now a voice of caution abroad.","Дипломат, сын президента-основателя, голос осторожности за рубежом."),
],
"AUS": [
 ("wilhelm_miklas","Wilhelm Miklas","Вильгельм Миклас","m","centrism","L","President of a small republic squeezed between Berlin and Rome.","Президент маленькой республики между Берлином и Римом."),
 ("kurt_schuschnigg","Kurt Schuschnigg","Курт Шушниг","m","despotism","L","Authoritarian chancellor defending Austrian independence from Anschluss.","Авторитарный канцлер, защищающий независимость Австрии от присоединения к Германии."),
 ("otto_von_habsburg","Otto von Habsburg","Отто фон Габсбург","m","moderatism","L","Legitimist heir whose return would rewrite the Danube.","Наследник легитимистов, чьё возвращение переписало бы Дунай."),
 ("friedrich_angerer","Friedrich Angerer","Фридрих Ангерер","m","fascism_ideology","L","Fictional pan-German agitator demanding union with the Reich.","Вымышленный пангерманский агитатор, требующий соединения с рейхом."),
 ("severin_hofmann","Severin Hofmann","Северин Хофман","m",None,"P","Clerical-conservative adviser loyal to the chancellor's course.","Клерикально-консервативный советник, верный курсу канцлера."),
],
"HUN": [
 ("miklos_horthy","Miklos Horthy","Миклош Хорти","m","oligarchism","L","Regent of Trianon Hungary, guardian of the old officer country.","Регент венгрии после Трианона, хранитель старой офицерской страны."),
 ("gyula_gombos","Gyula Gombos","Дьюла Гёмбёш","m","despotism","L","Nationalist prime minister preaching revision and discipline.","Националистический премьер, проповедующий ревизию и дисциплину."),
 ("istvan_bethlen","Istvan Bethlen","Иштван Бетлен","m","conservatism","L","Aristocratic conservative urging gradual revision by diplomacy.","Аристократический консерватор, призывающий к постепенной ревизии дипломатией."),
 ("maria_teleki","Maria Teleki","Мария Телеки","f",None,"P","Aristocratic adviser on education and the lost territories' refugees.","Аристократический советник по просвещению и беженцам с потерянных территорий."),
],
"ROM": [
 ("carol_ii","Carol II","Кароль II","m","despotism","L","King building an authoritarian court party above the old politicians.","Король, строящий авторитарную придворную партию поверх старых политиков."),
 ("gheorghe_tatarescu","Gheorghe Tatarescu","Георге Тэтэреску","m","liberalism","L","Prime minister selling oil diplomacy to all bidders.","Премьер, продающий нефтяную дипломатию всем претендентам."),
 ("alexandru_cuza","Alexandru Cuza","Александру Куза","m","populism","L","National-populist elder of the university right.","Национал-популистский старейшина университетских правых."),
 ("nicolae_iorga","Nicolae Iorga","Николае Йорга","m",None,"P","Historian-adviser lending Greater Romania its founding myth.","Историк-советник, дающий Великой Румынии её учредительный миф."),
],
"YUG": [
 ("paul_karadjordjevic","Prince Paul","Принц Павел","m","moderatism","L","Regent ruling a kingdom whose Serb-Croat bargain is unfinished.","Регент королевства с незавершённой сербско-хорватской сделкой."),
 ("milan_stojadinovic","Milan Stojadinovic","Милан Стоядинович","m","populism","L","Prime minister modernising the economy while centralising power.","Премьер, модернизирующий экономику и одновременно централизующий власть."),
 ("vladko_macek","Vladko Macek","Владко Мачек","m","liberalism","L","Croat peasant leader demanding federal equality.","Хорватский крестьянский лидер, требующий федеративного равенства."),
 ("dusan_puric","Dusan Puric","Душан Пурич","m","despotism","L","Centralist hardliner who would keep Croatia on a short leash.","Централист-жёсткий политик, держащий Хорватию на коротком поводке."),
 ("jelena_jovanovic","Jelena Jovanovic","Елена Йованович","f",None,"P","Education adviser on the kingdom's divided schools and tongues.","Советник по просвещению в разделённых школах и языках королевства."),
],
"BUL": [
 ("boris_iii","Boris III","Борис III","m","despotism","L","Tsar balancing army, agrarians and the revisionist officers.","Царь, балансирующий армию, аграриев и ревизионистских офицеров."),
 ("andrey_toshev","Andrey Toshev","Андрей Тошев","m","centrism","L","Caretaker premier of the moderate court course.","Временный премьер умеренного придворного курса."),
 ("nikola_petkov","Nikola Petkov","Никола Петков","m","socialism","L","Agrarian tribune of the villages against Sofia cliques.","Аграрный трибун сёл против софийских клик."),
 ("rada_mileva","Rada Mileva","Рада Милева","f",None,"P","Teacher-adviser on the Macedonian question in village schools.","Учительница-советник по македонскому вопросу в сельских школах."),
],
"GRE": [
 ("george_ii","George II","Георг II","m","moderatism","L","Restored king of a country still split venizelist against royalist.","Восстановленный король страны, всё ещё расколотой на венизелистов и роялистов."),
 ("ioannis_metaxas","Ioannis Metaxas","Иоаннис Метаксас","m","despotism","L","General-statesman preaching order, soon to rule by emergency decree.","Генерал-государственник, проповедующий порядок и готовый править декретами."),
 ("georgios_papandreou","Georgios Papandreou","Георгиос Папандреу","m","liberalism","L","Liberal heir of Venizelos waiting for a republican opening.","Либеральный наследник Венизелоса, ждущий республиканского шанса."),
 ("elena_karagianni","Elena Karagianni","Елена Караянни","f",None,"P","Refugee-aid organiser advising on Asia Minor families in Greece.","Организатор помощи беженцам, советующая по семьям из Малой Азии в Греции."),
],
"TUR": [
 ("mustafa_kemal_ataturk","Mustafa Kemal Ataturk","Мустафа Кемаль Ататюрк","m","centrism","L","Founder-president of the secular republic, master of the Straits question.","Президент-основатель секулярной республики, хозяин вопроса о Проливах."),
 ("ahmet_karaca","Ahmet Karaca","Ахмет Караджа","m","liberalism","L","Fictional advocate of a loyal multi-party opposition inside the republic.","Вымышленный сторонник лояльной многопартийности внутри республики."),
 ("ismet_inonu","Ismet Inonu","Исмет Инёню","m","centrism","L","Premier and soldier-statesman of the Kemalist course.","Премьер и солдат-государственник кемалистского курса."),
 ("sabiha_gokcen","Sabiha Gokcen","Сабиха Гёкчен","f",None,"C","Aviator-adviser symbolising the new republic's air arm.","Авиатор-советник, символ авиации новой республики."),
],
"SPA": [
 ("manuel_azana","Manuel Azana","Мануэль Асанья","m","liberalism","L","President of the fragile Second Republic.","Президент хрупкой Второй республики."),
 ("manuel_portela","Manuel Portela","Мануэль Портела","m","liberalism","L","Centrist premier trying to hold elections without civil war.","Центристский премьер, пытающийся удержать выборы без гражданской войны."),
 ("ramiro_sanchez","Ramiro Sanchez","Рамиро Санчес","m","falangism","L","Fictional national-syndicalist agitator of the radical right.","Вымышленный национал-синдикалистский агитатор радикальных правых."),
 ("carlos_alberto_mendez","Carlos Alberto Mendez","Карлос Мендес","m","moderatism","L","Fictional monarchist notable waiting for a Bourbon restoration.","Вымышленный монархист, ждущий Бурбонской реставрации."),
 ("clara_campoamor","Clara Campoamor","Клара Кампоамор","f",None,"P","Republican deputy and suffragist advising on the new Spain's laws.","Республиканский депутат и суфражистка, советующая по законам новой Испании."),
],
"FIN": [
 ("pehr_evind_svinhufvud","Pehr Evind Svinhufvud","Пехр Эвинд Свинхувуд","m","centrism","L","Head of the autonomous Grand Duchy's government in Helsinki.","Глава правительства автономного Великого княжества в Хельсинки."),
 ("kyosti_kallio","Kyosti Kallio","Кюёсти Каллио","m","populism","L","Agrarian premier of the Centre, a bridge to Petrograd.","Аграрный премьер Центра, мост к Петрограду."),
 ("onni_kokko","Onni Kokko","Онни Кокко","m","despotism","L","Fictional anti-communist hardliner of the Lapua temper.","Вымышленный антикоммунист жёсткой лапуаской закалки."),
 ("aino_koskinen","Aino Koskinen","Айно Коскинен","f",None,"P","Social adviser on the autonomous duchy's poor relief and schools.","Социальный советник по призрению бедных и школам автономного княжества."),
],
"LIT": [
 ("antanas_smetona","Antanas Smetona","Антанас Сметона","m","despotism","L","President of the nationalist state built after the Vilnius grievance.","Президент националистического государства, построенного на вильнюсской обиде."),
 ("juozas_tubelis","Juozas Tubelis","Юозас Тубелис","m","centrism","L","Premier-manager of the ruling national camp.","Премьер-менеджер правящего национального лагеря."),
 ("augustinas_voldemaras","Augustinas Voldemaras","Августинас Вольдемарас","m","oligarchism","L","Exiled elder nationalist plotting a harder course.","Ссыльный националистический старейшина, замышляющий более жёсткий курс."),
 ("ona_jankauskiene","Ona Jankauskiene","Она Янкaускене","f",None,"P","Teacher-adviser on Lithuanian schools in the disputed east.","Учительница-советник по литовским школам на спорном востоке."),
],
"LAT": [
 ("alberts_kviesis","Alberts Kviesis","Альбертс Квиесис","m","centrism","L","President of the agrarian republic before its authoritarian turn.","Президент аграрной республики накануне её авторитарного поворота."),
 ("karlis_ulmanis","Karlis Ulmanis","Карлис Улманис","m","despotism","L","Premier who dissolved parliament and rules by emergency law.","Премьер, распустивший парламент и правящий чрезвычайными законами."),
 ("margers_skuenieks","Margers Skuenieks","Маргерс Скуениекс","m","socialism","L","Agrarian-socialist former premier of the parliamentary years.","Бывший премьер парламентских лет от аграрных социалистов."),
 ("elza_stura","Elza Stura","Эльза Штура","f",None,"P","Co-operative adviser on Latvia's farm economy.","Советник по кооперативам в латышском крестьянском хозяйстве."),
],
"EST": [
 ("konstantin_pats","Konstantin Pats","Константин Пятс","m","despotism","L","President who ended the party chaos of the early republic.","Президент, прекративший партийный хаос ранней республики."),
 ("kaarel_eenpalu","Kaarel Eenpalu","Каарел Ээнпалу","m","centrism","L","Premier of the national centre managing the calm after the coup.","Премьер национального центра, управляющий спокойствием после переворота."),
 ("madis_kaasik","Madis Kaasik","Мадис Каасик","m","fascism_ideology","L","Fictional veterans' tribune of the freedom-fighters' temper.","Вымышленный трибун ветеранов с характером борцов за свободу."),
 ("maria_tamm","Maria Tamm","Мария Тамм","f",None,"P","Land-reform adviser on the manors broken up after independence.","Советник по земельной реформе разбитых после независимости мыз."),
],
"SWE": [
 ("gustaf_v","Gustaf V","Густав V","m","moderatism","L","King of armed neutrality and the iron-ore north.","Король вооружённого нейтралитета и железнорудного севера."),
 ("per_albin_hansson","Per Albin Hansson","Пер Альбин Ханссон","m","socialism","L","Social-democratic premier building the people's home.","Социал-демократический премьер, строящий народный дом."),
 ("yngve_larsson","Yngve Larsson","Ингве Ларссон","m","liberalism","L","Liberal reformer of cities and housing.","Либеральный реформатор городов и жилищного вопроса."),
 ("elin_wagner","Elin Wagner","Элин Вагнер","f",None,"P","Writer and peace activist advising the neutrality debate.","Писатель и пацифистка, советующая в споре о нейтралитете."),
],
"NOR": [
 ("haakon_vii","Haakon VII","Хокон VII","m","moderatism","L","King of a neutral coastal kingdom tied to Narvik ore.","Король нейтрального приморского королевства, связанного с нарвикской рудой."),
 ("johan_nygaardsvold","Johan Nygaardsvold","Юхан Нюгорсволд","m","socialism","L","Labour premier of the 1935 crisis settlement.","Премьер от лейбористов по соглашению о кризисе 1935 года."),
 ("olav_sunde","Olav Sunde","Олав Сунде","m","fascism_ideology","L","Fictional corporatist agitator against parliament's weakness.","Вымышленный корпоратистский агитатор против слабости парламента."),
 ("inger_alnes","Inger Alnes","Ингер Альнес","f",None,"P","Fisheries adviser on the northern coastal communities.","Советник по рыболовству северных приморских общин."),
],
"DEN": [
 ("christian_x","Christian X","Кристиан X","m","moderatism","L","King of a small neutral kingdom astride the straits.","Король маленького нейтрального королевства на Проливах."),
 ("thorvald_stauning","Thorvald Stauning","Торвальд Стаунинг","m","socialism","L","Social-democratic premier of the welfare compromise.","Социал-демократический премьер компромисса благосостояния."),
 ("erik_scavenius","Erik Scavenius","Эрик Скавениус","m","liberalism","L","Liberal diplomat preaching accommodation with Berlin.","Либеральный дипломат, проповедующий соглашение с Берлином."),
 ("astrid_holm","Astrid Holm","Астрид Хольм","f",None,"P","Painter-adviser on the Schleswig borderland culture.","Художник-советник по культуре шлезвигского пограничья."),
],
"HOL": [
 ("wilhelmina","Wilhelmina","Вильгельмина","f","moderatism","L","Queen of a neutral kingdom with an East Indian empire.","Королева нейтрального королевства с Ост-Индской империей."),
 ("hendrikus_colijn","Hendrikus Colijn","Хендрик Колийн","m","conservatism","L","Anti-revolutionary premier preaching firm neutrality.","Антиреволюционный премьер, проповедующий твёрдый нейтралитет."),
 ("pieter_vos","Pieter Vos","Питер Вос","m","fascism_ideology","L","Fictional authoritarian agitator of the collapsed east.","Вымышленный авторитарный агитатор рухнувшего востока."),
 ("maria_berg","Maria Berg","Мария Берг","f",None,"P","Colonial official's widow advising on the Indies connection.","Вдова колониального чиновника, советуюшая по связи с Индией."),
],
"BEL": [
 ("leopold_iii","Leopold III","Леопольд III","m","moderatism","L","King of a divided kingdom between France and Germany.","Король разделённого королевства между Францией и Германией."),
 ("paul_van_zeeland","Paul van Zeeland","Поль ван Зееланд","m","liberalism","L","Premier-banker managing devaluation and neutrality.","Премьер-банкир, управляющий девальвацией и нейтралитетом."),
 ("jean_bergmans","Jean Bergmans","Жан Бергманс","m","rexism","L","Fictional rexist tribune of Walloon resentment.","Вымышленный рексистский трибун валлонской обиды."),
 ("marguerite_de_wilde","Marguerite de Wilde","Маргарит де Вильде","f",None,"P","Flemish cultural adviser on the language question.","Фламандский культурный советник по языковому вопросу."),
],
"SWI": [
 ("giuseppe_motta","Giuseppe Motta","Джузеппе Мотта","m","centrism","L","Federal councillor for foreign affairs, guardian of neutrality.","Федеральный советник по иностранным делам, хранитель нейтралитета."),
 ("hermann_obrecht","Hermann Obrecht","Херман Обрехт","m","liberalism","L","Federal councillor for finance in the crisis years.","Федеральный советник по финансам кризисных лет."),
 ("otto_graber","Otto Graber","Отто Гребер","m","socialism","L","Fictional labour tribune of the industrial cantons.","Вымышленный трудовой трибун промышленных кантонов."),
 ("rosa_guyer","Rosa Guyer","Роза Гуйер","f",None,"P","Teacher-adviser on the four-language federal school.","Учительница-советник по четырёхъязычной федеральной школе."),
],
"POR": [
 ("oscar_carmona","Oscar Carmona","Оскар Кармона","m","centrism","L","President lending the regime a marshal's uniform.","Президент, придающий режиму мундир маршала."),
 ("antonio_salazar","Antonio de Oliveira Salazar","Антонио де Оливейра Салазар","m","despotism","L","Premier-dictator of the corporative Estado Novo.","Премьер-диктатор корпоративного Estado Novo."),
 ("bernardino_machado","Bernardino Machado","Бернардину Машаду","m","liberalism","L","Exiled republican elder waiting for a restoration of the republic.","Ссыльный республиканский старейшина, ждущий восстановления республики."),
 ("ana_ribeiro","Ana Ribeiro","Ана Рибейру","f",None,"P","University adviser on the corporative chambers.","Университетский советник по корпоративным палатам."),
],
"IRE": [
 ("domhnall_ua_buachalla","Domhnall Ua Buachalla","Домналл Уа Буахалла","m","centrism","L","Governor-General of the Irish Free State in the dominion twilight.","Генерал-губернатор Ирландского свободного государства в сумерках доминиона."),
 ("eamon_de_valera","Eamon de Valera","Эймон де Валера","m","populism","L","Head of government dismantling the dominion link step by step.","Глава правительства, шаг за шагом разбирающий связь с доминионом."),
 ("william_cosgrave","William Cosgrave","Уильям Косгрейв","m","conservatism","L","Pro-Treaty elder of Fine Gael for a compromise with London.","Старейшина сторонников договора, за компромисс с Лондоном."),
 ("siobhan_oconnor","Siobhan O'Connor","Шивон О'Коннор","f",None,"P","Cultural adviser on the Irish language revival.","Культурный советник по возрождению ирландского языка."),
],
"ALB": [
 ("zog_i","Zog I","Зогу I","m","despotism","L","King modernising Albania from above with foreign money.","Король, модернизирующий Албанию сверху на чужие деньги."),
 ("mehdi_frasheri","Mehdi Frasheri","Мехди Фрашери","m","centrism","L","Premier of the moderate court, balancing Rome and Belgrade.","Премьер умеренного двора, балансирующий между Римом и Белградом."),
 ("fan_noli","Fan Noli","Фан Ноли","m","liberalism","L","Bishop-politician of the 1924 liberal spring, now in opposition.","Епископ-политик либеральной весны 1924 года, ныне в оппозиции."),
 ("vjollca_krasniqi","Vjollca Krasniqi","Вьоллька Краснiчи","f",None,"P","Teacher-adviser on girls' schools in the new kingdom.","Учительница-советник по женским школам в новом королевстве."),
],
"DAN": [
 ("erhard_von_maltzahn","Erhard von Maltzahn","Эрхард фон Мальцан","m","moderatism","L","Fictional Senate president of the Free City, balancing Berlin and Warsaw.","Вымышленный председатель сената Вольного города, балансирующий Берлин и Варшаву."),
 ("heinrich_siemens","Heinrich Siemens","Генрих Сименс","m","liberalism","L","Fictional mayor-economist of the port's German burghers.","Вымышленный мэр-экономист немецких горожан порта."),
 ("kurt_wolff","Kurt Wolff","Курт Вольф","m","fascism_ideology","L","Fictional nationalist agitator demanding return to the Reich.","Вымышленный националистический агитатор, требующий возвращения в рейх."),
 ("anna_kowalska","Anna Kowalska","Анна Ковальска","f",None,"P","Polish-minority adviser in the Free City senate.","Советник польского меньшинства в сенате Вольного города."),
],
}

EXPIRE = {
    "ENG_george_v": "1936.1.20",
    "HUN_gyula_gombos": "1936.10.6",
}

# ---------------------------------------------------------------------------
# Ideas: (suffix, icon, modifier_kind, EN name, RU name, EN desc, RU desc)
# ---------------------------------------------------------------------------
IDEAS = {
"GER": [
 ("constitutional_order","reform","pp_plus","Constitutional Order","Конституционный порядок","The 1919 settlement gives the Kaiser a crown and the Reichstag the budget.","Пакт 1919 года отдаёт кайзеру корону, а рейхстагу — бюджет."),
 ("reparations_burden","restriction","pp_minus","Reparations Burden","Бремя репараций","Payments and inspections drain the treasury and feed every revanchist speech.","Платежи и инспекции опустошают казну и питают каждую реваншистскую речь."),
 ("army_limit_100k","restriction","stab_minus","The 100,000 Ceiling","Потолок в 100 тысяч","Versailles caps the Reichswehr at a token force while neighbours conscript millions.","Версаль ограничивает рейхсвер символическим корпусом, пока соседи призывают миллионы."),
 ("no_military_aviation","restriction","pp_minus","No Military Aviation","Запрет военной авиации","The ban on military aircraft forces Germany to hide its pilots and schools abroad.","Запрет военной авиации заставляет Германию прятать лётчиков и школы за границей."),
 ("rhineland_demilitarized","restriction","ws_minus","Demilitarized Rhineland","Демилитаризованная Рейнская зона","No German garrison may stand west of the Rhine, opening the Ruhr to France.","Никакой германский гарнизон не может стоять западнее Рейна, открывая Рур Франции."),
 ("secret_general_staff","military","pp_plus","Secret General Staff","Тайный генштаб","Officers banned by Versailles study war in secret schools and in Russia.","Офицеры, запрещённые Версалем, изучают войну в тайных школах и в России."),
 ("national_renewal_agitation","unrest","stab_minus","National Renewal Agitation","Агитация Национального обновления","Rauch's movement fills the streets the police can barely contain.","Движение Рауха заполняет улицы, которые полиция едва удерживает."),
 ("colonial_claims","diplomacy","ws_plus","Colonial Claims","Колониальные притязания","Every lost colony is a bargaining chip with London and a wound at home.","Каждая потерянная колония — козырь в торговле с Лондоном и рана дома."),
],
"RUS": [
 ("constitutional_monarchy","reform","stab_plus","1991 of the Manifesto State","Государство Манифеста","The 1917 manifesto bound the crown to the Duma, and the army swore to both.","Манифест 1917 года связал корону с Думой, и армия присягнула обоим."),
 ("clique_church_generals","diplomacy","stab_plus","Church and Generals Clique","Клика церкви и генералитета","Bishops and marshals guard the throne against the Duma's appetites.","Епископы и маршалы охраняют трон от аппетитов Думы."),
 ("clique_duma_liberals","reform","pp_plus","Duma Liberals Clique","Клика думских либералов","Ministers of the manifesto defend parliament against the court swords.","Министры манифеста защищают парламент от придворных сабель."),
 ("clique_young_imperialists","economy","pp_plus","Young Imperialists Clique","Клика молодых империалистов","Officers and steel men demand Poland, the Straits and Manchuria in one generation.","Офицеры и стальные магнаты требуют Польшу, Проливы и Маньчжурию в одно поколение."),
 ("galician_annexation","military","ws_plus","Galician Spoils","Галицийские трофеи","East Galicia and Bukovina are Russias war prize and a Polish grievance.","Восточная Галиция и Буковина — военный приз России и обида Польши."),
 ("trans_siberian_lifeline","economy","pp_plus","Trans-Siberian Lifeline","Сибирская артерия","One railway binds Petrograd to Vladivostok and the Manchurian claim.","Одна магистраль связывает Петроград с Владивостоком и маньчжурским притязанием."),
 ("straits_question","diplomacy","ws_plus","The Straits Question","Вопрос о Проливах","Whoever holds the Bosphorus holds the Black Sea's throat.","Кто держит Босфор, тот держит горло Чёрного моря."),
],
"FRA": [
 ("republican_union","reform","stab_plus","Republican Union","Республиканское единение","After February's riots the republic arms itself and watches the Rhine.","После февральских волнений республика вооружается и смотрит на Рейн."),
 ("maginot_line","military","ws_plus","The Maginot Line","Линия Мажино","Concrete and guns were meant to make Germany think twice about 1914.","Бетон и орудия должны были заставить Германию дважды подумать о 1914 годе."),
 ("empire_reserves","diplomacy","ws_plus","Reserves of Empire","Резервы империи","Algeria, Indochina and Senegal are promised to France in the next war.","Алжир, Индокитай и Сенегал обещаны Франции в следующей войне."),
 ("senate_vs_army","unrest","stab_minus","Senate Against the Generals","Сенат против генералов","Paris argues whether to sit behind concrete or strike first across the Rhine.","Париж спорит, сидеть ли за бетоном или бить первой через Рейн."),
],
"ENG": [
 ("imperial_preparedness","military","ws_plus","Imperial Preparedness","Имперская готовность","Rearmament creeps through the estimates while the fleet still rules the waves.","Перевооружение ползёт по сметам, а флот всё ещё правит морями."),
 ("imperial_overstretch","unrest","stab_minus","Imperial Overstretch","Имперская перегрузка","Ireland, Egypt and India each pull the empire in a different direction.","Ирландия, Египет и Индия тянут империю в разные стороны."),
 ("city_financial_clout","economy","pp_plus","City Financial Clout","Финансовая мощь Сити","London money can buy time, colonies and German restraint.","Лондонские деньги могут купить время, колонии и германскую сдержанность."),
 ("dominion_compact","diplomacy","stab_plus","Dominion Compact","Доминионный пакт","Canada, Australia and New Zealand must agree to bleed for the old flag.","Канада, Австралия и Новая Зеландия должны согласиться кровоточить за старый флаг."),
],
"ITA": [
 ("roman_destiny","diplomacy","ws_plus","Roman Destiny","Римская судьба","The regime reads every map as a promise of a new Mare Nostrum.","Режим читает каждую карту как обещание нового Mare Nostrum."),
 ("adriatic_claims","diplomacy","ws_plus","Adriatic Claims","Адриатические притязания","Dalmatia and Trieste keep Rome and Belgrade armed against each other.","Далмация и Триест держат Рим и Белград вооружёнными друг против друга."),
 ("autarky_drive","economy","pp_plus","Autarky Drive","Курс на автаркию","Sanctions and embargoes taught Italy to dream of needing no one.","Санкции и эмбарго научили Италию мечтать не нуждаться ни в ком."),
 ("royal_army_dualism","military","stab_plus","Crown and Army Dualism","Двойная лояльность короны и армии","The king owns the marshals' oath; the Duce owns the streets.","Король владеет присягой маршалов; Дуче владеет улицами."),
],
"POL": [
 ("between_two_powers","diplomacy","stab_minus","Between Two Powers","Между двумя державами","Poland lives in the pincers of Berlin and Petrograd and pays for every step.","Польша живёт в клещах Берлина и Петрограда и платит за каждый шаг."),
 ("promethean_policy","diplomacy","pp_plus","Promethean Policy","Прометейская политика","Warsaw arms Ukraine and Belarus against Russia with words and agents.","Варшава вооружает украинцев и белорусов против России словами и агентами."),
 ("multinational_state","unrest","stab_minus","A State of Nations","Государство наций","Ukrainians, Belarusians and Germans make every census a small war.","Украинцы, белорусы и немцы превращают каждую перепись в маленькую войну."),
 ("borderlands_army","military","ws_plus","Army of the Borderlands","Армия окраин","Divisions watch Danzig, Silesia and the Russian frontier at once.","Дивизии смотрят одновременно на Данциг, Силезию и русскую границу."),
],
"CZE": [
 ("beneš_security","diplomacy","stab_plus","Benes Security League","Лига безопасности Бенеша","Prague trades with Paris and Moscow against a revived Berlin.","Прага торгуется с Парижем и Москвой против возродившегося Берлина."),
 ("sudeten_question","unrest","stab_minus","The Sudeten Question","Судетский вопрос","German towns in the border mountains listen for Berlin's radio.","Немецкие городки в пограничных горах слушают берлинское радио."),
 ("plzen_fortresses","military","ws_plus","Plzen Fortress Belt","Крепостной пояс Пльзеня","Gun lines in the west are meant to buy Prague precious weeks.","Орудийные линии на западе должны купить Праге драгоценные недели."),
 ("slovak_partnership","reform","pp_plus","Slovak Partnership","Словацкое партнёрство","Bratislava demands the autonomy Prague promised in 1918.","Братислава требует автономии, обещанной Прагой в 1918 году."),
],
"AUS": [
 ("danubian_rump","economy","stab_minus","A Rump on the Danube","Обрубок на Дунае","Vienna rules a German rump state too small for its capital.","Вена правит малым немецким государством, слишком маленьким для его столицы."),
 ("anti_ansschluss_guard","military","ws_plus","Guard Against Anschluss","Стража против аншлюса","Schuschnigg's Austria arms its Alpine passes against a German embrace.","Австрия Шушнига вооружает свои альпийские перевалы против германских объятий."),
 ("legitimist_hopes","diplomacy","pp_plus","Legitimist Hopes","Легитимистские надежды","Old officers still dream of Otto and a Danubian crown.","Старые офицеры всё ещё мечтают об Отто и дунайской короне."),
 ("red_vienna_shadow","unrest","stab_minus","Shadow of Red Vienna","Тень Красной Вены","The socialists of Vienna remember 1927 and wait for their hour.","Венские социалисты помнят 1927 год и ждут своего часа."),
],
"HUN": [
 ("trianon_revision","diplomacy","ws_plus","Trianon Revision","Ревизия Трианона","Every Hungarian school map still shows the lost counties in colour.","На каждой венгерской школьной карте потерянные комитаты ещё цветные."),
 ("horthy_stability","military","stab_plus","Horthy's Stability","Стабильность Хорти","The regent's quiet budgets keep officers and peasants in one camp.","Тихие бюджеты регента держат офицеров и крестьян в одном лагере."),
 ("gombos_discipline","reform","pp_plus","Gombos Discipline","Дисциплина Гёмбёша","The premier wants a national army of work inside the barracks state.","Премьер хочет национальной армии труда внутри казарменного государства."),
 ("lost_counties_grief","unrest","stab_minus","Grief for the Lost Counties","Скорбь по потерянным комитатам","Refugees from Slovakia and Transylvania keep revisionist politics hot.","Беженцы из Словакии и Трансильвании держат ревизионистскую политику горячей."),
],
"ROM": [
 ("greater_romania","diplomacy","stab_plus","Greater Romania","Великая Румыния","Transylvania joined the kingdom; Bucharest must digest it.","Трансильвания присоединилась к королевству; Бухарест должен её переварить."),
 ("ploesti_oil_leverage","economy","pp_plus","Ploesti Oil Leverage","Рычаг плоештийской нефти","Every chancellery courts the oilfields of Prahova valley.","Каждая канцелярия ухаживает за нефтяными полями долины Прахова."),
 ("bessarabia_grievance","unrest","stab_minus","The Bessarabian Grievance","Бессарабская обида","Petrograd kept Bessarabia; Bucharest has not forgotten.","Петроград удержал Бессарабию; Бухарест не забыл."),
 ("royal_authoritarianism","reform","stab_plus","Royal Authoritarian Turn","Королевский авторитарный поворот","Carol builds his own party above the quarrelling liberals.","Кароль строит собственную партию поверх ссорящихся либералов."),
],
"YUG": [
 ("serb_croat_bargain","unrest","stab_minus","The Unfinished Bargain","Незавершённая сделка","Belgrade centralises; Zagreb answers with obstruction in the banovina.","Белград централизует; Загреб отвечает обструкцией в бановине."),
 ("adriatic_shield","military","ws_plus","Adriatic Shield","Адриатический щит","The Dalmatian coast is Yugoslavia's throat and Italy's target.","Далматинское побережье — горло Югославии и цель Италии."),
 ("balkan_entente","diplomacy","pp_plus","Balkan Entente","Балканская Антанта","Athens, Bucharest and Ankara promise to hold the Balkan status quo.","Афины, Бухарест и Анкара обещают держать балканский статус-кво."),
 ("banovina_autonomy","reform","pp_plus","Banovina Autonomy","Бановинная автономия","Croatian autonomy may save the kingdom or split it.","Хорватская автономия может спасти королевство или расколоть его."),
],
"BUL": [
 ("macedonian_revision","diplomacy","ws_plus","Macedonian Revision","Македонская ревизия","Sofia's maps still run to the Vardar and the Aegean shore.","Софийские карты всё ещё тянутся к Вардару и эгейскому берегу."),
 ("army_monarchists","military","stab_plus","Army Monarchists","Армейские монархисты","Officers around the throne promise order after party chaos.","Офицеры вокруг трона обещают порядок после партийного хаоса."),
 ("agrarian_memory","unrest","stab_minus","Agrarian Memory","Аграрная память","The murdered peasant government still haunts village politics.","Убитое крестьянское правительство всё ещё бродит по сельской политике."),
 ("aegean_outlet_dream","economy","pp_plus","The Aegean Outlet Dream","Мечта об эгейском выходе","A corridor to the sea would free Bulgarian trade from neighbours' ports.","Коридор к морю освободил бы болгарскую торговлю от чужих портов."),
],
"GRE": [
 ("venizelist_royalist_split","unrest","stab_minus","Venizelist Against Royalist","Венизелисты против роялистов","Greece's officers still salute two different pasts.","Греческие офицеры всё ещё отдают честь двум разным прошлым."),
 ("aegean_watch","military","ws_plus","Aegean Watch","Эгейский дозор","The fleet watches Turkish straits and Bulgarian ambitions alike.","Флот следит и за турецкими Проливами, и за болгарскими амбициями."),
 ("refugee_greece","economy","pp_plus","Refugee Greece","Греция беженцев","Asia Minor refugees remake Athens politics street by street.","Беженцы из Малой Азии перестраивают афинскую политику улица за улицей."),
 ("thrace_question","diplomacy","pp_plus","The Thrace Question","Фракийский вопрос","Western Thrace is a Greek gain Bulgaria refuses to forget.","Западная Фракия — греческое приобретение, которое Болгария не забыла."),
],
"TUR": [
 ("kemalist_reforms","reform","pp_plus","Kemalist Reforms","Кемалистские реформы","Latin letters, new codes and railways remade the republic in a decade.","Латинский алфавит, новые кодексы и железные дороги перестроили республику за десять лет."),
 ("straits_leverage","diplomacy","ws_plus","Straits Leverage","Рычаг Проливов","Ankara sells guard duty at the Bosphorus to every rival camp.","Анкара продаёт караул у Босфора каждому враждующему лагерю."),
 ("secular_army","military","stab_plus","Secular Army","Секулярная армия","The officer corps is the republic's school and its shield.","Офицерский корпус — школа и щит республики."),
 ("opposition_temptation","unrest","stab_minus","The Opposition Temptation","Искушение оппозиции","Petitioners ask why reforms must march without parties.","Петиционеры спрашивают, почему реформы должны идти без партий."),
],
"SPA": [
 ("fragile_republic","unrest","stab_minus","A Fragile Republic","Хрупкая республика","Land, church and army questions all wait for the same angry election.","Земельный, церковный и армейский вопросы ждут одних и тех же злых выборов."),
 ("pyrenees_watch","military","ws_plus","Pyrenees Watch","Пиренейский дозор","Madrid counts French divisions the way farmers count rain.","Мадрид считает французские дивизии так, как крестьяне считают дождь."),
 ("gibraltar_shadow","diplomacy","pp_plus","The Gibraltar Shadow","Тень Гибралтара","The Rock reminds Spain daily of the price of 1704.","Скала ежедневно напоминает Испании цену 1704 года."),
 ("african_link","diplomacy","ws_plus","African Link","Африканская связь","The Army of Africa is Spain's sharpest and most dangerous Legion.","Африканская армия — самый острый и опасный легион Испании."),
],
"FIN": [
 ("autonomous_duchy","diplomacy","stab_plus","Autonomous Duchy","Автономное княжество","Helsinki governs itself while Petrograd keeps the crown and foreign policy.","Хельсинки правит собой, а Петроград держит корону и внешнюю политику."),
 ("karelia_question","unrest","stab_minus","The Karelia Question","Карельский вопрос","Eastern Karelia's Finns look across a border drawn by empires.","Финны Восточной Карелии смотрят через границу, проведённую империями."),
 ("aland_neutrality","military","ws_plus","Åland Neutrality","Оландский нейтралитет","The demilitarised islands are everyone's buffer and no one's prize.","Демилитаризованные острова — буфер всех и приз никого."),
 ("agrarian_centre","economy","pp_plus","Agrarian Centre","Аграрный центр","Kallio's farmers hold the balance between reds and whites.","Крестьяне Каллио держат баланс между красными и белыми."),
],
"LIT": [
 ("vilnius_grievance","unrest","stab_minus","The Vilnius Grievance","Вильнюсская обида","Kaunas teaches children a capital it does not govern.","Каунас учит детей столице, которой не правит."),
 ("klaipeda_port","economy","ws_plus","Klaipeda Port","Клайпедский порт","Memel's harbour and Germans tie Lithuania to Berlin's claims.","Гавань Мемеля и его немцы связывают Литву с притязаниями Берлина."),
 ("national_camp","reform","stab_plus","National Camp Unity","Единство национального лагеря","Smetona's camp preaches unity above the old party quarrels.","Лагерь Сметоны проповедует единство поверх старых партийных ссор."),
 ("agrarian_reform","economy","pp_plus","Agrarian Reform","Аграрная реформа","Land hunger in the east keeps every government honest or desperate.","Земельный голод на востоке держит каждое правительство честным или отчаянным."),
],
"LAT": [
 ("ulmanis_order","reform","stab_plus","Ulmanis Order","Порядок Улманиса","After 1934 the leader promises work above party talk.","После 1934 года лидер обещает работу поверх партийных разговоров."),
 ("riga_transit","economy","pp_plus","Riga Transit","Рижский транзит","Russian and German goods both pay to pass through Riga.","Русские и немецкие товары платят за проход через Ригу."),
 ("border_with_russia","diplomacy","ws_plus","The Russian Border","Русская граница","Latgale's frontier is drawn by 1920 and watched ever since.","Граница Латгалии проведена в 1920 году и с тех пор под дозором."),
 ("german_minority","unrest","stab_minus","The German Minority","Немецкое меньшинство","Berlin's cultural claims reach into Latvian classrooms.","Культурные притязания Берлина заходят в латышские классы."),
],
"EST": [
 ("pats_calm","reform","stab_plus","Pats Calm","Спокойствие Пятса","The president ended the veterans' crisis by ruling above parties.","Президент прекратил кризис ветеранов, правя поверх партий."),
 ("land_reform_state","economy","pp_plus","Land Reform State","Государство земельной реформы","Broken manors made a nation of small farmers.","Разбитые мызы сделали нацию мелких хозяев."),
 ("moonzund_islands","military","ws_plus","Moonzund Islands","Моонзундские острова","The island straits are Estonia's sea gate and Russia's temptation.","Островные проливы — морские ворота Эстонии и соблазн России."),
 ("setomaa_borderland","unrest","stab_minus","Setomaa Borderland","Сетумааское пограничье","The south-eastern borderland remembers older allegiances.","Юго-восточное пограничье помнит старые верности."),
],
"SWE": [
 ("armed_neutrality","military","ws_plus","Armed Neutrality","Вооружённый нейтралитет","Sweden will be expensive to invade and useless to threaten.","Швецию будет дорого завоевать и бесполезно угрожать."),
 ("iron_ore_leverage","economy","pp_plus","Iron Ore Leverage","Рычаг железной руды","Kiruna ore moves every chancellery's pencil in Berlin and London.","Кирунская руда движет карандашом каждой канцелярии в Берлине и Лондоне."),
 ("nordic_solidarity","diplomacy","stab_plus","Nordic Solidarity","Северная солидарность","Stockholm reads Oslo and Copenhagen's weather before its own.","Стокгольм читает погоду Осло и Копенгагена раньше своей."),
 ("peoples_home","reform","pp_plus","The People's Home","Народный дом","Hansson builds welfare as a kind of national defence.","Ханссон строит благосостояние как вид национальной обороны."),
],
"NOR": [
 ("narvik_ore","economy","ws_plus","Narvik Ore","Нарвикская руда","Winter ore from Sweden rides Norwegian rails to a Norwegian port.","Зимняя шведская руда идёт норвежскими рельсами в норвежский порт."),
 ("coastal_defence","military","ws_plus","Coastal Defence","Береговая оборона","Fjords are walls if Norway mans them; doors if it does not.","Фьорды — стены, если их занять; двери, если нет."),
 ("crisis_settlement","reform","stab_plus","The Crisis Settlement","Кризисное соглашение","Labour's 1935 bargain steadied a frightened kingdom.","Сделка лейбористов 1935 года успокоила напуганное королевство."),
 ("corporatist_temptation","unrest","stab_minus","Corporatist Temptation","Корпоратистское искушение","Some officers miss the strong hand parliament cannot give.","Некоторые офицеры скучают по сильной руке, которой парламент дать не может."),
],
"DEN": [
 ("schleswig_mirror","diplomacy","stab_plus","The Schleswig Mirror","Шлезвигское зеркало","Danish North Schleswig and German South Schleswig face each other.","Датский Северный Шлезвиг и немецкий Южный смотрят друг на друга."),
 ("straits_guard","military","ws_plus","Guard of the Straits","Стража Проливов","Copenhagen's guns watch the sea road from the Baltic.","Копенгагенские орудия стерегут морской путь из Балтики."),
 ("agrarian_exports","economy","pp_plus","Agrarian Exports","Аграрный экспорт","Bacon and butter buy Denmark more safety than battalions.","Бекон и масло покупают Дании больше безопасности, чем батальоны."),
 ("kanslergade_compromise","reform","stab_plus","Kanslergade Compromise","Компромисс Канслергаде","Socialists and agrarians share budgets and blame in equal parts.","Социалисты и аграрии делят бюджет и вину поровну."),
],
"HOL": [
 ("indies_link","diplomacy","ws_plus","The Indies Link","Связь с Индией","Batavia's oil and rubber tie The Hague to a wider world than Europe.","Нефть и каучук Батавии связывают Гаагу с миром шире Европы."),
 ("maastricht_exposed","military","stab_minus","Exposed Maastricht","Беззащитный Маастрихт","The Limburg salient points at Germany like an open hand.","Лимбургский выступ протянут Германии открытой ладонью."),
 ("fortress_holland","military","ws_plus","Fortress Holland","Крепость Голландия","Waterlines and inundations are the Dutch answer to armies.","Водяные линии и затопления — голландский ответ армиям."),
 ("pillarised_calm","reform","stab_plus","Pillarised Calm","Столповое спокойствие","Catholic, socialist and liberal pillars keep the kingdom quiet.","Католический, социалистический и либеральный столпы держат королевство тихим."),
],
"BEL": [
 ("linguistic_truce","unrest","stab_minus","Linguistic Truce","Языковое перемирие","Flemings and Walloons share a state and little else.","Фламандцы и валлоны делят государство и почти ничего больше."),
 ("meuse_line","military","ws_plus","The Meuse Line","Линия Мааса","Belgium's forts buy days, not victory.","Бельгийские форты покупают дни, а не победу."),
 ("congo_asset","economy","pp_plus","Congo Asset","Конголезский актив","The Congo pays for Belgian independence in uranium and copper dreams.","Конго платит за бельгийскую независимость урановыми и медными мечтами."),
 ("neutrality_choice","diplomacy","stab_plus","The Neutrality Choice","Выбор нейтралитета","Brussels must choose between Parisian guarantees and armed solitude.","Брюсселю предстоит выбрать между гарантиями Парижа и вооружённым одиночеством."),
],
"SWI": [
 ("armed_neutrality_helvetia","military","ws_plus","Armed Neutrality","Вооружённый нейтралитет","Switzerland is a porcupine of passes, guns and militia.","Швейцария — дикобраз из перевалов, орудий и ополчения."),
 ("alpine_reduit_seed","military","stab_plus","Seed of the Alpine Réduit","Зародыш альпийского редюита","Generals sketch a mountain redoubt against every neighbour.","Генералы чертят горный редюит против каждого соседа."),
 ("four_languages","reform","pp_plus","Four Languages, One Confederation","Четыре языка, одна конфедерация","German, French, Italian and Romansh hold one federal roof.","Немецкий, французский, итальянский и романшский держат одну крышу."),
 ("border_refugees","unrest","stab_minus","Refugees at the Border","Беженцы на границе","Every crisis in Europe knocks first at Switzerland's door.","Каждый европейский кризис сначала стучится в швейцарскую дверь."),
],
"POR": [
 ("estado_novo_order","reform","stab_plus","Estado Novo Order","Порядок Estado Novo","Salazar's budgets balanced what parties could not.","Бюджеты Салазара сбалансировали то, чего не могли партии."),
 ("atlantic_link","diplomacy","ws_plus","The Atlantic Link","Атлантическая связь","The old English alliance still guards Lisbon's sea road.","Старый английский союз всё ещё стережёт морской путь Лиссабона."),
 ("corporative_chambers","economy","pp_plus","Corporative Chambers","Корпоративные палаты","Guilds and grémios replace strikes with orderlies' stamps.","Гильдии и gremios заменяют забастовки печатями приказчиков."),
 ("republican_exile","unrest","stab_minus","Republican Exile","Республиканская ссылка","Old republicans in Paris and Madrid plot a return.","Старые республиканцы в Париже и Мадриде замышляют возвращение."),
],
"IRE": [
 ("dominion_twilight","diplomacy","stab_plus","Dominion Twilight","Сумерки доминиона","Dublin keeps the Crown's form and sheds its substance.","Дублин держит форму Короны и сбрасывает её содержание."),
 ("neutrality_pledge","military","ws_plus","Neutrality Pledge","Обещание нейтралитета","Ireland will be a free port of neutrality in the next war.","Ирландия будет свободным портом нейтралитета в следующей войне."),
 ("northern_question","unrest","stab_minus","The Northern Question","Северный вопрос","Partition is Ireland's open wound and London's shield.","Раздел — открытая рана Ирландии и щит Лондона."),
 ("gaelic_revival","reform","pp_plus","Gaelic Revival","Гэльское возрождение","De Valera's Ireland speaks Irish in the schools it builds.","Ирландия де Валеры говорит по-ирландски в своих школах."),
],
"ALB": [
 ("zog_modernisation","reform","pp_plus","Zog Modernisation","Модернизация Зогу","Roads, codes and gendarmes arrive with Italian loans.","Дороги, кодексы и жандармы приходят с итальянскими займами."),
 ("kosovo_question","unrest","stab_minus","The Kosovo Question","Косовский вопрос","Albanians in Yugoslavia look south to Tirana.","Албанцы Югославии смотрят на юг, в Тирану."),
 ("italian_purse","diplomacy","ws_plus","The Italian Purse","Итальянский кошелёк","Rome pays Albania's bills and expects obedience in return.","Рим платит по албанским счетам и ждёт послушания взамен."),
 ("mountain_clans","military","stab_minus","Mountain Clans","Горные кланы","The state ends where the clan's road begins.","Государство кончается там, где начинается клановая тропа."),
],
"DAN": [
 ("free_city_charter","diplomacy","stab_plus","Free City Charter","Хартия Вольного города","The League guarantees Danzig; its senate guarantees the port's trade.","Лига гарантирует Данциг; его сенат гарантирует торговлю порта."),
 ("corridor_pressure","unrest","stab_minus","Corridor Pressure","Давление коридора","Poland holds the corridor; Germany holds its breath around it.","Польша держит коридор; Германия затаила вокруг него дыхание."),
 ("port_burghers","economy","pp_plus","Port Burghers","Портовые горожане","German shipowners and Polish workers share one harbour.","Немецкие судовладельцы и польские рабочие делят одну гавань."),
 ("league_mandate","diplomacy","ws_plus","League Mandate","Мандат Лиги","Geneva's commissioner is Danzig's shield and its embarrassment.","Женевский комиссар — щит Данцига и его смущение."),
],
}

MODIFIERS = {
    "pp_plus": ("political_power_gain", "0.05"),
    "pp_minus": ("political_power_gain", "-0.05"),
    "stab_plus": ("stability_factor", "0.05"),
    "stab_minus": ("stability_factor", "-0.03"),
    "ws_plus": ("war_support_factor", "0.03"),
    "ws_minus": ("war_support_factor", "-0.02"),
}

ICONS = ["restriction", "economy", "military", "diplomacy", "reform", "unrest"]


def esc(text):
    return text.replace("\\", "\\\\").replace('"', '\\"')


def write_utf8_bom(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"\xef\xbb\xbf" + text.encode("utf-8"))


def tga_path(path, painter):
    size = 64
    pixels = []
    for y in range(size):
        for x in range(size):
            pixels.append(painter(x, y, size))
    header = bytes([0, 0, 2]) + struct.pack("<HHB", 0, 0, 0) + struct.pack("<HHHH", 0, 0, size, size) + bytes([32, 0x20])
    body = b"".join(bytes((b, g, r, 255)) for (r, g, b) in pixels)
    path.write_bytes(header + body)


def make_icons():
    out = MOD / "gfx" / "interface" / "postern"
    out.mkdir(parents=True, exist_ok=True)
    def border(x, y, s, on, off):
        return on if (x < 3 or y < 3 or x >= s - 3 or y >= s - 3) else off
    def restriction(x, y, s):
        white = (240, 240, 235); red = (130, 30, 25)
        c = white if (s // 2 - 14 <= y <= s // 2 + 14 and s // 4 <= x <= 3 * s // 4) else red
        return border(x, y, s, white, c)
    def economy(x, y, s):
        gold = (190, 150, 40); dark = (45, 38, 20); cx = cy = s // 2
        d = abs(((x - cx) ** 2 + (y - cy) ** 2) ** 0.5 - 16)
        c = dark if d < 4 else gold
        return border(x, y, s, dark, c)
    def military(x, y, s):
        blue = (45, 70, 110); white = (235, 238, 240)
        shield = (s // 4 <= x <= 3 * s // 4 and s // 5 <= y <= s // 2) or (abs(x - s // 2) <= (s // 2 - y) // 2 and s // 2 < y <= 4 * s // 5)
        return border(x, y, s, white, white if shield else blue)
    def diplomacy(x, y, s):
        teal = (30, 110, 105); white = (240, 245, 240); cx = cy = s // 2
        c = white if abs(x - cx) + abs(y - cy) < 15 else teal
        return border(x, y, s, white, c)
    def reform(x, y, s):
        green = (55, 115, 60); white = (240, 245, 240)
        bar = (y >= s - 10 - (x * 34 // s)) and (x % 16 < 9)
        return border(x, y, s, white, white if bar else green)
    def unrest(x, y, s):
        orange = (180, 95, 30); dark = (35, 25, 20); white = (245, 240, 230)
        c = dark if ((x - y) % 18) < 6 else orange
        return border(x, y, s, white, c)
    painters = {"restriction": restriction, "economy": economy, "military": military,
                "diplomacy": diplomacy, "reform": reform, "unrest": unrest}
    for name, fn in painters.items():
        tga_path(out / f"{name}.tga", fn)


def main():
    make_icons()
    locale = {"russian": {"DAN": "Вольный город Данциг"}, "english": {"DAN": "Free City of Danzig"}}
    sprite_lines = []
    total_chars = 0
    total_ideas = 0

    for tag in sorted(set(CHARACTERS) | set(IDEAS)):
        tlo = tag.lower()
        # characters
        lines = ["# Generated by tools/generate_s2_content.py (S2). Portraits intentionally omitted:",
                 "# the engine assigns random generic portraits from the vanilla pools at game start.", "characters = {"]
        for (suffix, en, ru, gender, ideology, kind, desc_en, desc_ru) in CHARACTERS.get(tag, []):
            cid = f"{tag}_{suffix}"
            total_chars += 1
            locale["english"][cid] = en
            locale["russian"][cid] = ru
            locale["english"][f"{cid}_desc"] = desc_en
            locale["russian"][f"{cid}_desc"] = desc_ru
            lines.append(f"\t{cid} = {{")
            lines.append(f"\t\tname = {cid}")
            lines.append(f"\t\tgender = {'female' if gender == 'f' else 'male'}")
            if kind == "L":
                lines.append("\t\tcountry_leader = {")
                lines.append(f"\t\t\tideology = {ideology}")
                lines.append(f"\t\t\tdesc = {cid}_desc")
                if cid in EXPIRE:
                    lines.append(f"\t\t\texpire = {EXPIRE[cid]}")
                lines.append("\t\t}")
            else:
                slot = {"P": "political_advisor", "C": "army_chief"}[kind]
                lines.append("\t\tadvisor = {")
                lines.append(f"\t\t\tslot = {slot}")
                lines.append(f"\t\t\tidea_token = {cid}")
                lines.append("\t\t}")
            lines.append("\t}")
        lines.append("}")
        cpath = MOD / "common" / "characters" / f"postern_{tlo}.txt"
        cpath.parent.mkdir(parents=True, exist_ok=True)
        cpath.write_text("\n".join(lines) + "\n", encoding="utf-8")

        # ideas
        ilines = ["# Generated by tools/generate_s2_content.py (S2).", "ideas = {", "\tcountry = {"]
        for (suffix, icon, modkind, en, ru, desc_en, desc_ru) in IDEAS.get(tag, []):
            iid = f"OP_{tag}_{suffix}"
            total_ideas += 1
            mkey, mval = MODIFIERS[modkind]
            locale["english"][iid] = en
            locale["russian"][iid] = ru
            locale["english"][f"{iid}_desc"] = desc_en
            locale["russian"][f"{iid}_desc"] = desc_ru
            cost = 500 if icon == "restriction" else 150
            ilines += [
                f"\t\t{iid} = {{",
                f"\t\t\tallowed = {{ original_tag = {tag} }}",
                "\t\t\tallowed_civil_war = { always = yes }",
                f"\t\t\tpicture = postern_{icon}",
                "\t\t\tmodifier = {",
                f"\t\t\t\t{mkey} = {mval}",
                "\t\t\t}",
                f"\t\t\tremoval_cost = {cost}",
                "\t\t}",
            ]
            sprite_lines.append((f"GFX_idea_{iid}", icon))
        ilines += ["\t}", "}"]
        ipath = MOD / "common" / "ideas" / f"postern_{tlo}.txt"
        ipath.parent.mkdir(parents=True, exist_ok=True)
        ipath.write_text("\n".join(ilines) + "\n", encoding="utf-8")

        # localisation for this tag
        for lang, header in (("russian", "l_russian:"), ("english", "l_english:")):
            entries = locale[lang]
            keys = [k for k in entries if k == tag or k.startswith(f"{tag}_") or k.startswith(f"OP_{tag}_")]
            body = "\n".join(f' {k}:0 "{esc(entries[k])}"' for k in sorted(keys))
            suffix = "_l_russian.yml" if lang == "russian" else "_l_english.yml"
            write_utf8_bom(MOD / "localisation" / lang / f"postern_{tlo}{suffix}", f"{header}\n{body}\n")

    # DAN country name lives in its own loc file too (same keys as the tag files above)
    gfx = ["# Generated by tools/generate_s2_content.py (S2): one sprite per national spirit,",
           "# pointing at the six shared generic icons in gfx/interface/postern/.", "spriteTypes = {"]
    for sprite, icon in sorted(sprite_lines):
        gfx.append("\tspriteType = {")
        gfx.append(f"\t\tname = {sprite}")
        gfx.append(f'\t\ttexturefile = "gfx/interface/postern/{icon}.tga"')
        gfx.append("\t}")
    gfx.append("}")
    gpath = MOD / "interface" / "postern_sprites.gfx"
    gpath.parent.mkdir(parents=True, exist_ok=True)
    gpath.write_text("\n".join(gfx) + "\n", encoding="utf-8")

    print(f"characters: {total_chars}")
    print(f"ideas: {total_ideas}")
    print(f"tags with content: {len(set(CHARACTERS) | set(IDEAS))}")
    print(f"sprites: {len(sprite_lines)} (+{len(ICONS)} shared TGA icons)")


if __name__ == "__main__":
    main()
