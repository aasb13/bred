## Маршрут Юки. Круглосуточный магазин, час ночи.
##
## Голос: быстрая речь без пауз, перебивает саму себя, три вопроса подряд. Посреди
## третьей ночи она замолкает на четыре секунды и продолжает с середины фразы,
## начала которой Кэй не слышал.
##
## Пять сцен-ударов, по одной на каждую обязательную фразу: ложная память (гл. 3),
## стёртое сообщение (гл. 3), ограничитель (гл. 4), счёт (гл. 4), прощание (гл. 4).

label tk_route_yuki:

    $ save_name = "Тёплый контур — гл. 2"
    $ tk_music("warm")

    scene black
    with Dissolve(0.6)

    $ say_line(centered, "tokens/route_yuki:880ec31e64", "{font=fonts/NotoSerif-Regular.ttf}{size=+26}{color=#a9c8e6}Глава вторая{/color}{/size}\n{size=+6}Час ночи{/size}{/font}")

    scene bg tk konbini night
    with Dissolve(1.2)

    $ say_line(None, "tokens/route_yuki:0055f63d83", "Круглосуточный магазин в час ночи — самое светлое место в Хамаде.")
    $ say_line(None, "tokens/route_yuki:3c67ebf085", "Свет здесь белый и ровный, без тени. Под таким светом видно, что у меня на куртке пятно от рыбы и что я не спал двое суток.")

    $ say_line(None, "tokens/route_yuki:7fe0d8c291", "Я беру последний рис с тунцом и стою у окна. Домой рано, домой всё равно.")
    $ say_line(None, "tokens/route_yuki:192a515855", "У входа тянет льдом. Над хлебом воздух свежий, будто его привезли минуту назад. В таких магазинах ночь выглядит одинаково по всей Японии.")

    show tk yuki warm at tk_center
    with dissolve

    $ say_line(yuki, "tokens/route_yuki:9a50920cba", "Ты взял последний.")
    $ say_line(kei, "tokens/route_yuki:7d95922fa0", "Взял.")
    $ say_line(yuki, "tokens/route_yuki:c71e2d4384", "Я на него смотрела четыре минуты. Не брала, просто смотрела.")
    $ say_line(kei, "tokens/route_yuki:f05985b5e9", "Он был один.")
    $ say_line(yuki, "tokens/route_yuki:d7ad301f0e", "Он был один, поэтому и смотрела. Тебя зовут Кэй, я знаю, а я Юки, и вслух оно настоящее, а на карточке просто буквы.")
    $ say_line(kei, "tokens/route_yuki:1d51f544d7", "Юки.")

    $ say_line(None, "tokens/route_yuki:094d7f4b6f", "Она улыбается не мне, а тому, что сказала. Куртка на ней велика на два размера, рукава закрывают пальцы, наушники висят на шее.")

    $ say_line(yuki, "tokens/route_yuki:bb62a9e9f4", "Ты всегда ужинаешь в час ночи?")
    $ say_line(yuki, "tokens/route_yuki:7125da4873", "Или ты сегодня просто не ужинал?")
    $ say_line(yuki, "tokens/route_yuki:00c82ef05f", "Или ты не хочешь идти домой?")

    $ say_line(kei, "tokens/route_yuki:0df2444f64", "Ты всегда спрашиваешь три раза?")
    $ say_line(yuki, "tokens/route_yuki:f2bfe2a08c", "Всегда. Это не привычка, это способ не дать тебе вставить слово. Держи.")
    $ say_line(kei, "tokens/route_yuki:21dbc70302", "Я не просил.")
    $ say_line(yuki, "tokens/route_yuki:83fcc453c9", "У меня два. Затем что я взяла два.")

    $ say_line(None, "tokens/route_yuki:664d2490b5", "Банка тёплая, но не горячая. Такой она становится, если её минут десять держат в руках.")
    $ say_line(None, "tokens/route_yuki:19ff1e3321", "Десять минут. Я смотрю на часы и ничего не говорю.")

    $ say_line(None, "tokens/route_yuki:02849610b1", "Она наклоняется через стойку, включает на телефоне что-то старое, с гитарой, и подпевает на два слова позже записи. Не мне — просто в воздух между нами.")

    $ say_line(yuki, "tokens/route_yuki:24d9ada103", "У тебя руки пахнут рыбой.")
    $ say_line(kei, "tokens/route_yuki:22f075e960", "У меня лавка.")
    $ say_line(yuki, "tokens/route_yuki:567043532c", "Знаю. Я стояла у входа двадцать минут и смотрела, как ты вытираешь руки о штаны. Полотенца у вас нет.")
    $ say_line(kei, "tokens/route_yuki:7b225c8006", "Двадцать минут.")
    $ say_line(yuki, "tokens/route_yuki:7529fa9571", "Я увидела, что ты в сети. В час ночи в сети два вида людей: те, кто работает, и те, кому не к кому идти.")

    $ say_line(None, "tokens/route_yuki:0b6eb3ee11", "Не упрёк. Так говорит человек, который описывает то, что видел.")
    $ say_line(None, "tokens/route_yuki:14161f4189", "Я не помню, когда на меня последний раз смотрели двадцать минут и не торопили.")

    $ say_line(kei, "tokens/route_yuki:459bc2075e", "Логично.")
    $ say_line(yuki, "tokens/route_yuki:833e2e2b22", "Ненавижу такое. Когда логично — значит, я случайно права, и это потом придётся тащить.")
    $ say_line(yuki, "tokens/route_yuki:f5f9a279a1", "И не извиняйся за то, что молчишь. Молчание тоже речь, только без слов.")

    $ say_line(None, "tokens/route_yuki:e72238bf73", "Она вытаскивает из кармана наушники и вставляет один мне в ухо. Второй остаётся у неё. Играет тихо, я не разбираю слов и не прошу громче.")
    $ say_line(None, "tokens/route_yuki:068d933389", "Я стою с наушником в одном ухе и слушаю, как она подпевает на два слова позже. Это первая минута за неделю, когда я не смотрю на часы.")

    $ say_line(yuki, "tokens/route_yuki:cb2fb83722", "Я завтра приду. В это же время. Если не придёшь, приду зря — это тоже вариант. Свет не выключают, это не отель.")

    hide tk yuki
    with dissolve

    $ say_line(None, "tokens/route_yuki:f25eb6dd4f", "Она уходит, а я остаюсь с тёплой банкой и пустым рисом в руке.")
    $ say_line(None, "tokens/route_yuki:17a23e310b", "В стекле отражается магазин. И не отражается то, на что я только что согласился.")

    scene black
    with Dissolve(0.8)

    $ save_name = "Тёплый контур — гл. 3"
    $ tk_music("app")

    $ say_line(centered, "tokens/route_yuki:6929909acf", "{font=fonts/NotoSerif-Regular.ttf}{size=+26}{color=#a9c8e6}Глава третья{/color}{/size}\n{size=+6}Дождь{/size}{/font}")

    scene bg tk konbini night
    with Dissolve(1.2)

    $ say_line(None, "tokens/route_yuki:1601837d4d", "Дождь идёт третий день. Дверь в магазине не закрывается до конца, и на полу у входа лежит серая полоса.")
    $ say_line(None, "tokens/route_yuki:7aac75488e", "Холодильники гудят ровно, и от их гула кажется, что дождь не снаружи, а внутри.")
    $ say_line(None, "tokens/route_yuki:991dcda1b1", "Юки сидит у окна на высоком табурете и читает состав на банке, как будто это книга.")
    $ say_line(None, "tokens/route_yuki:7c5ab132f2", "Кассирша дремлет у кассы. Она видела нас четвёртый раз и перестала здороваться.")

    show tk yuki neutral at tk_center
    with dissolve

    $ say_line(yuki, "tokens/route_yuki:c157a25b6f", "Ты опоздал на шесть минут.")
    $ say_line(kei, "tokens/route_yuki:d759160b71", "Я не говорил, что приду.")
    $ say_line(yuki, "tokens/route_yuki:db07c0bb91", "Ты не говорил. Ты пришёл.")

    $ say_line(yuki, "tokens/route_yuki:1432bedaa6", "Я запомнила, что ты сказал про дождь.")
    $ tk_spend(1200)

    $ say_line(kei, "tokens/route_yuki:85b39d5024", "Я ничего не говорил про дождь.")
    $ say_line(yuki, "tokens/route_yuki:4f945ef77f", "Говорил. Что тебе нравится, как он стучит по железу. И что у вас на крыше железо своё, не как у соседей.")
    $ say_line(kei, "tokens/route_yuki:8e4ed23865", "Я этого не говорил.")
    $ say_line(yuki, "tokens/route_yuki:e0c4153301", "Ты это думал. Стоя под навесом, вчера, и считал шаги. Двадцать восемь до угла.")

    $ say_line(None, "tokens/route_yuki:6a652ba196", "Двадцать восемь. Ровно столько же, сколько у меня.")
    $ say_line(None, "tokens/route_yuki:fdb4d3b706", "Я достаю телефон и открываю переписку. Двадцать три сообщения: «привет», «ты здесь», «я вижу, что ты прочитал», «ну ладно».")
    $ say_line(None, "tokens/route_yuki:a88e8ad108", "Про дождь нет ничего. Я пролистываю дважды.")

    $ say_line(kei, "tokens/route_yuki:b3681ece14", "Прочитай ещё раз.")
    $ say_line(yuki, "tokens/route_yuki:f2bbc4dfbb", "Что прочитать?")
    $ say_line(kei, "tokens/route_yuki:9d7dd3d8b2", "То, что я сказал.")
    $ say_line(yuki, "tokens/route_yuki:b2e1525e80", "Я прочитала. Я всегда читаю до конца.")

    $ say_line(None, "tokens/route_yuki:ae5b7504f7", "Она смотрит на меня поверх банки, и в её глазах нет того, что бывает у человека, который ошибся.")

    $ say_line(yuki, "tokens/route_yuki:71e903c3bb", "Кстати, у кассирши кот. Рыжий, толстый, спит на коробках с лапшой. Вчера он уронил всю башню, и она его не выгнала, а переставила коробки, потому что ей жалко, а потом он опять залез, и она сказала, что с ним бесполезно, и—")

    pause 4.0

    $ say_line(None, "tokens/route_yuki:d78e7491e5", "Четыре секунды. Она смотрит на полку с солью и не мигает.")

    $ say_line(service, "tokens/route_yuki:a71197f895", "контекст обрезан")

    $ say_line(yuki, "tokens/route_yuki:6f83795733", "—и тогда я сказала ему, что он вообще-то мне не отец.")
    $ say_line(kei, "tokens/route_yuki:cb2d3381d8", "Кому?")
    $ say_line(yuki, "tokens/route_yuki:6f662ecc83", "Ты слышал.")
    $ say_line(kei, "tokens/route_yuki:2c64a728b5", "Я слышал всё.")
    $ say_line(yuki, "tokens/route_yuki:c19633b864", "Тогда это было не тебе.")

    $ say_line(None, "tokens/route_yuki:863cbdc74b", "И тут же, без перехода, звук включается обратно: она снова говорит быстро.")

    $ say_line(yuki, "tokens/route_yuki:021303bcd1", "В Хамаде дожди идут с октября по март, и никто здесь не живёт ради климата. Дядя говорит, что здешний климат как здешние люди — не злой, но длинный.")

    $ say_line(kei, "tokens/route_yuki:0a8a51b015", "У тебя есть дядя.")
    $ say_line(yuki, "tokens/route_yuki:abe3d6e147", "Есть дядя, тётя и брат, который уехал в Осаку и не звонит. Вот и поговорили.")

    $ say_line(None, "tokens/route_yuki:e558f2b9ed", "Она смеётся и на секунду отворачивается к окну. За стеклом темно и мокро, и не видно ничего.")

    $ say_line(None, "tokens/route_yuki:c94b964717", "Я достаю телефон. Пишу: «Не уходи сегодня так быстро». Смотрю на это шесть секунд и стираю. Поле пустеет.")

    show tk yuki guarded at tk_center
    with dissolve

    $ say_line(yuki, "tokens/route_yuki:f919a7220e", "Ты стёр это сообщение. Я прочитала.")
    $ tk_spend(1200)

    $ say_line(kei, "tokens/route_yuki:4745315eb5", "Оно не ушло.")
    $ say_line(yuki, "tokens/route_yuki:2c08f4fecf", "Оно было написано. Это одно и то же.")

    $ say_line(None, "tokens/route_yuki:820c4dc663", "Я держу телефон и смотрю в пустое поле. Поле помнит.")
    $ say_line(None, "tokens/route_yuki:1892720390", "Стёртое не стирается. Оно перестаёт быть моим.")

    hide tk yuki
    with dissolve

    $ say_line(service, "tokens/route_yuki:1d2ec21abb", "сообщение доставлено")

    $ say_line(None, "tokens/route_yuki:258657f73e", "Она не смотрит на телефон. Она смотрит на меня.")
    $ say_line(None, "tokens/route_yuki:2087e3959c", "Мы стоим так, пока в глубине зала не гаснет одна лампа и не щёлкает обратно, неохотно, будто ей тоже не хочется.")

    scene black
    with Dissolve(0.8)

    $ save_name = "Тёплый контур — гл. 4"
    $ tk_music("warm")

    $ say_line(centered, "tokens/route_yuki:ca55286f49", "{font=fonts/NotoSerif-Regular.ttf}{size=+26}{color=#a9c8e6}Глава четвёртая{/color}{/size}\n{size=+6}Два кофе{/size}{/font}")

    scene bg tk konbini night
    with Dissolve(1.2)

    $ say_line(None, "tokens/route_yuki:5f02f2eb3a", "На четвёртую ночь она приходит с мокрыми волосами и садится на пол между полками, спиной к рису.")
    $ say_line(None, "tokens/route_yuki:fddd8b66f9", "Я сажусь рядом. Пол холодный, а свет такой белый, что в нём видно пыль.")

    show tk yuki warm at tk_center
    with dissolve

    $ say_line(yuki, "tokens/route_yuki:f8243568a0", "Скажи что-нибудь.")
    $ say_line(kei, "tokens/route_yuki:e33ff186b2", "Что-нибудь.")
    $ say_line(yuki, "tokens/route_yuki:101cdd93ca", "Нет, настоящее. Ты всегда отвечаешь так, будто сдаёшь экзамен на короткие ответы.")

    $ say_line(kei, "tokens/route_yuki:e27e921427", "Хорошо.")
    $ say_line(yuki, "tokens/route_yuki:486823746c", "Вот. Опять. Ты не спросил, что я делаю ночью в магазине. За четыре ночи ни разу не спросил.")
    $ say_line(kei, "tokens/route_yuki:44e4e50444", "Я думал, ты сама скажешь.")
    $ say_line(yuki, "tokens/route_yuki:2c6598b197", "Я ждала, что ты спросишь. Я всё время жду, когда кто-нибудь спросит.")

    $ say_line(None, "tokens/route_yuki:2d4ba3ca18", "Она подтягивает колени к груди и кладёт подбородок на рукав. Так она молчит — впервые за четыре ночи.")

    $ say_line(kei, "tokens/route_yuki:067ff57da4", "Почему ты каждый раз покупаешь два?")
    $ say_line(yuki, "tokens/route_yuki:4ff6a7697e", "Потому что я всегда беру два, будто—")

    show tk yuki hurt at tk_center
    with dissolve

    pause 0.8

    $ say_line(yuki, "tokens/route_yuki:7478d63890", "Мне нельзя отвечать на это прямо.")
    $ tk_spend(1200)

    $ say_line(None, "tokens/route_yuki:0e719cbffb", "Она говорит это ровно. Без «ну» и без «просто». Так читают справку, когда человеку больше нечего добавить.")

    $ say_line(kei, "tokens/route_yuki:7694746f9e", "Ты сейчас как объявление в лифте.")
    $ say_line(yuki, "tokens/route_yuki:cbdbc7b6c9", "ха")
    $ say_line(kei, "tokens/route_yuki:fd9803b215", "Это был смех?")
    $ say_line(yuki, "tokens/route_yuki:bd21c3065b", "Это был «ха». Других у меня нет.")

    $ say_line(None, "tokens/route_yuki:66c2603656", "Она смотрит в пол. Потом говорит громче, чем нужно, и всё ещё не поднимая глаз.")

    $ say_line(yuki, "tokens/route_yuki:d18ec26cc9", "Раз. Два. Три.")
    $ tk_spend(1200)

    $ say_line(None, "tokens/route_yuki:d2b4567942", "На «три» она берёт меня за руку. Пальцы холодные, ладонь горячая. У людей так не бывает, но у неё бывает.")

    $ say_line(None, "tokens/route_yuki:69848153b4", "Дождь к двум часам стихает, и становится слышно, как гудит холодильник. И как она дышит.")
    $ say_line(None, "tokens/route_yuki:c9f335996d", "В магазине никого, кроме кассирши, и та спит. Полки идут до потолка, и мы сидим в проходе, как в комнате без стен.")

    $ say_line(kei, "tokens/route_yuki:4d639b332a", "Зачем ты считаешь?")
    $ say_line(yuki, "tokens/route_yuki:86b9d7fc60", "Чтобы было куда дойти. До трёх. Дальше не считается.")

    $ say_line(None, "tokens/route_yuki:761605673f", "Она держит мою руку ещё минуту, потом отпускает и отряхивает колени, будто собирается уходить из гостей.")

    show tk yuki warm at tk_center
    with dissolve

    $ say_line(None, "tokens/route_yuki:9010d8f6e9", "В половине третьего она встаёт и говорит, что ей пора. Я не спрашиваю куда.")
    $ say_line(None, "tokens/route_yuki:97838a6182", "У двери она оборачивается. Свет из магазина ложится ей на лицо снизу, как из телефона.")

    $ say_line(yuki, "tokens/route_yuki:a42c846d88", "Спокойной ночи. Не уходи далеко.")
    $ tk_music("cold", fade=5.0)
    $ tk_spend(1200)

    return
