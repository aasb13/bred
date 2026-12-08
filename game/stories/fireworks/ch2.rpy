## Глава вторая. Комбини.
##
## Задача главы: вывести правило мира (свет и звук), дать первое настоящее
## столкновение характеров (Каэдэ против Дайти) и поставить дедлайн — катер
## в шесть утра. Здесь же Хината впервые врёт про рукав.

label fw_chapter_two:

    $ save_name = "Ночь фейерверков — гл. 2"
    $ fw_music("night", fade=3.0)

    $ say_line(centered, "fireworks/ch2:8ff7f7ad8b", "{font=fonts/NotoSerif-Regular.ttf}{size=+26}{color=#d8c9a0}Глава вторая{/color}{/size}\n{size=+6}Комбини{/size}{/font}")

    scene bg fw street dark
    with Dissolve(1.0)

    $ say_line(None, "fireworks/ch2:1a89b75c59", "Комбини на углу работал круглосуточно, и его стеклянная дверь светилась в темноте, как единственное окно в городе.")

    show kaede neutral at fw_left
    show daichi neutral at fw_right
    with dissolve

    $ say_line(kaede, "fireworks/ch2:1284b1aa18", "Туда.")
    $ say_line(daichi, "fireworks/ch2:65a469b772", "Там же люди.")
    $ say_line(kaede, "fireworks/ch2:da70b623ca", "Там свет. Люди там тоже есть, но свет важнее.")

    $ say_line(None, "fireworks/ch2:676ce0a6fe", "Она вошла первой. Смелость тут ни при чём: она не могла стоять и ждать, пока кто-то другой решит.")

    scene bg fw konbini lit
    with Dissolve(0.6)

    $ fw_sfx("buzz", volume=0.4)

    $ say_line(None, "fireworks/ch2:33b262b435", "Внутри было слишком светло. Лампы гудели ровно и безразлично, полки блестели, у кассы лежал журнал, открытый на середине.")

    $ say_line(None, "fireworks/ch2:e7fd40bf48", "Мы проверили, что у нас есть. Это заняло минуту и вышло очень мало.")
    $ say_line(None, "fireworks/ch2:b2c4e92589", "У Каэдэ — блокнот, карандаш и телефон, который не ловил сеть. У Дайти — петарды и зажигалка. У меня — ключи от дома. У Хинаты — сумка, в сумке кошелёк и телефон.")
    $ say_line(None, "fireworks/ch2:26bf0f3bfe", "У Мио — пакет с золотой рыбкой.")

    show kaede neutral at fw_left
    with dissolve

    $ say_line(kaede, "fireworks/ch2:3d68a41b71", "Полезнее всего — зажигалка.")
    $ say_line(daichi, "fireworks/ch2:8ca2f493a2", "И петарды.")
    $ say_line(kaede, "fireworks/ch2:a55514b6dc", "Петарды — это шум. Шум нам теперь враг.")
    $ say_line(daichi, "fireworks/ch2:9e43b248d7", "Петарды — это отвлечение.")

    $ say_line(None, "fireworks/ch2:b55d5b926a", "Каэдэ посмотрела на него. Долго.")

    $ say_line(kaede, "fireworks/ch2:71a940f188", "Петарды — это отвлечение. Хорошо. Одну оставь, остальные оставь здесь.")

    $ say_line(None, "fireworks/ch2:42e64ceae7", "Он высыпал почти все на кассу, аккуратно, как будто сдавал сдачу.")

    $ say_line(None, "fireworks/ch2:d9803d3214", "У кассы стоял маленький радиоприёмник. Он работал — тихо, на самой низкой громкости, которую ещё можно было услышать.")

    $ say_line(None, "fireworks/ch2:33190188e2", "По нему шла запись. Голос старосты города, ровный, записанный много лет назад.")

    $ say_line(None, "fireworks/ch2:727d998075", "«…и приглашаем всех жителей и гостей на праздник огня. Салют начнётся в двадцать ноль-ноль. Просим соблюдать порядок и не забывать о детях…»")

    $ say_line(None, "fireworks/ch2:83e7e00896", "Запись кончилась. Пауза. И началась снова.")

    $ say_line(None, "fireworks/ch2:926f32a759", "«…и приглашаем всех жителей и гостей…»")

    $ say_line(daichi, "fireworks/ch2:11430cbd67", "Выключите.")
    $ say_line(kaede, "fireworks/ch2:bf8be41069", "Не трогай. Пусть работает.")
    $ say_line(daichi, "fireworks/ch2:ade1459036", "Каэдэ!")
    $ say_line(kaede, "fireworks/ch2:4b5b56f17f", "Если он замолчит, станет слышно, что происходит снаружи. Пусть работает.")

    $ say_line(None, "fireworks/ch2:59afb7f935", "Никто не стал спорить.")

    $ say_line(None, "fireworks/ch2:bf210f3642", "Мы сидели в темноте и слушали, как город приглашает нас на праздник.")

    hide kaede
    with dissolve

    show daichi happy at fw_right
    with dissolve

    $ say_line(daichi, "fireworks/ch2:6a238cdd5f", "Продавец ушёл, а свет оставил. Классика.")

    $ say_line(None, "fireworks/ch2:042b62fcd5", "Дайти уже держал в руках два онигири.")

    $ say_line(ren, "fireworks/ch2:cf9e7defae", "Ты серьёзно?")
    $ say_line(daichi, "fireworks/ch2:22b0540003", "Я всегда серьёзен, когда голоден.")
    $ say_line(kaede, "fireworks/ch2:fb49465eee", "Положи. Это не наше.")
    $ say_line(daichi, "fireworks/ch2:9efc35a30c", "Каэдэ. Мир закончился.")
    $ say_line(kaede, "fireworks/ch2:8211698189", "Мир не закончился. Мир стал опасным. Это не одно и то же, и пока не одно и то же, еду мы не воруем.")

    $ say_line(None, "fireworks/ch2:aeaecf75f0", "Он положил онигири обратно. Медленно. Так, чтобы все видели, что он не согласен.")

    show mio neutral at fw_center
    with dissolve

    $ say_line(mio, "fireworks/ch2:db927dba28", "Тут холодно.")
    $ say_line(ren, "fireworks/ch2:2c92a2ff7a", "Холодильники.")
    $ say_line(mio, "fireworks/ch2:7601798f9a", "Нет. Тут холодно по-другому.")

    $ say_line(None, "fireworks/ch2:8a254640ca", "Она была права, и я не сразу сообразил почему. Кондиционер. Он работал. В городе без электричества — работал кондиционер.")
    $ say_line(None, "fireworks/ch2:596b1f1258", "Свет в комбини был не случайностью. Что-то ещё работало.")

    hide mio
    with dissolve

    show hinata sad at fw_left
    with dissolve

    $ say_line(None, "fireworks/ch2:55b41f1aa8", "Хината стояла у полки с напитками и держала левый рукав правой рукой.")
    $ say_line(None, "fireworks/ch2:3b3002b9da", "Я подошёл.")

    $ say_line(ren, "fireworks/ch2:6749bb6ef9", "Покажи.")
    hinata surprised "Что показать?"
    $ say_line(ren, "fireworks/ch2:ab362e7a7a", "Рукав.")
    $ say_line(hinata, "fireworks/ch2:d9b77afc94", "Рен, у меня всё нормально.")
    $ say_line(ren, "fireworks/ch2:e7fac89204", "Тогда покажи.")
    hinata angry "Отстань."

    $ say_line(None, "fireworks/ch2:4ffcf66b3c", "Она сказала это громче, чем хотела. Каэдэ обернулась. Дайти перестал жевать.")

    hinata sad "…Извини. Я просто устала. Там была давка, меня кто-то дёрнул за рукав, я испугалась. Всё."
    $ say_line(ren, "fireworks/ch2:43ee585472", "Хорошо.")
    $ say_line(hinata, "fireworks/ch2:a8b7184aea", "Хорошо?")

    $ say_line(None, "fireworks/ch2:dc8bccfb41", "Я не поверил. Но у меня не было причины не верить, кроме той, что я знал её двенадцать лет.")

    hide hinata
    with dissolve

    $ say_line(None, "fireworks/ch2:b8e1707429", "Каэдэ выключила свет.")

    scene bg fw konbini dark
    with Dissolve(0.5)

    $ say_line(daichi, "fireworks/ch2:4bbb19b50b", "Эй!")
    $ say_line(kaede, "fireworks/ch2:12adb6482b", "Тихо.")
    $ say_line(daichi, "fireworks/ch2:71e34554b0", "Ты что делаешь?!")
    $ say_line(kaede, "fireworks/ch2:e3eef3bec0", "Думаю.")

    $ say_line(None, "fireworks/ch2:0bca5c5d3e", "В темноте комбини стало слышно всё: гудение холодильников, шорох пакета, дыхание пяти человек.")
    $ say_line(None, "fireworks/ch2:a6c0ea6731", "И ещё одно — снаружи. Медленные шаги по асфальту.")

    show kaede neutral at fw_left
    with dissolve

    $ say_line(kaede, "fireworks/ch2:eaf3f71ab2", "Тот человек. У ларька. Он шёл не за нами.")
    $ say_line(ren, "fireworks/ch2:063909947b", "За светом.")
    $ say_line(kaede, "fireworks/ch2:a58f2b2884", "Да.")

    $ say_line(None, "fireworks/ch2:6ec87882d4", "Она подошла к стеклу и посмотрела наружу. Я встал рядом.")

    $ say_line(None, "fireworks/ch2:83b7bdf5c9", "По улице шли четверо. Не вместе — по одному, на разном расстоянии, все в одну сторону. Все смотрели на витрину.")
    $ say_line(None, "fireworks/ch2:3218c1969d", "Один остановился у двери и прижался лицом к стеклу. У него было лицо человека, который устал и очень хочет спать.")

    $ say_line(daichi, "fireworks/ch2:4af5d41d3e", "Они нас видят?")
    $ say_line(kaede, "fireworks/ch2:0cf37f9bf4", "Они видят свет.")

    $ say_line(None, "fireworks/ch2:ef568eeeb3", "Мы стояли в темноте и смотрели, как они стоят в темноте и смотрят на нас.")

    $ say_line(None, "fireworks/ch2:c21a78ec88", "Потом тот, у двери, повернул голову — резко, как будто услышал что-то за спиной, — и ушёл. Остальные ушли за ним, один за другим, по команде, которой мы не слышали.")

    $ say_line(None, "fireworks/ch2:34293e0e75", "Снаружи стало тихо, и в этой тишине стал слышен весь город.")

    $ say_line(None, "fireworks/ch2:03d9379202", "Где-то работала сигнализация — одна, далеко, на той стороне залива. Где-то лаяла собака. Она замолчала и больше не залаяла.")
    $ say_line(None, "fireworks/ch2:d2e41cdab3", "И один раз, очень далеко, кто-то кричал. Долго. Потом перестал.")

    $ say_line(ren, "fireworks/ch2:9542a43ed0", "Что это было?")
    $ say_line(kaede, "fireworks/ch2:6ef43f066e", "Звук. Где-то далеко что-то упало, и они ушли на это.")

    show daichi serious at fw_right
    with dissolve

    $ say_line(daichi, "fireworks/ch2:9ecd122400", "То есть они идут на шум.")
    $ say_line(kaede, "fireworks/ch2:f7c85b799f", "И на свет.")
    $ say_line(daichi, "fireworks/ch2:1eb4cbafce", "Это же как… как комары.")
    $ say_line(kaede, "fireworks/ch2:c5fea5581a", "Комары не убивают людей.")
    $ say_line(daichi, "fireworks/ch2:65dc527f42", "Некоторые убивают. Комары вообще самая смертоносная…")
    $ say_line(kaede, "fireworks/ch2:c78f631c89", "Ичиносэ.")
    $ say_line(daichi, "fireworks/ch2:670cc58954", "Молчу.")

    $ say_line(None, "fireworks/ch2:4258f1a0d1", "Дайти замолчал на четыре секунды. Для него это был рекорд.")

    $ say_line(None, "fireworks/ch2:0525994a29", "Его телефон завибрировал.")

    $ fw_sfx("buzz", volume=0.9)

    $ say_line(None, "fireworks/ch2:f5b83b10cd", "Экран загорелся в темноте — белым, на весь комбини.")

    daichi surprised "Мам…"

    $ say_line(None, "fireworks/ch2:6313130779", "Он успел увидеть имя. Потом в стекло ударило сразу трое.")

    $ fw_sfx("door", volume=0.9)

    $ say_line(None, "fireworks/ch2:2a75f4cf93", "Стекло выдержало. Дверь — нет, дверь была раздвижная, и она дёрнулась в раме, но не открылась.")

    kaede angry "Экран! Убери экран!"
    $ say_line(daichi, "fireworks/ch2:fab9bed1f4", "Я не могу, я…")
    $ say_line(kaede, "fireworks/ch2:3d30b09087", "ДАЙТИ!")

    $ say_line(None, "fireworks/ch2:5748b7663b", "Он уронил телефон экраном вниз. Свет погас. Мы стояли в темноте и слушали, как снаружи скребут по стеклу.")

    pause 1.5

    $ say_line(None, "fireworks/ch2:3e80b1c936", "Через минуту всё стихло.")

    $ say_line(None, "fireworks/ch2:1fdc045d3d", "Телефон лежал экраном вниз. Я поднял его.")

    $ say_line(None, "fireworks/ch2:e420014d28", "Сообщение пришло в двадцать один ноль семь. Оно шло до нас два часа и дошло, когда всё уже было неважно.")

    $ say_line(None, "fireworks/ch2:3b36d7e5f9", "«Дайти, ты где. Позвони. Я на работе, у нас всё нормально, но ты позвони.»")

    $ say_line(None, "fireworks/ch2:18f525750a", "Я прочитал это дважды. Потом отдал ему телефон.")

    $ say_line(None, "fireworks/ch2:4d2042b0f3", "Он прочитал один раз и убрал в карман.")

    $ say_line(daichi, "fireworks/ch2:42f4b309d1", "Нормально у неё.")
    $ say_line(daichi, "fireworks/ch2:d71f7975c5", "Она в порту работает. На складе. Значит, она в порту.")

    $ say_line(None, "fireworks/ch2:81120919a9", "Он сказал это так, как будто нашёл решение.")

    $ say_line(None, "fireworks/ch2:4525ff8b07", "Может, и нашёл.")

    show mio neutral at fw_center
    with dissolve

    $ say_line(mio, "fireworks/ch2:69da3c774e", "Рен.")
    $ say_line(ren, "fireworks/ch2:cfbf5152cf", "Да.")
    $ say_line(mio, "fireworks/ch2:5ef07e83cd", "А мама?")

    $ say_line(None, "fireworks/ch2:706ad0b066", "Я не ответил сразу. Мио не переспросила — она умела ждать ответа так, что он становился тяжелее.")

    $ say_line(ren, "fireworks/ch2:063c66f4c3", "Она дома.")
    $ say_line(mio, "fireworks/ch2:a8e3fb8807", "Тогда мы пойдём домой?")
    $ say_line(ren, "fireworks/ch2:986b6dc0a5", "Нет.")
    $ say_line(mio, "fireworks/ch2:9e64f9e869", "Почему?")
    $ say_line(ren, "fireworks/ch2:45d8715aa9", "Потому что домой мы не дойдём. А до катера дойдём.")

    $ say_line(None, "fireworks/ch2:fed1f2a3fe", "Она кивнула. Она поняла быстрее, чем я рассчитывал, и это было хуже всего.")

    show mio neutral at fw_center
    with dissolve

    $ say_line(mio, "fireworks/ch2:79730560a5", "Они ушли.")
    $ say_line(ren, "fireworks/ch2:08d7ec42ec", "Ты видишь?")
    $ say_line(mio, "fireworks/ch2:de32c79029", "Я слышу. Они всегда уходят, когда становится тихо.")

    $ say_line(None, "fireworks/ch2:2b36bc7d79", "Мы все посмотрели на неё. Она пожала плечами, как будто сказала что-то очевидное.")

    $ say_line(mio, "fireworks/ch2:49cd89bde4", "Они не толкаются. Я смотрела. Когда их много, они не натыкаются друг на друга. Значит, они не просто идут, куда хотят. Они идут на что-то.")
    $ say_line(kaede, "fireworks/ch2:02ec60dd51", "На громкое.")
    $ say_line(mio, "fireworks/ch2:315ab5eb96", "На самое громкое.")

    $ say_line(None, "fireworks/ch2:a64099b1ca", "Каэдэ долго молчала. Потом сказала:")

    $ say_line(kaede, "fireworks/ch2:adacaf52b5", "Тогда мы больше не разговариваем громко.")

    scene bg fw konbini dark
    with Dissolve(0.4)

    $ say_line(None, "fireworks/ch2:32e4bf290f", "Мы сели на пол между полками и говорили шёпотом. Это оказалось труднее, чем кажется: шёпотом нельзя спорить.")

    show kaede neutral at fw_three_left
    show mio neutral at fw_three_center
    show daichi sad at fw_three_right
    with dissolve

    $ say_line(daichi, "fireworks/ch2:52271ac38d", "Мне надо домой.")
    $ say_line(kaede, "fireworks/ch2:1a248c60ed", "Не надо.")
    $ say_line(daichi, "fireworks/ch2:0bfba9e27d", "Там мать.")
    $ say_line(kaede, "fireworks/ch2:f5e8fc87ce", "Твоя мать отправила сообщение сорок минут назад. Если бы сеть работала, оно пришло бы сразу.")
    $ say_line(daichi, "fireworks/ch2:ba0b3f086e", "Значит, сеть…")
    $ say_line(kaede, "fireworks/ch2:2223388007", "Значит, сеть умерла вместе со всем остальным. И значит, ты не знаешь, что там. А идти в темноте, чтобы узнать, — это не смелость. Это трата.")

    $ say_line(None, "fireworks/ch2:9f09b4cba8", "Он посмотрел на неё так, что я впервые за вечер подумал, что Дайти может ударить человека.")

    daichi angry "Ты вообще человек?"
    $ say_line(kaede, "fireworks/ch2:f07d8476aa", "Нет. Я председатель совета. Это почти то же самое, только людей жалко меньше.")

    $ say_line(None, "fireworks/ch2:a0419397b0", "Она сказала это ровно. И я не понял, шутит она или нет. Кажется, она тоже не поняла.")

    hide kaede
    hide mio
    hide daichi
    with dissolve

    show hinata sad at fw_center
    with dissolve

    $ say_line(hinata, "fireworks/ch2:d5e1b289ec", "Хватит.")

    $ say_line(None, "fireworks/ch2:522ae43edb", "Хината сидела на полу, обхватив колени. Голос у неё был тихий, но такой, что все замолчали.")

    $ say_line(hinata, "fireworks/ch2:46d78ed323", "Мы не дойдём до дома Дайти. Мы не дойдём до дома никого. Нам надо решить, куда мы дойдём вместе, и идти туда.")
    $ say_line(kaede, "fireworks/ch2:0e31a8d06b", "Согласна.")
    $ say_line(hinata, "fireworks/ch2:9c07424dfb", "Я не с тобой разговариваю.")
    $ say_line(kaede, "fireworks/ch2:1fa1a49762", "…")

    $ say_line(None, "fireworks/ch2:c05d6ae7cf", "Это был первый раз, когда я видел, как Каэдэ Мидзуки не нашлась что ответить.")

    $ say_line(None, "fireworks/ch2:eaf821a426", "Все разошлись по полкам — каждый делал вид, что чем-то занят.")

    show hinata sad at fw_center
    with dissolve

    $ say_line(ren, "fireworks/ch2:be12e3c4e5", "Ты правда в порядке?")
    $ say_line(hinata, "fireworks/ch2:eea437c6bb", "Нет.")

    $ say_line(None, "fireworks/ch2:e77a1ef990", "Я сел рядом. За весь вечер это было первое честное «нет».")

    $ say_line(hinata, "fireworks/ch2:5c30ee7a79", "Рен, если я тебе что-то скажу, ты сделаешь какую-нибудь глупость.")
    $ say_line(ren, "fireworks/ch2:8c8a112d41", "Скорее всего.")
    $ say_line(hinata, "fireworks/ch2:15e2e5f913", "Вот поэтому я и не скажу.")
    $ say_line(ren, "fireworks/ch2:c753cef0b2", "Это нечестно.")
    $ say_line(hinata, "fireworks/ch2:3a6faafa52", "Я знаю.")

    $ say_line(None, "fireworks/ch2:bae52605ba", "Она положила голову мне на плечо ровно на одну секунду и убрала.")

    $ say_line(hinata, "fireworks/ch2:5ecaf56232", "Всё. Забудь. Пойдём.")

    hide hinata
    with dissolve

    hide hinata
    with dissolve

    $ say_line(None, "fireworks/ch2:bff00fe9c0", "Я закрыл глаза и попробовал вспомнить всё, что видел за последний месяц.")
    $ say_line(None, "fireworks/ch2:a0d745e846", "Делал не специально. Я всегда это делаю.")

    $ say_line(None, "fireworks/ch2:423fbcbe75", "И вспомнил: объявление на станции. Белый лист, приклеенный скотчем к стеклу кассы, с датой и двумя строчками.")

    show mio neutral at fw_center
    with dissolve

    $ say_line(ren, "fireworks/ch2:3ea05af281", "Катер.")
    $ say_line(kaede, "fireworks/ch2:5ea3ad5964", "Что?")
    $ say_line(ren, "fireworks/ch2:ceba3891b7", "На станции висит объявление. На время фестиваля рейсовый катер «Надэсико» уходит в шесть ноль-ноль. Не в шесть десять, как обычно. В шесть ноль-ноль — потому что в шесть десять начинается отлив.")
    $ say_line(mio, "fireworks/ch2:bdfd9ac47b", "Ты помнишь объявление?")
    $ say_line(ren, "fireworks/ch2:811d910b20", "Я его видел.")
    $ say_line(kaede, "fireworks/ch2:128aef35df", "Когда?")
    $ say_line(ren, "fireworks/ch2:6618a83a34", "Двенадцатого. Я стоял на платформе сорок минут, потому что поезд опоздал.")

    $ say_line(None, "fireworks/ch2:c2b0d2098b", "Каэдэ смотрела на меня секунды три. Я видел, как в её голове что-то пересчитывается.")

    $ say_line(kaede, "fireworks/ch2:727b5c97bf", "Сейчас двадцать один сорок. До шести — восемь часов двадцать минут.")
    $ say_line(daichi, "fireworks/ch2:dbe43e1ca9", "Мы дойдём за час.")
    $ say_line(kaede, "fireworks/ch2:894810e846", "Мы дойдём за час, если не будет ничего. Что-то будет.")

    $ say_line(None, "fireworks/ch2:4234371084", "Она достала из кармана сложенный лист — настоящий, бумажный, из школьного блокнота — и начала рисовать.")

    show kaede neutral at fw_left
    with dissolve

    $ say_line(kaede, "fireworks/ch2:cbab0fd663", "Порт здесь. Мы здесь. Прямая дорога — вдоль моря, но она перекрыта, там уже была давка.")
    $ say_line(kaede, "fireworks/ch2:2031c0bb5a", "Значит, станция. Электричка — если она ходит, это двадцать минут.")
    $ say_line(ren, "fireworks/ch2:48b6c2a97f", "Она не ходит.")
    $ say_line(kaede, "fireworks/ch2:566799e6f7", "Почему ты так уверен?")
    $ say_line(ren, "fireworks/ch2:74f2b944d3", "Потому что в городе нет света, а электричка не ездит без света.")
    $ say_line(kaede, "fireworks/ch2:4e4eb93875", "…Логично.")

    $ say_line(None, "fireworks/ch2:7da6c07274", "Она зачеркнула линию и нарисовала новую.")

    $ say_line(kaede, "fireworks/ch2:c9ba564d29", "Тогда пешком. Через школу — там спортзал, там могут быть люди. Потом тоннель. За тоннелем уже порт.")
    $ say_line(daichi, "fireworks/ch2:11f893cf29", "Тоннель. Ночью. В темноте.")
    $ say_line(kaede, "fireworks/ch2:a58f2b2884", "Да.")
    $ say_line(daichi, "fireworks/ch2:a5e851b3f1", "Отлично. Просто отлично. Я всегда мечтал.")

    hide kaede
    hide mio
    with dissolve

    $ say_line(None, "fireworks/ch2:d9ed1239a1", "Через полчаса снаружи, совсем рядом, кто-то позвал.")

    $ say_line(None, "fireworks/ch2:f18c18d75d", "«Помогите.»")

    $ say_line(None, "fireworks/ch2:470d0e065a", "Один раз. Потом ещё раз, тише.")

    $ say_line(None, "fireworks/ch2:ac7467a46b", "Мы все замерли.")

    $ say_line(daichi, "fireworks/ch2:cd3d3cfaf0", "Это человек.")
    $ say_line(kaede, "fireworks/ch2:6714c84147", "Это голос.")
    $ say_line(daichi, "fireworks/ch2:2de018c5fd", "Это человек, Каэдэ!")
    $ say_line(kaede, "fireworks/ch2:2979247950", "Люди не стоят в темноте и не зовут одинаково. Это одно слово. Он повторяет одно слово.")

    $ say_line(None, "fireworks/ch2:ac967487a3", "Мы слушали. Пять раз. Семь. Одно и то же слово, с одинаковыми паузами, как метроном.")

    $ say_line(None, "fireworks/ch2:fcabb9bb38", "Потом оно ушло в сторону и стихло.")

    $ say_line(None, "fireworks/ch2:06d1257ef3", "Никто не встал. Никто не сказал ни слова.")

    show mio sad at fw_center
    with dissolve

    $ say_line(mio, "fireworks/ch2:fb5fa780be", "Он был живой.")
    $ say_line(kaede, "fireworks/ch2:a58f2b2884", "Да.")
    $ say_line(mio, "fireworks/ch2:c0a8316cd0", "Мы его не пустили.")
    $ say_line(kaede, "fireworks/ch2:a58f2b2884", "Да.")

    $ say_line(None, "fireworks/ch2:6b871542ae", "Она не стала объяснять. Объяснения не было.")

    hide mio
    with dissolve

    $ say_line(None, "fireworks/ch2:4181781ce0", "Мы просидели в комбини ещё сорок минут. Дайти нашёл фонарик в подсобке и не включил его — просто держал.")
    $ say_line(None, "fireworks/ch2:b43cb6a8ae", "Хината дважды выходила «подышать» и возвращалась всё более серой.")

    $ say_line(None, "fireworks/ch2:8bb57361b0", "В двадцать два тридцать мы вышли.")

    scene bg fw street dark
    with Dissolve(1.2)

    $ fw_music("night", fade=2.0)

    $ say_line(None, "fireworks/ch2:c37d734b49", "Улица была чёрная и очень тихая. Где-то на дальнем конце горел автомат с напитками — единственный свет на весь квартал.")

    show kaede neutral at fw_left
    with dissolve

    $ say_line(kaede, "fireworks/ch2:9be98129c8", "Правила. Первое: не светить. Второе: не шуметь. Третье: если кто-то отстал — он не кричит, он догоняет.")
    $ say_line(daichi, "fireworks/ch2:6c0801bd20", "А если он не может догнать?")
    $ say_line(kaede, "fireworks/ch2:b4bde3ba5d", "Тогда мы уже ничего не сможем сделать, и крик только добавит нам проблем.")

    $ say_line(None, "fireworks/ch2:236fec0377", "Она сказала это спокойно. Она повторяла это себе всю дорогу от комбини до двери.")

    hide kaede
    with dissolve

    $ say_line(None, "fireworks/ch2:063cc76e01", "Мы пошли к станции.")

    $ say_line(None, "fireworks/ch2:205b8c90f6", "Никто не сказал ни слова про салют. Но я думал о нём всю дорогу — о том, как он собрал их всех в одну точку, а потом замолчал.")

    return
