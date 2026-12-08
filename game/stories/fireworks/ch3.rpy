## Глава третья. Станция.
##
## Задача главы: проверить самую быструю надежду (электричка) и потерять её,
## показать, как звук превращается в ловушку, и загнать группу на школьный
## маршрут. Хината начинает отставать.

label fw_chapter_three:

    $ save_name = "Ночь фейерверков — гл. 3"
    $ fw_music("night", fade=3.0)

    $ say_line(centered, "fireworks/ch3:3a71c4a50f", "{font=fonts/NotoSerif-Regular.ttf}{size=+26}{color=#d8c9a0}Глава третья{/color}{/size}\n{size=+6}Станция{/size}{/font}")

    scene bg fw station night
    with Dissolve(1.2)

    $ say_line(None, "fireworks/ch3:74b165c4cc", "Станция Хамада была деревянной, старой и гордилась этим. Внутри пахло пылью и газетами.")

    show daichi neutral at fw_right
    with dissolve

    $ say_line(daichi, "fireworks/ch3:99838305de", "Тут даже часы стоят.")
    $ say_line(ren, "fireworks/ch3:c4abb18e47", "Они всегда стоят.")
    $ say_line(daichi, "fireworks/ch3:4dee4fccef", "Серьёзно?")
    $ say_line(ren, "fireworks/ch3:b2a5f76495", "С тысяча девятьсот девяносто восьмого. Их сняли с питания и оставили как память.")

    $ say_line(None, "fireworks/ch3:351f0bdc68", "Он посмотрел на часы. Они показывали 15:47.")

    $ say_line(daichi, "fireworks/ch3:783c651b78", "Класс. Очень удобно.")
    $ say_line(ren, "fireworks/ch3:de975a601e", "Сейчас двадцать три десять.")
    $ say_line(daichi, "fireworks/ch3:0b597fd0a0", "Откуда ты…")
    $ say_line(ren, "fireworks/ch3:f6f9e6ac21", "Считал от комбини.")

    show kaede neutral at fw_left
    with dissolve

    $ say_line(kaede, "fireworks/ch3:f27808cb89", "Сорок минут. Мы шли сорок минут вместо двадцати пяти.")
    $ say_line(daichi, "fireworks/ch3:b578aa2b91", "Мы шли тихо.")
    $ say_line(kaede, "fireworks/ch3:5f0cc23589", "Да. И поэтому медленно. Это тоже цена, просто её платят заранее.")

    $ say_line(None, "fireworks/ch3:1bf306fc22", "Она посмотрела на платформу. За стеклом стояла электричка — две кабины, тёмные окна, ровно на том месте, где она всегда стоит.")

    $ say_line(daichi, "fireworks/ch3:d6666f5554", "Она же тут!")
    $ say_line(kaede, "fireworks/ch3:eb323b108c", "Она тут.")

    scene bg fw platform night
    with Dissolve(0.8)

    $ say_line(None, "fireworks/ch3:826ee3f816", "Мы перелезли через ограждение. Турникетов в Хамаде не было никогда — здесь просто стояла коробка для билетов и надежда на честность.")

    $ say_line(None, "fireworks/ch3:d8b840a551", "С платформы был виден весь город.")
    $ say_line(None, "fireworks/ch3:edc7b92058", "Он лежал внизу, чёрный, и только в двух местах ещё что-то горело: у порта и на площади, где догорал фестиваль.")
    $ say_line(None, "fireworks/ch3:2ca6bcf5d1", "Море было чёрное и почти не двигалось. В такой воде не видно ничего даже днём.")

    $ say_line(None, "fireworks/ch3:5719ad17fb", "На стене висело расписание. Бумажное, под стеклом, с прошлогодней датой в углу.")

    $ say_line(None, "fireworks/ch3:d12e9cf608", "Я прочитал его сверху донизу.")

    $ say_line(None, "fireworks/ch3:18a94c48c0", "Первый поезд — 5:12. Второй — 5:48. До семи ещё четыре.")

    $ say_line(None, "fireworks/ch3:e44b2358f7", "В 5:12 отсюда можно было уехать за двенадцать минут. Двенадцать минут и сто сорок иен.")

    $ say_line(None, "fireworks/ch3:e02165385e", "Катер уходил в шесть.")

    $ say_line(None, "fireworks/ch3:03e12c1276", "Я стоял перед этим расписанием. Город всё это время был гораздо меньше, чем мне казалось.")

    $ say_line(None, "fireworks/ch3:6c82125bee", "У стены станции стоял ряд велосипедов — школьных, старых, с корзинами.")

    show daichi happy at fw_right
    with dissolve

    $ say_line(daichi, "fireworks/ch3:e27d12c17d", "Велосипеды!")
    $ say_line(kaede, "fireworks/ch3:74d9b8402f", "Нет.")
    $ say_line(daichi, "fireworks/ch3:0a04f71924", "Мы доедем за пятнадцать минут!")
    $ say_line(kaede, "fireworks/ch3:3d31d405a9", "Ты слышишь, как трещит цепь? Её слышно за тридцать метров. И колёса на гравии слышно тоже.")
    $ say_line(daichi, "fireworks/ch3:3f8e401ae3", "Тогда поедем медленно.")
    $ say_line(kaede, "fireworks/ch3:48d465e7b1", "На медленном велосипеде ты не доедешь за пятнадцать минут. Ты будешь шуметь и не доедешь.")

    $ say_line(None, "fireworks/ch3:7de31c76ff", "Дайти посмотрел на велосипеды. Потом на неё. Потом опять на велосипеды.")

    $ say_line(daichi, "fireworks/ch3:bd380bbd4f", "Ты иногда бываешь очень неприятной.")
    $ say_line(kaede, "fireworks/ch3:501cfeb36e", "Я знаю.")

    hide daichi
    with dissolve

    show daichi happy at fw_center
    with dissolve

    $ say_line(daichi, "fireworks/ch3:37980b3ca8", "Каэдэ. Она тут. Мы можем доехать.")
    $ say_line(kaede, "fireworks/ch3:39206c3531", "Ты умеешь водить электричку?")
    $ say_line(daichi, "fireworks/ch3:87046ae0b6", "Я умею открывать двери и нажимать кнопки. Это восемьдесят процентов работы.")

    $ say_line(None, "fireworks/ch3:181728a13f", "Он был в таком настроении, в каком человек, который очень боится, становится невыносимо бодрым.")

    $ say_line(None, "fireworks/ch3:c39a1f4f51", "Двери разошлись в стороны с сухим щелчком. Внутри было темно и тепло, и пахло так же, как всегда пахнет в электричке — сжатым воздухом и чьим-то обедом.")

    hide daichi
    with dissolve

    $ say_line(None, "fireworks/ch3:188cbb75e8", "Мы зашли. Дайти сразу полез в кабину.")

    show daichi serious at fw_right
    with dissolve

    $ say_line(daichi, "fireworks/ch3:e26086b11b", "Ага. Вот она. Вот эта штука.")
    $ say_line(kaede, "fireworks/ch3:f0c2936c4b", "Дайти, не трогай то, чего не знаешь.")
    $ say_line(daichi, "fireworks/ch3:8d971afd38", "Я знаю, что это. Это контроллер.")
    $ say_line(ren, "fireworks/ch3:18648b0792", "Откуда ты знаешь, что это контроллер?")
    $ say_line(daichi, "fireworks/ch3:8cd0d587c0", "Из игры.")
    $ say_line(kaede, "fireworks/ch3:18e9d27a01", "О господи.")

    $ say_line(None, "fireworks/ch3:86f357a9d2", "Он взял рукоять и потянул.")

    $ fw_sfx("buzz", volume=0.7)

    $ say_line(None, "fireworks/ch3:0f57018600", "Электричка не поехала. Она сказала «вумм» и замолчала.")

    $ say_line(daichi, "fireworks/ch3:fc695ae5df", "Видишь? Она живая.")
    $ say_line(kaede, "fireworks/ch3:626baadbf9", "Она мертвая, как всё остальное. Это был звук реле.")

    $ say_line(None, "fireworks/ch3:abb60fbd7e", "Он потянул ещё раз, сильнее.")

    $ say_line(None, "fireworks/ch3:78846a1965", "И задел плечом что-то на панели.")

    $ fw_sfx("boom", volume=1.0)

    $ say_line(None, "fireworks/ch3:db44fa74a9", "Гудок.")

    $ say_line(None, "fireworks/ch3:5f0abdca99", "Он был короткий — может, полторы секунды. Дайти отдёрнул руку, как от горячего.")
    $ say_line(None, "fireworks/ch3:b3375140de", "И эти полторы секунды разошлись по городу, как круги по воде.")

    scene bg fw platform night
    with Dissolve(0.2)

    show kaede angry at fw_left
    with dissolve

    $ say_line(kaede, "fireworks/ch3:8cfb220b2d", "Вниз. Все вниз. Сейчас же.")

    $ say_line(None, "fireworks/ch3:3ce91d3d54", "Мы легли на пол платформы. Холодный бетон, запах масла, мои руки под щекой.")

    pause 2.0

    $ say_line(None, "fireworks/ch3:d30adb9ba5", "Сначала ничего. Потом — шаги. Не бег. Ровный, тяжёлый шаг, как будто человек идёт по делам и не торопится.")

    $ say_line(None, "fireworks/ch3:0961391074", "Их было много. Я считал по звуку, потому что смотреть было нельзя.")

    $ say_line(None, "fireworks/ch3:13a54b5c46", "Двенадцать. Может, пятнадцать. Они шли через станцию и уходили к путям, туда, где гудок был громче всего.")

    $ say_line(None, "fireworks/ch3:e5b873675e", "Один прошёл в трёх метрах от нас. Я слышал, как он дышит. Он дышал спокойно, как спящий.")

    pause 1.5

    $ say_line(None, "fireworks/ch3:6caaf8eb59", "Потом стало тихо.")

    $ say_line(None, "fireworks/ch3:67885ddbed", "Когда я поднял голову, далеко по путям, за станцией, горел свет.")
    $ say_line(None, "fireworks/ch3:929c8af4c1", "Маленький, белый, ровный. Он не двигался.")

    show daichi happy at fw_right
    with dissolve

    $ say_line(daichi, "fireworks/ch3:fec5590a4f", "Поезд!")
    $ say_line(kaede, "fireworks/ch3:74d9b8402f", "Нет.")
    $ say_line(daichi, "fireworks/ch3:4690056c48", "Это поезд. Я вижу, это поезд, он стоит и ждёт…")
    $ say_line(kaede, "fireworks/ch3:5c4ab73748", "Это сигнал. Он горит всегда, на аккумуляторе. Он будет гореть, когда нас уже не будет.")

    $ say_line(None, "fireworks/ch3:9a4694eccf", "Дайти смотрел на него ещё долго. Потом сел на рельс.")

    hide daichi
    with dissolve

    $ say_line(None, "fireworks/ch3:056668f150", "Мы сели на платформе, прижавшись к стене, и съели по онигири — тому самому, которое Дайти не взял в комбини.")

    $ say_line(None, "fireworks/ch3:54cadcd867", "Он всё-таки взял. Конечно, он взял.")

    $ say_line(daichi, "fireworks/ch3:eaa415b207", "Я же говорил.")
    $ say_line(kaede, "fireworks/ch3:72a9b94430", "Не начинай.")
    $ say_line(daichi, "fireworks/ch3:4dcec82ea5", "Я просто говорю: если бы я не взял, мы бы сейчас были голодные.")
    $ say_line(kaede, "fireworks/ch3:3eebf55640", "Ты взял. Ты был прав. Ешь.")

    $ say_line(None, "fireworks/ch3:f5eecea68f", "Он съел и замолчал. Это была самая короткая победа в его жизни.")

    $ say_line(ren, "fireworks/ch3:8d18499317", "Как думаешь, за нами придут?")
    $ say_line(kaede, "fireworks/ch3:74d9b8402f", "Нет.")
    $ say_line(ren, "fireworks/ch3:2742723254", "Ты всегда так отвечаешь.")
    $ say_line(kaede, "fireworks/ch3:ef2cc25312", "Если я скажу «да», ты начнёшь ждать. Ждать — это стоять на месте и слушать, как приближается то, чего ты не хочешь услышать.")
    $ say_line(kaede, "fireworks/ch3:5a0956b267", "А если я скажу «нет», ты пойдёшь.")
    $ say_line(ren, "fireworks/ch3:468b36f4e8", "А если ты ошибаешься?")
    $ say_line(kaede, "fireworks/ch3:323b77691a", "Тогда я буду неправа, и мы всё равно дойдём до порта. Это лучшая из ошибок, которые я могу себе позволить.")

    show mio sad at fw_center
    with dissolve

    $ say_line(mio, "fireworks/ch3:0c630f17bc", "Они ушли в тоннель.")
    $ say_line(kaede, "fireworks/ch3:5ea3ad5964", "Что?")
    $ say_line(mio, "fireworks/ch3:33a3d3b93b", "Они пошли туда, где громче. Гудок был в сторону тоннеля.")

    $ say_line(None, "fireworks/ch3:f51818b8ef", "Мы переглянулись. Тоннель был на нашем маршруте.")

    hide mio
    with dissolve

    show kaede neutral at fw_left
    with dissolve

    $ say_line(kaede, "fireworks/ch3:ba638db34f", "Значит, тоннель сейчас полный.")
    $ say_line(daichi, "fireworks/ch3:7191bcfbc6", "Мы не пойдём в тоннель.")
    $ say_line(kaede, "fireworks/ch3:be681d92b3", "Пойдём. Только позже.")

    $ say_line(None, "fireworks/ch3:39084da9ed", "Она снова достала лист. В темноте она не видела его, но держала на коленях. Так было легче думать.")

    $ say_line(kaede, "fireworks/ch3:d67065365d", "Прямая дорога вдоль моря. Если она свободна, мы дойдём за час двадцать.")
    $ say_line(ren, "fireworks/ch3:3cc597dbb2", "Она не свободна.")
    $ say_line(kaede, "fireworks/ch3:c1820ecb05", "Ты был там?")
    $ say_line(ren, "fireworks/ch3:fe5a9a8cd7", "Нет. Но там единственная дорога, и по ней ехали все, кто уезжал из города. Значит, там пробка.")

    $ say_line(None, "fireworks/ch3:690a540a47", "Она помолчала.")

    $ say_line(kaede, "fireworks/ch3:f915963977", "Пробка — это машины. Машины — это фары, аварийки, сигнализации.")
    $ say_line(ren, "fireworks/ch3:4f8ffb4ae4", "И люди вокруг них.")

    $ say_line(None, "fireworks/ch3:e87b7d08aa", "Она кивнула в темноте.")

    $ say_line(kaede, "fireworks/ch3:e46d7f0172", "Школа. Спортзал. Обход через школьный квартал — тридцать минут, и мы выходим на дорогу уже за пробкой.")

    hide kaede
    with dissolve

    show daichi sad at fw_right
    with dissolve

    $ say_line(daichi, "fireworks/ch3:42b9cd593a", "Каэдэ.")
    $ say_line(kaede, "fireworks/ch3:8d0e1e34b3", "Что.")
    $ say_line(daichi, "fireworks/ch3:150326be49", "Я боюсь.")

    $ say_line(None, "fireworks/ch3:33d343e0b4", "Он сказал это без шутки, и это было страшнее всего, что случилось за ночь.")

    $ say_line(kaede, "fireworks/ch3:f7821ae46b", "Хорошо.")
    $ say_line(daichi, "fireworks/ch3:1a628ffd9a", "Хорошо?!")
    $ say_line(kaede, "fireworks/ch3:31259e7845", "Ты боишься и всё равно идёшь. Это называется не «смелость», это называется «нормально». Смелость — это когда не боятся, и таких людей нет.")

    $ say_line(None, "fireworks/ch3:dfee8c5a6f", "Он посмотрел на неё.")

    $ say_line(daichi, "fireworks/ch3:16cf9ef715", "Ты правда так думаешь?")
    $ say_line(kaede, "fireworks/ch3:7bd410e0a9", "Я правда так думаю. И я тоже боюсь. Просто у меня это выглядит как план.")

    hide daichi
    with dissolve

    $ say_line(None, "fireworks/ch3:ab41b5a1d5", "Мы пошли обратно через пути. Хината шла последней.")

    show hinata sad at fw_right
    with dissolve

    $ say_line(None, "fireworks/ch3:339fbd0a4f", "Она споткнулась на рельсе — запнулась и выровнялась.")

    $ say_line(ren, "fireworks/ch3:c29d159066", "Ты как?")
    $ say_line(hinata, "fireworks/ch3:785a0d06f7", "Нормально.")
    $ say_line(ren, "fireworks/ch3:1d8e98add4", "Ты споткнулась.")
    $ say_line(hinata, "fireworks/ch3:fbd4f275de", "Я споткнулась, потому что темно. Люди в темноте спотыкаются. Это, знаешь, бывает.")

    $ say_line(None, "fireworks/ch3:7e3a7876f8", "Она улыбнулась. Я видел улыбку только по голосу.")

    $ say_line(ren, "fireworks/ch3:c0deb64034", "Хината.")
    $ say_line(hinata, "fireworks/ch3:2e7a692510", "Рен, если ты сейчас скажешь что-то доброе, я заплачу, и это будет громко.")

    $ say_line(None, "fireworks/ch3:f923793871", "Я ничего не сказал.")

    hide hinata
    with dissolve

    scene bg fw street dark
    with Dissolve(1.0)

    $ say_line(None, "fireworks/ch3:7a1e5a12c8", "Дорога вдоль моря была видна издалека — по ней мигало.")

    $ say_line(None, "fireworks/ch3:2e69fcbdf5", "Красный. Пауза. Красный. Пауза.")

    $ say_line(None, "fireworks/ch3:5a590528d4", "Одна машина стояла поперёк полосы, смятая в середине, с включённой аварийкой. Вокруг неё, в красном свете, стояли люди.")

    $ say_line(None, "fireworks/ch3:20987f2b7b", "Они не двигались. Они просто стояли и смотрели на мигающий огонь, как смотрят на телевизор.")

    show daichi sad at fw_center
    with dissolve

    $ say_line(daichi, "fireworks/ch3:83c0505b14", "Их там…")
    $ say_line(kaede, "fireworks/ch3:8f934c838c", "Не считай.")
    $ say_line(daichi, "fireworks/ch3:ddb1b3554d", "Много.")
    $ say_line(kaede, "fireworks/ch3:1a8d31c1bc", "Не считай, Ичиносэ.")

    $ say_line(None, "fireworks/ch3:ba198f9bd1", "Она сказала это резко. Потом тише:")

    $ say_line(kaede, "fireworks/ch3:75c81c79ff", "Если посчитаешь, ты начнёшь представлять каждого.")

    hide daichi
    with dissolve

    $ say_line(None, "fireworks/ch3:1843c3d17e", "Мы свернули на школьную улицу. Красный свет остался за спиной, и ещё долго мигал в мокром асфальте.")

    scene bg fw school night
    with Dissolve(1.2)

    $ fw_music("tension", fade=3.0)

    $ say_line(None, "fireworks/ch3:8d55bb3290", "Школа стояла чёрная, и только над входом горела одна лампа — та самая, аварийная, которую никто никогда не выключал, потому что никто не помнил, где её выключатель.")

    show kaede neutral at fw_left
    with dissolve

    $ say_line(kaede, "fireworks/ch3:5ffd5b4de8", "Спортзал с той стороны. Окна высоко, свет внутрь не проходит. Если там кто-то есть, мы это увидим по двери.")
    $ say_line(ren, "fireworks/ch3:0862f61df1", "А если там никого?")
    $ say_line(kaede, "fireworks/ch3:006df42d71", "Тогда мы пройдём через школу. Это всё равно быстрее, чем вокруг.")

    $ say_line(None, "fireworks/ch3:6ec803758a", "Она толкнула калитку. Петли застонали, и все пятеро одновременно поморщились.")

    pause 0.8

    $ say_line(None, "fireworks/ch3:e5c1592e7a", "Ничего не произошло.")

    $ say_line(None, "fireworks/ch3:a88cec743e", "Мы вошли.")

    return
