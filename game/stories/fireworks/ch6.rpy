## Глава шестая. Порт.
##
## Рассвет, катер и развязка. Развилка из пятой главы меняет только эту сцену:
## успели они или нет. Финал в обоих случаях тихий, без речей и без морали.

label fw_chapter_six:

    $ save_name = "Ночь фейерверков — гл. 6"
    $ fw_music("dawn", fade=4.0)

    $ say_line(centered, "fireworks/ch6:c92330aa48", "{font=fonts/NotoSerif-Regular.ttf}{size=+26}{color=#d8c9a0}Глава шестая{/color}{/size}\n{size=+6}Порт{/size}{/font}")

    scene bg fw port dawn
    with Dissolve(2.0)

    $ say_line(None, "fireworks/ch6:c57a605db0", "Небо на востоке было цвета разбавленного вина. Море было спокойное — в Хамаде оно почти всегда спокойное.")

    $ say_line(None, "fireworks/ch6:c88b8ddd9b", "Катер стоял у причала, белый, с облупленной краской на борту и названием, которое читалось только вблизи.")

    if fw_ending == "boat":
        jump fw_port_intime
    else:
        jump fw_port_late


label fw_port_intime:

    $ say_line(None, "fireworks/ch6:957c9a57fe", "«Надэсико».")

    $ say_line(None, "fireworks/ch6:d15f499130", "У трапа стоял матрос с фонарём и списком, и он не светил людям в лицо. Он светил им на руки.")

    $ say_line(None, "fireworks/ch6:d2e7d26a3f", "Очередь шла медленно.")

    $ say_line(None, "fireworks/ch6:824cccc01f", "Люди в ней были разные. Женщина с ребёнком на руках. Двое стариков, которые держались друг за друга одинаково, как две ветки одного дерева. Парень в форме с бейсбольной битой, которую он держал как зонт.")

    $ say_line(None, "fireworks/ch6:5bdfb834ef", "Никто не разговаривал. Всю ночь люди кричали, звонили, стучали в двери — а здесь молчали.")

    $ say_line(None, "fireworks/ch6:12e27186db", "Матрос светил фонарём и говорил только одно слово: «следующий».")

    $ say_line(None, "fireworks/ch6:91c15628ab", "Это единственное слово, которое я запомню из этого утра.")

    $ say_line(None, "fireworks/ch6:cd952041f5", "Перед нами стоял парень с перевязанной рукой. Матрос посветил на бинт. Парень сказал, что это порез, что он упал на стекло, что он может показать — он правда мог показать.")
    $ say_line(None, "fireworks/ch6:cebf5e0be9", "Матрос молчал.")
    $ say_line(None, "fireworks/ch6:b90b23231d", "Парень кричал ещё секунд десять. Потом его увели двое из очереди — не грубо, под локти, — и он больше не кричал.")
    $ say_line(None, "fireworks/ch6:ef897c60a5", "Никто не сказал ни слова. Все смотрели в сторону.")

    $ say_line(None, "fireworks/ch6:000c2029ab", "В этой очереди Дайти остановился.")

    show daichi surprised at fw_right
    with dissolve

    $ say_line(daichi, "fireworks/ch6:c53582df96", "…Мам.")

    $ say_line(None, "fireworks/ch6:9657bbb873", "Женщина в рабочей куртке у самого трапа обернулась.")

    $ say_line(None, "fireworks/ch6:1763cd6e3a", "Она ничего не сказала. Подошла и взяла его за плечи. Они постояли так секунд пять, и никто из нас не решился смотреть.")

    hide daichi
    with dissolve

    $ say_line(None, "fireworks/ch6:c6e895f5cd", "Потом она посмотрела на нас. На Хинату. И всё поняла сразу — так, как понимают только люди, которые работают в порту и видели, как вода забирает дома.")

    show kaede neutral at fw_left
    show daichi sad at fw_right
    with dissolve

    $ say_line(daichi, "fireworks/ch6:cb5b21ac1d", "Он смотрит на руки.")
    $ say_line(kaede, "fireworks/ch6:a58f2b2884", "Да.")
    $ say_line(daichi, "fireworks/ch6:0b243a9a3f", "Значит, они знают.")
    $ say_line(kaede, "fireworks/ch6:c9ccdd6fe0", "Значит, они знают.")

    $ say_line(None, "fireworks/ch6:32e97fc148", "Очередь была короткая. Двадцать человек, может, тридцать. Люди стояли молча, и в этой очереди было больше ужаса, чем во всём тоннеле.")

    show hinata pale at fw_center
    with dissolve

    $ say_line(None, "fireworks/ch6:7f2caad91b", "Хината стояла рядом и смотрела на катер так, как смотрят на что-то, что уже не для них.")

    $ say_line(hinata, "fireworks/ch6:999f188100", "Знаешь, о чём я думала в тоннеле?")
    $ say_line(ren, "fireworks/ch6:8211311fb3", "О чём?")
    $ say_line(hinata, "fireworks/ch6:e2911d206b", "Что я ни разу не была за морем.")

    $ say_line(None, "fireworks/ch6:29e89958cd", "Она сказала это спокойно, как говорят о погоде.")

    $ say_line(hinata, "fireworks/ch6:0e05cd51e9", "Все ездили. Каэдэ ездила. Дайти ездил. А я всё время тренировалась, потому что если не тренироваться, то не поедешь на соревнования, а если не поедешь на соревнования — то зачем вообще бегать.")
    $ say_line(hinata, "fireworks/ch6:430ca10c6d", "В общем, я всё время бежала в одну сторону.")

    $ say_line(ren, "fireworks/ch6:9948e80601", "Куда?")
    $ say_line(hinata, "fireworks/ch6:be1c120e78", "К финишу. Я думала, что за ним что-то есть.")

    hide hinata
    with dissolve

    $ say_line(None, "fireworks/ch6:af8cc17bad", "Мы подошли.")

    show kaede neutral at fw_left
    with dissolve

    $ say_line(kaede, "fireworks/ch6:d30de4831f", "Нас пятеро. Четверо взрослых и ребёнок.")

    $ say_line(None, "fireworks/ch6:26c5aba882", "Матрос посветил на её руки. Потом на руки Дайти. Потом на мои.")

    $ say_line(None, "fireworks/ch6:639d3519e4", "Потом на Хинату.")

    hide kaede
    with dissolve

    show hinata pale at fw_center
    with dissolve

    $ say_line(None, "fireworks/ch6:5e693c08bb", "Она сама задрала рукав. Не стала ждать, пока попросят.")

    $ say_line(sailor, "fireworks/ch6:61c86155cf", "…")

    $ say_line(None, "fireworks/ch6:e74f9480e6", "Матрос опустил фонарь. Отступил на полшага в сторону, освобождая трап.")

    $ say_line(None, "fireworks/ch6:dc3e927311", "Хината кивнула. Как будто он сделал что-то вежливое.")

    $ say_line(hinata, "fireworks/ch6:f6ac2a9ea9", "Спасибо.")

    $ say_line(None, "fireworks/ch6:de81a64ab9", "И отошла.")

    pause 1.5

    show kaede sad at fw_left
    with dissolve

    $ say_line(kaede, "fireworks/ch6:8ef295ca54", "Я остаюсь.")

    $ say_line(None, "fireworks/ch6:8b57166faf", "Она сказала это тихо и ровно. Так говорят то, что решили заранее.")

    show kaede sad at fw_left
    with dissolve

    $ say_line(kaede, "fireworks/ch6:f2bee2e0a3", "Хината.")
    $ say_line(hinata, "fireworks/ch6:dc94a01894", "Да.")
    $ say_line(kaede, "fireworks/ch6:5cc809c856", "Я была неправа.")
    $ say_line(hinata, "fireworks/ch6:072be581fb", "В чём?")
    $ say_line(kaede, "fireworks/ch6:e4678a5379", "В том, что сказала в комбини. Про «трату». Ты не трата.")

    $ say_line(None, "fireworks/ch6:82a65a12f5", "Хината посмотрела на неё и медленно улыбнулась.")

    $ say_line(hinata, "fireworks/ch6:3b91c81e01", "Ты правда сейчас это сказала. Вслух.")
    $ say_line(kaede, "fireworks/ch6:6ab3adf52d", "Не заставляй меня повторять.")
    $ say_line(hinata, "fireworks/ch6:75bc728ca3", "Не буду.")

    hide kaede
    with dissolve

    $ say_line(hinata, "fireworks/ch6:eea437c6bb", "Нет.")

    $ say_line(kaede, "fireworks/ch6:52da540c9c", "Я не спрашиваю.")

    $ say_line(hinata, "fireworks/ch6:c8f99e3223", "Каэдэ. Кто-то должен довезти их до берега и объяснить, что здесь было. Ты умеешь объяснять.")

    $ say_line(None, "fireworks/ch6:73ab0dd31c", "Каэдэ посмотрела на неё. Долго.")

    $ say_line(kaede, "fireworks/ch6:de55a0c4da", "Я не хочу.")

    $ say_line(None, "fireworks/ch6:7ca8287c9c", "Вот и всё, что она сказала. Три слова, и в них было больше, чем во всех её планах за ночь.")

    hide kaede
    with dissolve

    show daichi sad at fw_right
    with dissolve

    $ say_line(None, "fireworks/ch6:151462da0e", "Дайти взял Хинату за плечи и ничего не сказал. Он стоял так секунды три, а потом матрос тронул его за локоть, и он пошёл.")

    $ say_line(None, "fireworks/ch6:9f9c0f640b", "Он не обернулся. Не мог.")

    hide daichi
    with dissolve

    show mio sad at fw_center
    with dissolve

    $ say_line(None, "fireworks/ch6:1c86d7cfa4", "Мио не отпускала мою руку.")

    $ say_line(mio, "fireworks/ch6:9444f6d97a", "Я не поеду.")

    $ say_line(ren, "fireworks/ch6:23698742b3", "Поедешь.")

    $ say_line(mio, "fireworks/ch6:69da3c774e", "Рен.")

    $ say_line(ren, "fireworks/ch6:2013f4dc38", "Мио.")

    $ say_line(None, "fireworks/ch6:073d8107c8", "Я присел, чтобы быть с ней одного роста. Это было трудно. Не физически.")

    $ say_line(ren, "fireworks/ch6:3023cdacae", "Ты видишь, что происходит?")

    $ say_line(mio, "fireworks/ch6:0c03c90690", "Да.")

    $ say_line(ren, "fireworks/ch6:2529bebd9f", "Тогда ты понимаешь, что я не могу поехать. А ты можешь.")

    $ say_line(mio, "fireworks/ch6:cdceea13f8", "Это нечестно.")

    $ say_line(ren, "fireworks/ch6:cfbf5152cf", "Да.")

    $ say_line(None, "fireworks/ch6:58213d474a", "Она посмотрела на меня. Она не плакала — Мио никогда не плакала, когда это было важно.")

    $ say_line(mio, "fireworks/ch6:591e64ed0d", "Ты всё запомнишь.")

    $ say_line(ren, "fireworks/ch6:dcc2bbe2b5", "Запомню.")

    $ say_line(mio, "fireworks/ch6:9c32560f60", "Всё-всё.")

    $ say_line(ren, "fireworks/ch6:e9cf803364", "Всё-всё.")

    $ say_line(None, "fireworks/ch6:ca32bfecb3", "У Мио в руках всё ещё был пакет с водой. Рыбка была жива. Я не понимаю, как она выжила всю эту ночь в пакете, который передавали из рук в руки.")

    $ say_line(mio, "fireworks/ch6:b1c0d18546", "Её нельзя на катер.")
    $ say_line(ren, "fireworks/ch6:de3b445c4f", "Почему?")
    $ say_line(mio, "fireworks/ch6:e7c974b5f0", "Там не разрешают с водой.")

    $ say_line(None, "fireworks/ch6:f2fc8977c7", "Она подошла к краю причала, наклонилась и вылила пакет в море.")

    $ say_line(None, "fireworks/ch6:602315b68a", "Красная точка секунду покрутилась у поверхности и ушла вниз.")

    $ say_line(mio, "fireworks/ch6:335d1e2e9b", "Теперь она дома.")

    $ say_line(None, "fireworks/ch6:71e70d05c2", "Я поднял её на руки и передал через борт. Матрос принял её и поставил на палубу.")

    hide mio
    with dissolve

    jump fw_port_departure


label fw_port_late:

    $ say_line(None, "fireworks/ch6:8cb8b13241", "Он уже отходил.")

    $ say_line(None, "fireworks/ch6:d9d688f644", "Мы вышли из тоннеля, когда небо было серым, а до порта оставалось двадцать минут быстрым шагом. Мы прошли их за одиннадцать.")

    $ say_line(None, "fireworks/ch6:f92310a4e4", "И увидели, как «Надэсико» отходит от причала.")

    show kaede angry at fw_left
    with dissolve

    $ say_line(kaede, "fireworks/ch6:d7dce87a9f", "Стойте! СТОЙТЕ!")

    $ fw_sfx("boom", volume=0.5)

    $ say_line(None, "fireworks/ch6:a930916a12", "Она закричала. Первый раз за всю ночь, громко, во всё горло — единственное, что она могла сделать, и оно ничего не меняло.")

    $ say_line(None, "fireworks/ch6:4c6cce9d55", "Катер сбросил ход.")

    show daichi surprised at fw_right
    with dissolve

    $ say_line(daichi, "fireworks/ch6:068e570509", "Он встал! Он встал, смотрите!")

    $ say_line(None, "fireworks/ch6:eb992097cf", "Матрос на корме повернулся. Посмотрел на нас. Посмотрел на расстояние между бортом и причалом — метр, может, полтора.")

    $ say_line(None, "fireworks/ch6:eaf0a70712", "И показал рукой на ребёнка.")

    show mio sad at fw_center
    with dissolve

    $ say_line(sailor, "fireworks/ch6:73d05f97ab", "Девчонку — давай. Быстро.")

    $ say_line(None, "fireworks/ch6:cd5fd246b3", "Я поднял Мио и передал её через воду. Матрос поймал. Её ноги на секунду повисли над чёрной водой, и я запомнил это.")

    $ say_line(None, "fireworks/ch6:dbd62433b0", "Потом он посмотрел на нас — на меня, на Хинату, на Каэдэ и Дайти.")

    $ say_line(sailor, "fireworks/ch6:44c27ba6c3", "Остальные не влезут. Отходим.")

    $ say_line(daichi, "fireworks/ch6:cdf4886d32", "Мы можем…")
    $ say_line(sailor, "fireworks/ch6:5f7e2445f7", "Не влезете.")

    $ say_line(None, "fireworks/ch6:414a95077d", "Дайти посмотрел на меня. Я кивнул.")

    $ say_line(None, "fireworks/ch6:d8a6370722", "Он перелез через борт. Каэдэ — за ним. Она обернулась один раз, и её лицо было такое, каким я его никогда не видел и больше не увижу.")

    hide kaede
    hide daichi
    with dissolve

    jump fw_port_departure


label fw_port_departure:

    scene bg fw port dawn
    with Dissolve(1.5)

    $ say_line(None, "fireworks/ch6:3423050e39", "Катер отошёл от причала.")

    $ say_line(None, "fireworks/ch6:b809bc799d", "Он шёл медленно — в порту нельзя быстро, там сети и мели, — и поэтому уходил очень долго.")

    $ say_line(None, "fireworks/ch6:246eeae2a9", "Я стоял на краю и смотрел.")

    show hinata pale at fw_center
    with dissolve

    $ say_line(None, "fireworks/ch6:32e629828e", "Хината сидела на бетонном блоке в двух метрах от меня. Она не смотрела на катер. Она смотрела на воду прямо перед собой.")

    $ say_line(hinata, "fireworks/ch6:471fe551bd", "Ты жалеешь?")

    $ say_line(ren, "fireworks/ch6:8211311fb3", "О чём?")

    $ say_line(hinata, "fireworks/ch6:136ece4265", "О том, что не сел.")

    $ say_line(None, "fireworks/ch6:ae0e18a19e", "Я подумал. Честно подумал, секунды четыре.")

    $ say_line(ren, "fireworks/ch6:986b6dc0a5", "Нет.")

    $ say_line(hinata, "fireworks/ch6:2a8f3a9635", "Почему?")

    $ say_line(ren, "fireworks/ch6:8a5eb579f3", "Потому что ты бы осталась одна, а я бы всю жизнь это помнил.")

    $ say_line(None, "fireworks/ch6:e279028fdf", "Она засмеялась. Тихо, беззвучно, только плечи дёрнулись.")

    $ say_line(hinata, "fireworks/ch6:95f75290ec", "Ты и так будешь помнить.")

    $ say_line(ren, "fireworks/ch6:fb555cb125", "Буду.")

    hide hinata
    with dissolve

    $ say_line(None, "fireworks/ch6:14abf66da3", "Я смотрел, как он идёт, и запоминал. Борт, краску, людей на палубе, порядок, в котором они стояли.")
    $ say_line(None, "fireworks/ch6:aadd4dbf51", "Это бесполезно. Я всё равно буду это помнить.")

    $ say_line(None, "fireworks/ch6:53184f2e6d", "Рядом со мной что-то стукнуло — Хината уронила телефон. Экран не загорелся. Она даже не посмотрела.")

    $ say_line(hinata, "fireworks/ch6:9740600374", "Он всё равно не работает.")
    $ say_line(ren, "fireworks/ch6:cfbf5152cf", "Да.")
    $ say_line(hinata, "fireworks/ch6:c4a638211b", "Я всю ночь его держала. Как будто он мог понадобиться.")
    $ say_line(ren, "fireworks/ch6:9282ecede2", "Он и понадобился. Ты его держала, и тебе было чем заняты руки.")

    $ say_line(None, "fireworks/ch6:c1f9925f1b", "Она посмотрела на меня и улыбнулась. Плохо, криво, но улыбнулась.")

    $ say_line(hinata, "fireworks/ch6:02719f1a70", "Ты ужасно утешаешь.")
    $ say_line(ren, "fireworks/ch6:efc9ed1a5e", "Я знаю.")

    $ say_line(None, "fireworks/ch6:38077d1470", "Солнце вышло из-за мыса.")

    scene bg fw shore dawn
    with Dissolve(2.0)

    $ say_line(None, "fireworks/ch6:042834af48", "Оно было некрасивое — низкое, красное, слишком большое. Оно легло на воду, и вода стала розовой, и всё, что было ночью, показалось нарисованным.")

    $ say_line(None, "fireworks/ch6:d7ca06906d", "На катере кто-то стоял у кормового леера.")

    scene cg fw mio flashlight
    with Dissolve(1.5)

    $ fw_sfx("step", volume=0.4)

    $ say_line(None, "fireworks/ch6:0d1e4a5f5c", "Мио.")

    $ say_line(None, "fireworks/ch6:17d347f4ea", "Она держала в руках тот самый фонарик — из подсобки комбини, дешёвый, с треснувшим стеклом, который Дайти всю ночь носил в кармане и не включал.")

    $ say_line(None, "fireworks/ch6:f6678956c7", "Она нажала кнопку.")

    $ say_line(None, "fireworks/ch6:6f8180b8da", "Всю ночь свет означал смерть. Всю ночь они шли в темноте, считали шаги и не разговаривали громче шёпота, потому что свет и звук приводили к ним то, что ходило по улицам.")

    $ say_line(None, "fireworks/ch6:8cb2f45724", "И вот она включила фонарик, и ничего не случилось.")

    $ say_line(None, "fireworks/ch6:1b32be1c6e", "Только луч — слабый, жёлтый, совсем не достающий до берега — прошёл по воде и упёрся в мои ноги.")

    $ say_line(None, "fireworks/ch6:945fb4f35b", "Я поднял руку.")

    pause 2.0

    scene black
    with Dissolve(3.0)

    $ say_line(None, "fireworks/ch6:c9ccefe12b", "Хината села рядом и взяла меня за руку.")

    $ say_line(None, "fireworks/ch6:c56be589a1", "Её ладонь была холодная.")

    $ say_line(None, "fireworks/ch6:743f449a1b", "Как тогда, на фестивале.")

    return
