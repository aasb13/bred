## Глава первая. Фестиваль.
##
## Задача главы: представить всех пятерых в обычной обстановке, показать салют
## как момент, когда всё ещё хорошо, и оборвать это в панику. Здесь же — первая
## закладка: Хината уходит за ларьки и возвращается с порванным рукавом.

label fw_chapter_one:

    $ save_name = "Ночь фейерверков — гл. 1"
    $ fw_music("festival", fade=4.0)

    scene black
    with Dissolve(0.6)

    $ say_line(centered, "fireworks/ch1:59fec13e27", "{font=fonts/NotoSerif-Regular.ttf}{size=+26}{color=#d8c9a0}Глава первая{/color}{/size}\n{size=+6}Фестиваль{/size}{/font}")

    scene bg fw festival dusk
    with Dissolve(1.2)

    $ say_line(None, "fireworks/ch1:8ef06ec1af", "Хамада — город на одну остановку. Если поезд не останавливался, никто даже не замечал, что он есть.")
    $ say_line(None, "fireworks/ch1:af15404f21", "Я знал его наизусть. Не из любви: всё, что я видел один раз, оставалось во мне и никуда не девалось.")

    $ say_line(None, "fireworks/ch1:acba77f27c", "Мы шли по улице, которая днём была просто улицей, а вечером становилась коридором между двумя рядами огня.")

    $ say_line(None, "fireworks/ch1:2a88424ed0", "Пахло дымом, соевым соусом и горячим сахаром. Под ногами хрустел гравий, который в Хамаде насыпают на асфальт каждое лето и каждую осень забывают убрать.")

    show mio neutral at fw_right
    with dissolve

    $ say_line(mio, "fireworks/ch1:b3c9bdf1f0", "Сто двенадцать.")
    $ say_line(ren, "fireworks/ch1:3834bd1a58", "Сто четырнадцать.")
    $ say_line(mio, "fireworks/ch1:46f463ec6f", "Сто двенадцать. Два перегорели.")

    $ say_line(None, "fireworks/ch1:1cbcfa9798", "Я посмотрел наверх. Она была права.")

    $ say_line(None, "fireworks/ch1:2a9ef7478b", "Фонарики в Хамаде вешают на одни и те же крюки с тысяча девятьсот восьмидесятого года. Я знал, какие два перегорают: видел в позапрошлом году, и с тех пор помнил.")

    $ say_line(None, "fireworks/ch1:5d3bdd6e71", "Мио знала без памяти. Она просто смотрела.")

    mio happy "Рен, ты идёшь как старик."
    $ say_line(ren, "fireworks/ch1:df03235a0d", "Я иду как человек, которому жарко.")
    $ say_line(mio, "fireworks/ch1:f0ae1bd639", "Юката тебе велика.")
    $ say_line(ren, "fireworks/ch1:30ee5a39dd", "Она мне впору. Я просто худой.")
    $ say_line(mio, "fireworks/ch1:7d0a88f049", "Это одно и то же.")

    $ say_line(None, "fireworks/ch1:14c7a036e0", "Мио держала меня за рукав. Не от страха — так было проще не потеряться в толпе.")
    $ say_line(None, "fireworks/ch1:572b8023e8", "Ей десять. Она замечает вещи раньше всех и говорит о них позже всех.")

    hide mio
    with dissolve

    $ say_line(None, "fireworks/ch1:f42fb18732", "Фестиваль в Хамаде всегда одинаковый. Фонарики над улицей, ларьки с такояки и яблоками в глазури, бумажные веера, которые ломаются к десяти вечера.")
    $ say_line(None, "fireworks/ch1:72daea6100", "Я знал, где будет очередь, где будет пахнуть рыбой и где староста города произнесёт речь, которую все забудут к середине.")

    scene bg fw festival night
    with Dissolve(1.0)

    $ say_line(None, "fireworks/ch1:a92a7721db", "К половине восьмого стало темно. Зажгли фонарики — сразу все, разом, как будто кто-то щёлкнул выключателем.")
    $ say_line(None, "fireworks/ch1:fdff99df71", "Улица стала красной и тёплой. Такой она бывает ровно один вечер в году.")

    show hinata happy at fw_left
    with dissolve

    $ say_line(hinata, "fireworks/ch1:544a88fd19", "Кисараги! Ты опоздал на сорок минут!")
    $ say_line(ren, "fireworks/ch1:ed0772b8ed", "Я пришёл ровно когда собирался.")
    $ say_line(hinata, "fireworks/ch1:7b1f5a140c", "Ты собирался в семь.")
    $ say_line(ren, "fireworks/ch1:b0394dc553", "Я и пришёл в семь. По моим часам.")
    $ say_line(hinata, "fireworks/ch1:b46fababc2", "По твоим часам всегда семь.")

    $ say_line(None, "fireworks/ch1:1c7bf9cf28", "Хината умела так — сказать одну фразу, и ты уже смеёшься, хотя ничего смешного не было.")
    $ say_line(None, "fireworks/ch1:7d1bcf25e3", "Она стояла у ларька с яблоками, и в её волосах застряла соломинка от чего-то, что она ела по дороге.")

    $ say_line(ren, "fireworks/ch1:6df05a22d4", "У тебя в волосах солома.")
    hinata surprised "Где?"
    $ say_line(ren, "fireworks/ch1:84c33cc909", "Слева. Выше.")
    hinata happy "Не трогай, это часть образа."

    $ say_line(None, "fireworks/ch1:2ada1f0d17", "Она была в коралловой юкате с подсолнухами. Я запомнил узор, потому что через шесть часов буду вспоминать его наизусть.")

    show hinata happy at fw_three_left
    show mio neutral at fw_three_center
    with dissolve

    $ say_line(mio, "fireworks/ch1:3e5ad8e043", "Хината, а ты правда быстрее всех в школе?")
    $ say_line(hinata, "fireworks/ch1:bd9948dd16", "Правда.")
    $ say_line(mio, "fireworks/ch1:4fd2eae474", "А Рен говорит, что ты просто громче всех бежишь.")
    hinata angry "Кисараги!"
    $ say_line(ren, "fireworks/ch1:89b2315ff8", "Я такого не говорил.")
    $ say_line(mio, "fireworks/ch1:f3143ddb52", "Говорил. В четверг.")

    $ say_line(None, "fireworks/ch1:922ca21dd8", "Мио посмотрела на меня честным лицом. Она никогда не врёт. Этим она и страшна.")

    hide hinata
    hide mio
    with dissolve

    show daichi happy at fw_right
    with dissolve

    $ say_line(daichi, "fireworks/ch1:6b643a6b32", "О-о-о! Семья Кисараги в полном составе!")
    $ say_line(ren, "fireworks/ch1:2b0ab0c62b", "Дайти, ты кричишь.")
    $ say_line(daichi, "fireworks/ch1:f1ca89cacd", "Я не кричу, я громкий. Это разное.")
    $ say_line(ren, "fireworks/ch1:1f08efc9c6", "Это громко одинаковое.")

    $ say_line(None, "fireworks/ch1:d59765bacd", "Дайти был на голову выше всех и вёл себя так, будто его задача — чтобы его услышали в порту.")
    $ say_line(None, "fireworks/ch1:4696571b8f", "Он хлопнул меня по плечу. Я запомнил, что он хлопает левой рукой, а правую держит в кармане — значит, что-то несёт и не хочет показывать.")

    $ say_line(ren, "fireworks/ch1:f7660de58c", "Что в кармане?")
    daichi surprised "Ничего."
    $ say_line(ren, "fireworks/ch1:529378326c", "Дайти.")
    daichi happy "Петарды."
    $ say_line(ren, "fireworks/ch1:ec3e98460a", "Ты собираешься их взрывать?")
    $ say_line(daichi, "fireworks/ch1:c44c0e0c1f", "Нет. Я собираюсь их не взрывать. Это разные вещи.")

    hide daichi
    with dissolve

    $ say_line(None, "fireworks/ch1:445dbf851d", "Мы съели по такояки, которые были больше похожи на уголь, чем на еду. Дайти съел три и сказал, что четвёртый был бы лишним.")

    show mio happy at fw_center
    with dissolve

    $ say_line(None, "fireworks/ch1:27cc16a6f3", "Мио выиграла в лотерею золотую рыбку — маленькую, красную, в пакете с водой — и держала этот пакет двумя руками, как будто внутри было что-то очень важное и очень хрупкое.")

    $ say_line(ren, "fireworks/ch1:d392b2ed51", "Ты собираешься её таскать весь вечер?")
    $ say_line(mio, "fireworks/ch1:a6b863a2f4", "Ей тут лучше, чем в аквариуме.")
    $ say_line(ren, "fireworks/ch1:10b7dc4b35", "Ей тут тесно.")
    $ say_line(mio, "fireworks/ch1:3b6d0c05af", "Ей тут лучше.")

    $ say_line(None, "fireworks/ch1:37edfd4542", "Спорить с ней было бесполезно: она уже решила спасать рыбу, и это не обсуждалось.")

    hide mio
    with dissolve

    show kaede neutral at fw_left
    with dissolve

    $ say_line(kaede, "fireworks/ch1:b979c8128b", "Ичиносэ. Ты уже толкнул трёх человек.")
    $ say_line(daichi, "fireworks/ch1:a23e538575", "Я извинился.")
    $ say_line(kaede, "fireworks/ch1:e6ea544990", "Ты извинился перед двумя.")
    $ say_line(daichi, "fireworks/ch1:384abb9827", "Третий шёл слишком быстро.")

    $ say_line(None, "fireworks/ch1:6182c45fd7", "Каэдэ Мидзуки, председатель школьного совета, стояла с прямой спиной, в очках, и смотрела на нас так, как смотрят на список дел, который никто не выполнил.")
    $ say_line(None, "fireworks/ch1:6bdb84e2d9", "Её юката была цвета ночного неба, и на ней почти не было узора. Так одеваются по принципу «чтобы никто не подумал, что мне весело».")

    $ say_line(kaede, "fireworks/ch1:ae1825ae1a", "В двадцать ноль-ноль салют. До этого — тридцать минут. Я предлагаю не потерять никого из виду.")
    $ say_line(ren, "fireworks/ch1:e9ad57f9c4", "Ты всегда так говоришь?")
    $ say_line(kaede, "fireworks/ch1:0fb8b0a9f3", "Я всегда так думаю. Говорить вслух — это уже одолжение.")

    $ say_line(ren, "fireworks/ch1:f110fe913b", "Каэдэ, а в городе есть план? Ну, на случай, если что-то случится?")
    $ say_line(kaede, "fireworks/ch1:b89e45a779", "Цунами.")
    $ say_line(ren, "fireworks/ch1:fdd23861d4", "Я не про цунами.")
    $ say_line(kaede, "fireworks/ch1:51f191c72f", "План всегда про цунами. Это единственное, что здесь реально бывает.")
    $ say_line(kaede, "fireworks/ch1:71d67ea42f", "Первый пункт — идти в школу, там третий этаж. Второй — если школа далеко, идти в порт, там катер.")
    $ say_line(ren, "fireworks/ch1:14c3225816", "И всё?")
    $ say_line(kaede, "fireworks/ch1:a5d7e2725e", "И всё. На третьем пункте всегда написано «ждать указаний». Указаний не будет, потому что тому, кто их даёт, тоже придётся бежать.")

    $ say_line(None, "fireworks/ch1:3635060a7b", "Она сказала это ровно, как читают расписание. Я тогда подумал: она любит, когда всё разложено по пунктам.")

    $ say_line(None, "fireworks/ch1:daf33fe838", "Потом она отошла к краю площади и встала там одна, спиной ко всем, глядя на море.")

    show kaede neutral at fw_left
    with dissolve

    $ say_line(ren, "fireworks/ch1:458e81a4d0", "Ты в порядке?")
    $ say_line(kaede, "fireworks/ch1:8b2fb5eb2e", "Я всегда в порядке. Это не качество характера, это привычка.")
    $ say_line(ren, "fireworks/ch1:d808cfa797", "Это не ответ.")
    $ say_line(kaede, "fireworks/ch1:9433f86bc6", "Это единственный ответ, который у меня есть.")

    $ say_line(None, "fireworks/ch1:46e424c99d", "Она помолчала. Море внизу было совсем чёрное.")

    $ say_line(kaede, "fireworks/ch1:0ae9da2c33", "Кисараги. Если что-то случится — ты будешь делать, что я скажу?")
    $ say_line(ren, "fireworks/ch1:16c302ccfc", "Зависит от того, что ты скажешь.")
    $ say_line(kaede, "fireworks/ch1:8dba1a9568", "Вот поэтому я и спрашиваю заранее.")

    hide kaede
    with dissolve

    $ say_line(None, "fireworks/ch1:51d640d3c6", "Она не шутила — ни разу за три года, что я её знал.")
    $ say_line(None, "fireworks/ch1:bdc18ca11a", "И именно поэтому, когда через два часа всё развалилось, я почему-то был уверен, что она справится.")

    hide kaede
    with dissolve

    show hinata neutral at fw_center
    with dissolve

    $ say_line(None, "fireworks/ch1:757be7a20f", "Хината осталась рядом, когда остальные отошли к ларьку с напитками.")

    $ say_line(hinata, "fireworks/ch1:99cf867916", "Кисараги.")
    $ say_line(ren, "fireworks/ch1:b6a95e92e9", "Что?")
    $ say_line(hinata, "fireworks/ch1:e26a001b6b", "Ты после школы куда?")
    $ say_line(ren, "fireworks/ch1:5e5c03011b", "Не знаю. В город, наверное.")
    $ say_line(hinata, "fireworks/ch1:4c12d79445", "В какой?")
    $ say_line(ren, "fireworks/ch1:38e5ae483d", "В любой, где есть поезд.")

    $ say_line(None, "fireworks/ch1:46cfbcdd79", "Она помолчала. Потом сказала очень спокойно, как будто спрашивала про погоду:")

    $ say_line(hinata, "fireworks/ch1:43e37ec171", "А я думала, ты останешься.")
    $ say_line(ren, "fireworks/ch1:de3b445c4f", "Почему?")
    $ say_line(hinata, "fireworks/ch1:dfb36ea834", "Потому что ты знаешь здесь каждый поворот. Люди не уезжают из мест, которые знают наизусть.")
    $ say_line(ren, "fireworks/ch1:7f8e36ea2d", "Люди как раз поэтому и уезжают.")

    $ say_line(None, "fireworks/ch1:06851836bf", "Она засмеялась — тихо, не обидно. Просто засмеялась.")

    $ say_line(hinata, "fireworks/ch1:13844ba0eb", "Ну да. Логично.")

    $ say_line(None, "fireworks/ch1:bfcb04d4f7", "Я не сказал главного. Что знаю наизусть не только город.")

    hide hinata
    with dissolve

    show mio neutral at fw_center
    with dissolve

    $ say_line(mio, "fireworks/ch1:69da3c774e", "Рен.")
    $ say_line(ren, "fireworks/ch1:b6a95e92e9", "Что?")
    $ say_line(mio, "fireworks/ch1:b958f9b2f8", "Ты стоишь и запоминаешь.")
    $ say_line(ren, "fireworks/ch1:0015200561", "Я всегда стою и запоминаю.")
    $ say_line(mio, "fireworks/ch1:95c3807d23", "Сейчас не надо. Сейчас надо смотреть.")

    hide mio
    with dissolve

    $ say_line(None, "fireworks/ch1:3a49f03b21", "Я посмотрел.")

    scene bg fw fireworks sky
    with Dissolve(0.8)

    $ fw_sfx("boom", volume=0.7)

    $ say_line(None, "fireworks/ch1:078709b1b8", "Первый залп был низкий, глухой — где-то далеко уронили шкаф.")
    $ say_line(None, "fireworks/ch1:5b61923e62", "Потом небо раскрылось.")

    scene cg fw fireworks crowd
    with Dissolve(1.0)

    $ say_line(None, "fireworks/ch1:df37906136", "Пять человек, поднятые головы, красный свет на плечах.")
    $ say_line(None, "fireworks/ch1:003cd1ceb6", "Я запомнил всех. Не нарочно — так вышло.")

    scene bg fw festival night
    with Dissolve(1.0)

    show hinata happy at fw_left
    show mio happy at fw_center
    show daichi happy at fw_right
    with dissolve

    $ say_line(hinata, "fireworks/ch1:f5772e2881", "Смотрите! Смотрите, какое!")
    $ say_line(daichi, "fireworks/ch1:5763324d81", "Оно как гриб!")
    $ say_line(kaede, "fireworks/ch1:3c2b8c157e", "Это пион.")
    $ say_line(daichi, "fireworks/ch1:4e512b5925", "Это гриб.")
    $ say_line(kaede, "fireworks/ch1:2ac223a11c", "Это пион, Ичиносэ.")
    $ say_line(daichi, "fireworks/ch1:ec9c182ce0", "Гриб-пион.")

    $ say_line(None, "fireworks/ch1:a3bca46aa6", "У ларька с рыбой сидел старик с бумажным веером и смотрел не на площадь, а на море.")

    $ say_line(stranger, "fireworks/ch1:e1b33d4e52", "Молодые. Вы салют смотреть будете?")
    $ say_line(daichi, "fireworks/ch1:2d9fd85fe7", "Ага!")
    $ say_line(stranger, "fireworks/ch1:eacd456ffd", "Смотрите на небо. Не на людей.")

    $ say_line(ren, "fireworks/ch1:62a1fa6571", "А что с людьми?")

    $ say_line(None, "fireworks/ch1:89e1fa2075", "Он не ответил. Сложил веер, встал и ушёл, и я решил, что он пьяный.")

    $ say_line(None, "fireworks/ch1:0ca5538471", "Он не был пьяный.")

    $ say_line(None, "fireworks/ch1:af2c41d639", "Хината смеялась и показывала пальцем вверх. Мио держала меня за руку и смотрела не на небо, а на толпу — она всегда смотрела не туда, куда все.")
    $ say_line(None, "fireworks/ch1:706f079c9f", "Дайти что-то кричал. Каэдэ стояла с прямой спиной и, кажется, считала людей вокруг.")

    $ say_line(None, "fireworks/ch1:39804bfb38", "В двадцать сорок один всё ещё было хорошо.")

    $ fw_sfx("boom", volume=0.5)

    $ say_line(None, "fireworks/ch1:33c86f1d31", "Потом на углу улицы, у ларька с такояки, какой-то мужчина упал.")

    show hinata surprised at fw_left
    with dissolve

    $ say_line(hinata, "fireworks/ch1:3e6baf0aa0", "Ой. Ему плохо?")
    $ say_line(daichi, "fireworks/ch1:6c5221a5bb", "Перебрал.")
    $ say_line(kaede, "fireworks/ch1:2d7c016c0e", "Слишком рано для «перебрал».")
    $ say_line(ren, "fireworks/ch1:3bfa70aa93", "Он не пьяный.")

    $ say_line(None, "fireworks/ch1:1e2017d991", "Я знал это по тому, как он встал. Пьяный человек встаёт тяжело и извиняется. Этот встал быстро и не извинился.")
    $ say_line(None, "fireworks/ch1:cfd5efd7fa", "Он встал не туда, куда смотрел. Голова повернулась раньше тела — на звук, к ларьку, где смеялись.")

    scene bg fw festival panic
    with Dissolve(0.4)

    $ fw_sfx("boom", volume=0.9)

    $ say_line(None, "fireworks/ch1:9e6b29a2ee", "Салют ударил ещё раз, и в этом грохоте никто не услышал крик.")
    $ say_line(None, "fireworks/ch1:459210f7c4", "Я услышал. Я всегда слышу.")

    $ say_line(None, "fireworks/ch1:3ffc9efaee", "Потом кричать начали сразу в четырёх местах.")
    $ say_line(None, "fireworks/ch1:450d673c50", "И никто не понял, что это не часть шоу, потому что салют был громче.")

    show kaede angry at fw_center
    with dissolve

    $ say_line(kaede, "fireworks/ch1:35d87ab952", "К ларькам. Не к выходу — там давка.")
    $ say_line(ren, "fireworks/ch1:5672767393", "Ты уверена?")
    $ say_line(kaede, "fireworks/ch1:156590cdf9", "Нет. Но к выходу уже побежали.")

    $ say_line(None, "fireworks/ch1:2a683bf17d", "Она была права. Люди бежали к выходу с площади, и там уже стояла стена из спин.")

    show mio sad at fw_left
    with dissolve

    $ say_line(mio, "fireworks/ch1:69da3c774e", "Рен.")
    $ say_line(ren, "fireworks/ch1:a3a8b1c0d0", "Держись за меня. Не отпускай.")

    $ say_line(None, "fireworks/ch1:c59b322b8b", "Дайти подхватил Мио на руки раньше, чем я успел наклониться.")
    $ say_line(None, "fireworks/ch1:c23e7192eb", "Он не сказал ни слова. Просто взял и понёс.")

    hide mio
    hide kaede
    with dissolve

    $ say_line(None, "fireworks/ch1:f6c3cad9fc", "Мы шли вдоль ларьков, и я считал. Двенадцать шагов до угла, налево, между домами — там переулок, которого нет на карте и который знают только местные.")
    $ say_line(None, "fireworks/ch1:e980039553", "Я знал, что он там. Я видел его один раз, в шесть лет.")

    show hinata sad at fw_right
    with dissolve

    $ say_line(hinata, "fireworks/ch1:ec8633b1cf", "Подождите — я сейчас, я только…")
    $ say_line(ren, "fireworks/ch1:467520b4bd", "Хината!")
    $ say_line(hinata, "fireworks/ch1:00f48e2d74", "Я догоню! Там девочка, я видела, там ребёнок!")

    $ say_line(None, "fireworks/ch1:c18d8224ee", "Она исчезла между ларьками. Коралловая юката мелькнула и пропала.")

    hide hinata
    with dissolve

    pause 1.0

    $ say_line(None, "fireworks/ch1:931577c273", "Три секунды. Может, четыре.")
    $ say_line(None, "fireworks/ch1:9f102869ac", "Потом она вышла обратно — одна. Без ребёнка. С порванным рукавом.")

    show hinata surprised at fw_right
    with dissolve

    $ say_line(hinata, "fireworks/ch1:61ddc839dd", "Там никого нет. Я обозналась.")
    $ say_line(ren, "fireworks/ch1:7d0081bce9", "У тебя рукав.")
    $ say_line(hinata, "fireworks/ch1:8aaa09bd8f", "Зацепилась.")
    $ say_line(ren, "fireworks/ch1:c0deb64034", "Хината.")
    $ fw_sfx("heart", volume=0.5)

    $ say_line(hinata, "fireworks/ch1:16a42c7596", "Зацепилась, я говорю. Побежали.")

    $ say_line(None, "fireworks/ch1:bb5b10fc4b", "Она взяла меня за руку и потянула за собой. Её ладонь была холодная.")
    $ say_line(None, "fireworks/ch1:b397193939", "Я запомнил и это. Тогда это ничего не значило.")

    hide hinata
    with dissolve

    scene black
    with Dissolve(1.0)

    $ fw_music("night", fade=4.0)

    $ say_line(None, "fireworks/ch1:2f808b255a", "Переулок был тёмный и узкий, и в нём пахло мокрым бетоном.")
    $ say_line(None, "fireworks/ch1:eca0c1ac07", "За спиной салют закончился — последний залп, потом тишина, потом хлопки, которые никто уже не считал праздником.")

    $ say_line(None, "fireworks/ch1:1956b065b9", "Мы вышли на улицу, где не было ни одного фонаря.")
    $ say_line(None, "fireworks/ch1:4ff1baa7be", "И только тогда я понял, что город, в котором я знаю каждый поворот, стал незнакомым.")

    scene bg fw street dark
    with Dissolve(1.5)

    $ fw_sfx("boom", volume=0.4)

    $ say_line(None, "fireworks/ch1:61c274108b", "Где-то далеко, за домами, упал ещё один залп.")
    $ say_line(None, "fireworks/ch1:209f9f4102", "Он был последним.")

    return
