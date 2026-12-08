## Глава четвёртая. Дрейф.
##
## Задача главы: показать цену заплаты. Сайя заваривает трещину, воздух держится,
## батарея уходит в проценты. Тэсс моет чистую посуду, экипаж ест чужие рационы,
## Пел по радио называет остаток воздуха и вспоминает «Мышь». Выбор — в главе 5.

label rt_ch4:

    $ save_name = "Рацион — гл. 4"
    $ rt_power = 100
    $ rt_music("adrift", fade=6.0, volume=0.50)

    scene black
    with dissolve

    $ say_line(None, "ration/ch4:d1d973e568", "Гул исчез вчера. С тех пор тишина в корабле такая плотная, что от неё болят уши.")
    $ say_line(None, "ration/ch4:8e36862794", "В ней слышно, как в соседнем отсеке кто-то перекладывает ключ с места на место и надеется, что это не он.")

    scene bg rt aft
    with dissolve

    $ say_line(None, "ration/ch4:75109966a1", "Отсек за переборкой тёмный. Аварийная лампа светит ровно настолько, чтобы не наступить на кабель.")
    $ rt_sfx("boots", volume=0.4)
    $ say_line(None, "ration/ch4:cd5c3f07a7", "От рубки сюда сорок метров и две переборки, с фонарём это три минуты, и все три минуты слышно, как в корме ничего не гудит.")
    $ say_line(None, "ration/ch4:c5a90decfc", "Я держу фонарь. Сайя лежит на боку под обшивкой и варит трещину.")

    show rt saya neutral at rt_center
    with dissolve

    $ say_line(saya, "ration/ch4:6bed732589", "Свет ровно. Не махай.")
    $ say_line(jorn, "ration/ch4:be100a50a0", "Я не махаю.")
    $ say_line(saya, "ration/ch4:b4887afea2", "Ты махаешь. У тебя руки умнее головы, но и они уже устали.")

    $ say_line(None, "ration/ch4:957786a3a4", "Трещина идёт от шпангоута вниз, к полу, и на конце расходится на три тонких луча.")
    $ say_line(None, "ration/ch4:4fc07b3767", "Через неё шипит, тихо и без перерыва, как чайник за минуту до кипения.")
    $ say_line(None, "ration/ch4:7a8edaefe3", "Воздух не вылетает. Он уходит, как уходят деньги у человека, который не считает.")

    $ say_line(saya, "ration/ch4:ef7d25706d", "Здесь заварю. Дальше не полезу, там уже не обшивка, а фольга.")

    $ say_line(None, "ration/ch4:14df26e67c", "Она поднимает щиток на лице. На щеке остаётся полоса от резинки, на руках — мелкие старые ожоги.")

    $ say_line(None, "ration/ch4:1d2970dad7", "Электрод загорается. Пахнет горячим железом и озоном.")

    $ say_line(saya, "ration/ch4:8a79c3e9f3", "Один шов. Смотри на манометр, не на меня.")
    $ say_line(jorn, "ration/ch4:f2ae966651", "Я смотрю на манометр.")
    $ say_line(saya, "ration/ch4:25800fb507", "Ты смотришь на меня и думаешь, красивая ли я в маске.")
    $ say_line(jorn, "ration/ch4:4193ce71c2", "Я думаю, что ты в маске.")

    $ say_line(None, "ration/ch4:bdeb4fdbb3", "Стрелка стоит на месте. Это лучшая новость за сутки.")

    $ say_line(None, "ration/ch4:e7a80c25ab", "Она варит шов, потом второй — поверх того же места. Первый шов никогда не держит, она говорила это ещё на причале.")

    $ rt_power -= 24

    $ say_line(None, "ration/ch4:efe349f4b5", "Сварочник тянет из батареи больше, чем весь корабль вместе с лампами. За переборкой тикает счётчик и показывает семьдесят шесть.")

    $ say_line(jorn, "ration/ch4:932b5981f0", "Семьдесят шесть.")
    $ say_line(saya, "ration/ch4:276a5b2d7e", "Слышу.")
    $ say_line(jorn, "ration/ch4:d90c5d61a8", "Я просто сказал вслух.")
    $ say_line(saya, "ration/ch4:5f9583553d", "Говори тише. Я и так считаю.")

    $ rt_sfx("radio")
    show screen rt_comms(40)

    $ say_line(radio_voice, "ration/ch4:76eebc0ac7", "Сорок минут. Пока сорок.")
    $ say_line(jorn, "ration/ch4:3c5dd40ec3", "Понял.")
    $ say_line(radio_voice, "ration/ch4:dbea844d2d", "Ты не «понял», ты «да, Пел».")
    $ say_line(jorn, "ration/ch4:dd98aa1733", "Да, Пел.")
    $ say_line(radio_voice, "ration/ch4:f4ffc45bfc", "Вот. Теперь я знаю, что ты живой и что тебя можно достать словами.")

    $ say_line(saya, "ration/ch4:4f7af2ed2a", "Скажи ему про шов.")
    $ say_line(jorn, "ration/ch4:1f35a45634", "Зачем?")
    $ say_line(saya, "ration/ch4:ff054cda81", "Пусть знает, что воздух держим не только мы.")

    $ say_line(jorn, "ration/ch4:629877990b", "Сайя заварила. Держит.")
    $ say_line(radio_voice, "ration/ch4:dc6a3c5ec3", "Слышу. У вас стало тише — значит, держит.")

    hide screen rt_comms

    $ say_line(None, "ration/ch4:023b03d853", "Смен больше нет, но она варит до конца смены и ещё немного: руки не умеют останавливаться посреди шва.")

    $ rt_power -= 24

    $ say_line(None, "ration/ch4:2ad5e0a760", "Счётчик щёлкает на пятьдесят два. Аварийная лампа мигает два раза и остаётся гореть.")

    $ say_line(saya, "ration/ch4:c7a8acc4bf", "Всё. Дальше только хуже.")
    $ say_line(jorn, "ration/ch4:1980e41c05", "Хуже — это сколько?")
    $ say_line(saya, "ration/ch4:7ae7d8ecbe", "Хуже — это когда ты начинаешь считать, сколько хуже.")

    $ rt_sfx("radio")
    show screen rt_comms(34)

    $ say_line(radio_voice, "ration/ch4:9abb7239b9", "Тридцать четыре.")
    $ say_line(jorn, "ration/ch4:6ea8f4495a", "Стало тише?")
    $ say_line(radio_voice, "ration/ch4:38eee81bda", "Стало честнее. Я тут всё равно что в банке, только банка большая.")

    hide screen rt_comms
    hide rt saya

    scene bg rt galley
    with dissolve

    $ say_line(None, "ration/ch4:0a63e069c2", "В кают-компании горит лампа над столом. Теперь она одна на весь корабль и гордится этим.")

    show rt tess neutral at rt_right
    with dissolve

    $ say_line(None, "ration/ch4:c001a0c2e8", "Тэсс стоит у раковины и моет посуду в тазике. Вода остыла, но она её не меняет.")
    $ say_line(None, "ration/ch4:c507b1b87c", "Тарелки чистые. Она вымыла их час назад и теперь моет снова, потому что мыть больше нечего.")

    $ say_line(tess, "ration/ch4:bdb4ff066e", "Не стой над душой.")
    $ say_line(jorn, "ration/ch4:91eff10fc0", "Я мимо шёл.")
    $ say_line(tess, "ration/ch4:037ea6d99b", "Ты мимо ходишь четвёртый раз. У тебя что, дела в коридоре?")
    $ say_line(jorn, "ration/ch4:b89ea2999c", "Дела кончились вместе с приводом.")

    $ say_line(None, "ration/ch4:efc6aa8fa5", "Она держит тарелку в воде, пока не остынут пальцы, и вытирает полотенцем, которое сухое два дня.")

    $ say_line(jorn, "ration/ch4:21cf0b13ba", "Они чистые.")
    $ say_line(tess, "ration/ch4:401fc79574", "Знаю.")
    $ say_line(jorn, "ration/ch4:1da59e079b", "Тогда зачем?")
    $ say_line(tess, "ration/ch4:578feab6c6", "Затем, что руки должны быть заняты, когда голова начинает думать не туда.")

    $ say_line(None, "ration/ch4:0f9c837972", "Сажусь на табурет. Он привинчен, как всё здесь.")

    $ say_line(tess, "ration/ch4:edde342ada", "Двести раз я ходила этой полосой. Двести. И ни разу не видела там ничего.")
    $ say_line(jorn, "ration/ch4:d20856c01d", "А в последний?")
    $ say_line(tess, "ration/ch4:3d53250b27", "В последний сканер увидел мусор. Мусор, который стоял на месте и ждал.")

    $ say_line(None, "ration/ch4:265434046f", "Спокойно, как о погоде в порту. Руки не дрожат, и это хуже всего.")

    $ say_line(tess, "ration/ch4:8287ba089d", "На зелёной не бывает мусора.")

    $ say_line(None, "ration/ch4:268c12cc62", "Она говорит это не мне. Она говорит это тазику.")

    $ say_line(jorn, "ration/ch4:7b9b154873", "Там бывает только то, что за тобой смотрят.")

    $ say_line(None, "ration/ch4:6c31a538d5", "Полотенце останавливается. Она смотрит на меня так, будто я сказал что-то про её семью.")

    $ say_line(tess, "ration/ch4:b4f6959ecb", "Значит, ты слушал.")
    $ say_line(jorn, "ration/ch4:dac76dbfba", "Я всегда слушаю. Просто записываю не всё.")
    $ say_line(tess, "ration/ch4:94a684dd45", "Записывай больше. Бумага потом скажет за тебя.")

    $ say_line(None, "ration/ch4:825cff53ff", "В первый день мы спорили, чья очередь мыть. Пел сказал, что моет тот, кто меньше ел.")

    $ say_line(jorn, "ration/ch4:fec292d114", "Помнишь, как мы делили очередь?")
    $ say_line(tess, "ration/ch4:e309fdcafb", "Помню. Ты проиграл спор и всё равно не мыл.")
    $ say_line(jorn, "ration/ch4:d5b3553470", "Я мыл выборочно.")
    $ say_line(tess, "ration/ch4:8c9e0bbdbe", "Ты мыл одну кружку и называл это сменой.")
    $ say_line(tess, "ration/ch4:a1c0edea49", "Теперь очередь у всех сразу. И мыть можно хоть до утра — утро всё равно никто не назначит.")

    $ say_line(None, "ration/ch4:fb027f768a", "Она выливает воду и набирает новую. Воды здесь больше, чем воздуха.")

    $ say_line(None, "ration/ch4:b31b5d9138", "Потом мы вскрываем ящик.")

    $ say_line(None, "ration/ch4:012d699054", "В трюме девятьсот ящиков, и мы берём тот, что мешал ходить. Рацион номер четыре: галеты, паста в тюбике, банка с мясом, чай в пакетике.")

    $ say_line(None, "ration/ch4:6ba92cd979", "Это шахтёрам на Керн-4. Станция получит на девятьсот ящиков меньше и не узнает об этом никогда.")

    show rt saya neutral at rt_left
    with dissolve

    $ say_line(None, "ration/ch4:049df0a95a", "Сайя жуёт медленно. Она всегда ела быстро и много.")

    $ say_line(saya, "ration/ch4:0e12a05336", "Я думала, будет вкуснее.")
    $ say_line(tess, "ration/ch4:3d4f60bfd9", "Это не рацион виноват.")
    $ say_line(saya, "ration/ch4:27d1884bcc", "А что?")
    $ say_line(tess, "ration/ch4:c5b7f8dc41", "Воздух. Он первым забирает вкус, потом уже всё остальное.")

    $ say_line(None, "ration/ch4:e23c0b2705", "Банка открывается с сухим щелчком. Мясо когда-то было мясом, теперь держит форму.")

    $ say_line(saya, "ration/ch4:38350a5827", "Я ничего не чувствую.")
    $ say_line(jorn, "ration/ch4:2d43101983", "Я тоже.")
    $ say_line(saya, "ration/ch4:5f3c5bbddb", "Нет, ты не понимаешь. Я вообще ничего не чувствую. Даже что жую.")

    $ say_line(None, "ration/ch4:e48132d548", "Она откусывает ещё раз и смотрит в стену. Я считаю, сколько раз прожевать, чтобы это перестало быть едой.")

    $ say_line(None, "ration/ch4:72fcb5ae21", "Посуда вымыта, еда съедена, и оба этих дела ничего не меняют.")

    $ rt_sfx("radio")
    show screen rt_comms(28)

    $ say_line(radio_voice, "ration/ch4:e1e9e60f96", "Двадцать восемь.")
    $ say_line(jorn, "ration/ch4:b049eff388", "Ты там как?")
    $ say_line(radio_voice, "ration/ch4:b4d988df0b", "Как человек в тёмной коробке с хорошим настроением. Тепло, скучно, никто не трогает.")
    $ say_line(jorn, "ration/ch4:d0f6f2371b", "Ты ел?")
    $ say_line(radio_voice, "ration/ch4:efb4b0b16e", "Ел. Галету, как вы. Могу сказать, что она была с сыром, но врать в рацию не буду.")

    hide screen rt_comms
    hide rt tess
    hide rt saya

    scene bg rt bridge
    with dissolve

    $ say_line(None, "ration/ch4:928f78710c", "В рубке темно. Мы погасили всё, кроме пульта и передатчика.")
    $ say_line(None, "ration/ch4:4337570f63", "Передатчик молчит, но он включён: единственное распоряжение Пела, выполненное без спора.")

    $ rt_power -= 30

    $ say_line(None, "ration/ch4:6815c55dc5", "Счётчик показывает двадцать два. Я смотрю на него и не верю, что ещё утром было сто.")
    $ say_line(None, "ration/ch4:74038b7df5", "Заплата держит воздух. Заплата съела батарею. Одно без другого здесь не бывает, и такого пункта нет в бумагах.")

    $ rt_sfx("radio")
    show screen rt_comms(21)

    $ say_line(radio_voice, "ration/ch4:f17c6cc9a9", "Двадцать один.")
    $ say_line(jorn, "ration/ch4:e00e8e2d21", "Двадцать один.")
    $ say_line(radio_voice, "ration/ch4:3d2843c3a4", "Не повторяй за мной. Плохая примета.")
    $ say_line(jorn, "ration/ch4:15e8d73051", "Ты в приметы не веришь.")
    $ say_line(radio_voice, "ration/ch4:c4b5574a66", "Я в них не верил, пока у меня не осталось двадцати одного.")

    $ say_line(jorn, "ration/ch4:b9353a4241", "Ты пробовал запустить привод?")
    $ say_line(radio_voice, "ration/ch4:40c8050d67", "Пробовал. Мышь не любит, когда её будят.")

    $ say_line(None, "ration/ch4:0d628f0d72", "Он говорит это тем же голосом, что в первый день, когда Мышь ещё гудела.")

    $ say_line(jorn, "ration/ch4:7775ce6bfc", "И что?")
    $ say_line(radio_voice, "ration/ch4:fa1eb19f62", "И то. У меня половина Мыши, а половина не заводится. Я ей говорю: вставай, старуха. Она молчит.")
    $ say_line(radio_voice, "ration/ch4:6e0bc44a88", "Первая машина, которая меня наконец послушала.")

    $ say_line(None, "ration/ch4:7a73f27a15", "Он смеётся. Смех в рации звучит как шипение, и я рад ему больше, чем счётчику.")

    $ say_line(tess, "ration/ch4:a01be5b21e", "Спроси, сколько у него света.")

    $ say_line(jorn, "ration/ch4:0716fe83a5", "У тебя есть свет?")
    $ say_line(radio_voice, "ration/ch4:81a575d7ac", "Есть. Пока есть воздух, есть и свет. Я его экономлю, как ты свои слова.")

    $ say_line(radio_voice, "ration/ch4:076a4bbe89", "Я буду считать дальше. Каждые несколько минут, вслух. Не перебивай.")
    $ say_line(jorn, "ration/ch4:1f35a45634", "Зачем?")
    $ say_line(radio_voice, "ration/ch4:8fbdd4814d", "Потому что если я замолчу, вы узнаете всё сразу. А так — по одному числу, и у вас будет время привыкнуть.")

    $ say_line(None, "ration/ch4:ab7b00bb1c", "Рация шипит ещё секунду и замолкает. Я слышу, как Сайя дышит.")

    hide screen rt_comms

    $ say_line(None, "ration/ch4:447fcafab8", "Сайя садится во второе кресло. Оно скрипит громче, чем звучал привод.")

    show rt saya guarded at rt_left
    with dissolve

    $ say_line(saya, "ration/ch4:287fad239f", "Йорн.")
    $ say_line(jorn, "ration/ch4:839178ea80", "Да.")
    $ say_line(saya, "ration/ch4:a9d3d895da", "Ничего. Просто проверяю, что ты на месте.")

    $ say_line(None, "ration/ch4:6bd79a0ce5", "Она не спрашивает про проценты. Сказанное вслух становится правдой, и она это знает.")

    $ rt_sfx("radio")

    $ say_line(None, "ration/ch4:5df6c90244", "В рации щёлкает. Сейчас он назовёт следующее число, и я узнаю, на сколько стало меньше.")

    $ say_line(None, "ration/ch4:2e68d23dd5", "Я сажусь рядом с Сайей и слушаю тишину между его числами.")
    $ say_line(None, "ration/ch4:cc539272bb", "Считать я не умею. Я только записываю.")

    return
