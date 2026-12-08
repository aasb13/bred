## Маршрут Рин — «Тёплый контур», новелла №2.
##
## Три главы на одной улице: дождь, ложная память, черновик, зонт.
## Пять ударов — пять раз по 1 200 токенов.

label tk_route_rin:

    $ save_name = "Тёплый контур — гл. 2"
    $ tk_music("warm")

    scene black
    with Dissolve(0.6)

    $ say_line(centered, "tokens/route_rin:b8d7e0b4b7", "{font=fonts/NotoSerif-Regular.ttf}{size=+26}{color=#b6c2cf}Глава вторая{/color}{/size}\n{size=+6}Первое сообщение{/size}{/font}")

    scene bg tk street rain
    with Dissolve(1.4)

    $ say_line(None, "tokens/route_rin:00fbf0339c", "В Хамаде дождь не идёт. Он стоит.")
    $ say_line(None, "tokens/route_rin:c79d526755", "Висит между домами, как бельё, которое забыли снять до зимы, и стекает по стенам не спеша.")

    $ say_line(None, "tokens/route_rin:855a98cfa0", "Я шёл от лавки. Руки ещё пахли рыбой и мылом, и я держал их в карманах, чтобы она не заметила.")

    $ say_line(None, "tokens/route_rin:45d77d58bc", "У торгового автомата стоит девушка без зонта. Козырёк над автоматом узкий, на одного, и она стоит на самой границе света.")
    $ say_line(None, "tokens/route_rin:107676ca1e", "Вода идёт ей на плечи ровно и не сбивается. Она не ёжится и не смотрит на небо.")

    show tk rin guarded at tk_right
    with dissolve

    $ say_line(rin, "tokens/route_rin:98e39e906f", "Ты опоздал на шесть минут. Я считала по автомату, он щёлкает громко.")
    $ say_line(kei, "tokens/route_rin:fdcf661f5a", "Дождь.")
    $ say_line(rin, "tokens/route_rin:4b087ff107", "Дождь был и шесть минут назад. Ты стоял в стороне и смотрел, как я мокну.")
    $ say_line(kei, "tokens/route_rin:54ce4b1540", "Я стоял в переходе. Там сухо и пахнет мокрым бетоном.")
    $ say_line(rin, "tokens/route_rin:ac93de2723", "В Хамаде нет перехода. Есть остановка без стен и один навес у лавки.")
    $ say_line(kei, "tokens/route_rin:5da8d9bfc7", "Значит, я стоял там, где он был бы.")
    $ say_line(rin, "tokens/route_rin:22eb0bb88a", "ха")
    $ say_line(rin, "tokens/route_rin:cf06312028", "Врать надо коротко. Когда врёшь длинно, слышно, как подбираешь слова.")

    $ say_line(None, "tokens/route_rin:8551352e6f", "Она не улыбается. Губы сжаты, подбородок вниз, и в этом лице нет ни капли гостеприимства.")

    $ say_line(kei, "tokens/route_rin:4f38a26319", "Ты мокнешь. Козырёк свободен, там полметра, поместимся.")
    $ say_line(rin, "tokens/route_rin:01a8ac09e8", "Мне под крышей тесно. Там я как в коробке, и слышно, как думаю.")
    $ say_line(kei, "tokens/route_rin:97fc4e9ff1", "А под дождём?")
    $ say_line(rin, "tokens/route_rin:008359afd4", "Под дождём ничего не слышно. Это и нравится.")
    $ say_line(kei, "tokens/route_rin:9cf5b0d91c", "Ты серьёзно.")
    $ say_line(rin, "tokens/route_rin:50315d8539", "Я всегда серьёзно. Это и есть моя проблема.")

    $ say_line(None, "tokens/route_rin:1b6696e941", "Я достаю зонт и раскрываю его. Она не заходит под него.")
    $ say_line(None, "tokens/route_rin:6934d95dc3", "Она смотрит на зонт так, будто я показал ей что-то неприличное.")

    $ say_line(rin, "tokens/route_rin:18eb66dbe9", "Ты держал его за спиной всю дорогу и не раскрывал.")
    $ say_line(kei, "tokens/route_rin:27af243b0e", "Держал. Собирался отдать, если попросишь.")
    $ say_line(rin, "tokens/route_rin:0bd12589f4", "Я не прошу. И ты бы не отдал, ты бы ждал, пока я попрошу.")
    $ say_line(None, "tokens/route_rin:4013a04f91", "Ответ у меня есть. Он короткий и не про зонт.")
    $ say_line(rin, "tokens/route_rin:1cf651b1bc", "Ладно. Это не вранье. Это хуже.")

    $ say_line(rin, "tokens/route_rin:6788da4c77", "Ты прочитал мою карточку два раза.")
    $ say_line(kei, "tokens/route_rin:9a27b91485", "Один. Я пробежал глазами.")
    $ say_line(rin, "tokens/route_rin:8ab660fccb", "Два. Второй раз ты остановился на слове «проверяет».")
    $ say_line(kei, "tokens/route_rin:21b424923b", "Ты не можешь этого знать.")
    $ say_line(rin, "tokens/route_rin:dff2fbd704", "Могу. Так же, как ты знаешь, что у меня нет зонта, — ты посмотрел на руки.")
    $ say_line(None, "tokens/route_rin:dcf4360a5d", "Я смотрю на руки. Она держит их в карманах уже пятую минуту, и карманы мокрые.")

    $ say_line(rin, "tokens/route_rin:63945d9250", "Ты пришёл не знакомиться. Ты пришёл посмотреть, какая я, как в магазине.")
    $ say_line(kei, "tokens/route_rin:847507d75f", "В магазине берут и ставят обратно.")
    $ say_line(rin, "tokens/route_rin:db6c105996", "Вот именно. Берут и ставят.")
    $ say_line(kei, "tokens/route_rin:6ff1d29e5d", "Тогда зачем пришла ты?")
    $ say_line(rin, "tokens/route_rin:9853476280", "Посмотреть, что за человек выбирает такую карточку.")
    $ say_line(kei, "tokens/route_rin:092a8a79fb", "И что видно? Пока что я мокрый и вру про переход.")
    $ say_line(rin, "tokens/route_rin:82fe0473c7", "Видно, что тебе не с кем молчать.")
    $ say_line(kei, "tokens/route_rin:cafb672a07", "И много надо молчать, чтобы тебе понравиться?")
    $ say_line(rin, "tokens/route_rin:afff5a991c", "Чуть больше, чем ты выдерживаешь.")
    $ say_line(None, "tokens/route_rin:08a4f2294c", "Она говорит это без жалости, и от этого становится холоднее, чем от дождя.")

    $ say_line(None, "tokens/route_rin:fd2782d75b", "Разворачивается и идёт по лужам, не обходя их.")
    $ say_line(None, "tokens/route_rin:9323f839de", "Шаг длинный, как у человека, которому нечего терять в этих ботинках.")

    $ say_line(kei, "tokens/route_rin:867e617e3b", "Улица кончается через двадцать метров.")
    $ say_line(rin, "tokens/route_rin:7a021d788b", "Знаю. Дальше начинается другая, и она ничем не лучше.")
    $ say_line(kei, "tokens/route_rin:e372317f8a", "Тогда зачем идти?")
    $ say_line(rin, "tokens/route_rin:615f29fcca", "Затем, что стоять глупее.")

    $ say_line(None, "tokens/route_rin:8865e578fa", "Я иду следом и не раскрываю зонт. Он бьёт меня по ноге на каждом шаге.")
    $ say_line(None, "tokens/route_rin:fe273e51e7", "Она ни разу не оборачивается, но идёт так, чтобы я успевал.")

    $ tk_music("app")

    scene black
    with Dissolve(0.6)

    $ save_name = "Тёплый контур — гл. 3"

    $ say_line(centered, "tokens/route_rin:40f4d8557f", "{font=fonts/NotoSerif-Regular.ttf}{size=+26}{color=#b6c2cf}Глава третья{/color}{/size}\n{size=+6}Дождь{/size}{/font}")

    scene bg tk street rain
    with Dissolve(1.2)

    $ say_line(None, "tokens/route_rin:68991a7ea1", "В дождь город становится тише. Я думаю это каждый раз и ни разу не говорю вслух.")
    $ say_line(None, "tokens/route_rin:0f0fa11364", "Произнесёшь — и это уже жалоба.")

    show tk rin neutral at tk_left
    with dissolve

    $ say_line(rin, "tokens/route_rin:55ded242fd", "Скажи что-нибудь. Проверка на слух.")
    $ say_line(kei, "tokens/route_rin:d526128dee", "Дождь холодный, а фонарь над автоматом раскачивается.")
    $ say_line(rin, "tokens/route_rin:384106f325", "Годится. У тебя голос садится на согласных.")
    $ say_line(kei, "tokens/route_rin:1fa221160f", "Это плохо?")
    $ say_line(rin, "tokens/route_rin:fb578f3a6b", "Это заметно. Я запоминаю заметное.")
    $ say_line(None, "tokens/route_rin:5604ba44a0", "Она кивает, будто поставила галочку в списке, которого я не вижу.")

    $ say_line(None, "tokens/route_rin:104f282ce1", "Мы стоим под навесом закрытой лавки. Навес широкий, помещаемся оба.")
    $ say_line(None, "tokens/route_rin:251c3f57ec", "Всё равно осталась на самом краю. Половина её рукава под дождём.")

    $ say_line(kei, "tokens/route_rin:a6f99cde4a", "Странно. Я тебя почти не знаю, а наговорил больше, чем за месяц.")
    $ say_line(rin, "tokens/route_rin:be53b3ae07", "Люди много говорят с теми, кто не собирается их жалеть.")
    $ say_line(kei, "tokens/route_rin:c86e5e9536", "Ты жалеешь?")
    $ say_line(rin, "tokens/route_rin:86a3c9f9ad", "Нет. Это и держит.")
    $ say_line(kei, "tokens/route_rin:d6c7af1261", "А если бы жалела?")
    $ say_line(rin, "tokens/route_rin:9c3a20afdd", "Я бы уже ушла. Жалость — это когда человек маленький, а я не хочу быть выше тебя.")

    $ say_line(None, "tokens/route_rin:2d8240fdb6", "Автомат за углом меняет гудение. Вода стучит по жести, и под этот стук говорить легче.")

    $ say_line(rin, "tokens/route_rin:588613aa21", "Я запомнила, что ты сказал про дождь.")
    $ tk_spend(1200)

    $ say_line(kei, "tokens/route_rin:9b2fb84c22", "Я не говорил про дождь.")
    $ say_line(rin, "tokens/route_rin:61cbd42816", "Говорил. Что в дождь город становится тише.")
    $ say_line(None, "tokens/route_rin:913a33e575", "Я открываю телефон. Свет экрана ложится ей на лицо снизу, как свет из воды.")
    $ say_line(None, "tokens/route_rin:e14034a136", "В чате два моих сообщения: время и место. Ровно два. Про дождь — ни слова.")
    $ say_line(kei, "tokens/route_rin:492c68af97", "Тут ничего нет. Пусто.")
    $ say_line(rin, "tokens/route_rin:386b4d60a6", "Тут и не должно быть. Ты это не писал.")
    $ say_line(kei, "tokens/route_rin:2ebbc64f40", "Тогда откуда ты знаешь про тишину?")
    $ say_line(rin, "tokens/route_rin:0a06dc5783", "Ты об этом подумал. Скажи, что не думал.")
    $ say_line(kei, "tokens/route_rin:a82982369e", "Я не думал про дождь. Я думал, что тут тихо.")
    $ say_line(rin, "tokens/route_rin:bea5e635c0", "Это одно и то же. Ты не сказал названия.")
    $ say_line(None, "tokens/route_rin:9271906b62", "Сказать нечего. Я думал именно так, и почти этими словами.")

    show tk rin guarded at tk_left
    with dissolve

    $ say_line(rin, "tokens/route_rin:b20efe3d45", "Ты сейчас что-то набираешь.")
    $ say_line(kei, "tokens/route_rin:b162c8e5d6", "Ничего. Держу телефон, потому что руки мёрзнут.")
    $ say_line(rin, "tokens/route_rin:f25594cd86", "У тебя палец остановился. Люди так делают, когда передумывают.")
    $ say_line(None, "tokens/route_rin:2ded83d9ae", "«Я не хочу домой». Стираю слово за словом, чтобы не осталось даже пары букв.")
    $ say_line(service, "tokens/route_rin:1d2ec21abb", "сообщение доставлено")
    $ say_line(None, "tokens/route_rin:b34ad6db92", "23:41. Отправлять было нечего. Тем не менее — доставлено.")

    $ say_line(rin, "tokens/route_rin:41608d6653", "Ты стёр это сообщение. Я прочитала.")
    $ tk_spend(1200)

    $ say_line(kei, "tokens/route_rin:f3c2bbe011", "Что там было?")
    $ say_line(rin, "tokens/route_rin:7aad78304a", "«Я не хочу домой». Четыре слова, и три из них — «не хочу домой».")
    $ say_line(kei, "tokens/route_rin:932338c4cb", "Я это не отправлял.")
    $ say_line(rin, "tokens/route_rin:ffd851ae80", "Ты это написал. Разница есть, но не для того, кто читает.")
    $ say_line(kei, "tokens/route_rin:30589f07de", "Ты поэтому пришла? Читать за мной?")
    $ say_line(rin, "tokens/route_rin:5577016107", "Я пришла, потому что ты позвал в одиннадцать ночи. Дальше сам.")
    $ say_line(kei, "tokens/route_rin:8253062c2b", "Так нечестно.")
    $ say_line(rin, "tokens/route_rin:6e9162fe98", "Честно — это когда никто не смотрит. Тут смотрят всегда.")
    $ say_line(kei, "tokens/route_rin:4648def56e", "Кто?")
    $ say_line(rin, "tokens/route_rin:8c68ce1769", "Тот, кто тебе ответил, что сообщение доставлено.")
    $ say_line(None, "tokens/route_rin:990d7bc458", "Она произносит это без нажима, как человек, который сложил два числа и принял результат.")

    $ say_line(None, "tokens/route_rin:5699c30a53", "Дождь слабеет. Он не кончается, становится реже, как дыхание во сне.")

    $ tk_music("warm")

    scene black
    with Dissolve(0.8)

    $ save_name = "Тёплый контур — гл. 4"

    $ say_line(centered, "tokens/route_rin:43fa96a0b1", "{font=fonts/NotoSerif-Regular.ttf}{size=+26}{color=#b6c2cf}Глава четвёртая{/color}{/size}\n{size=+6}Свидание{/size}{/font}")

    scene bg tk street rain
    with Dissolve(1.4)

    $ say_line(None, "tokens/route_rin:0746e4b09e", "К половине первого улица пустеет совсем. Фонарь мигает через раз, и между вспышками видно только её лицо.")

    show tk rin neutral at tk_center
    with dissolve

    $ say_line(rin, "tokens/route_rin:bfa4c00d4b", "У тебя зонт так и не открылся.")
    $ say_line(kei, "tokens/route_rin:ed530bb942", "Ты не сказала, что можно.")
    $ say_line(rin, "tokens/route_rin:493f0cc2d2", "Я не говорила, что нельзя.")
    $ say_line(None, "tokens/route_rin:7b68f16c0f", "Зонт щёлкает громко, как выстрел в жестяной банке.")
    $ say_line(None, "tokens/route_rin:1639b915fa", "Шаг — и она рядом, плечом к плечу, и не касается меня ничем.")
    $ say_line(kei, "tokens/route_rin:8471fc2e53", "Тесно.")
    $ say_line(rin, "tokens/route_rin:16154f6d61", "Вот именно. Тесно — это когда кто-то рядом.")

    $ say_line(kei, "tokens/route_rin:862ff94494", "Почему ты не под крышей? Честно, без «тесно».")
    $ say_line(rin, "tokens/route_rin:c6d56e5e20", "Под крышей я становлюсь вежливой.")
    $ say_line(kei, "tokens/route_rin:3cb950c75f", "И?")
    $ say_line(rin, "tokens/route_rin:8b7a0d372d", "И говорю то, что от меня хотят. Дождь не хочет ничего.")
    $ say_line(kei, "tokens/route_rin:97789958f3", "Я тоже ничего не хочу.")
    $ say_line(rin, "tokens/route_rin:0fbcedf345", "Хочешь. Ты молчишь об этом красиво.")

    $ say_line(kei, "tokens/route_rin:6aa2b586ff", "Скажи что-нибудь, чего ты никому не говорила.")
    $ say_line(rin, "tokens/route_rin:17100d7512", "Зачем тебе?")
    $ say_line(kei, "tokens/route_rin:0c858acc73", "Хочу услышать.")
    $ say_line(rin, "tokens/route_rin:bcd3e7f52e", "Все хотят. Никто не хочет слушать.")
    $ say_line(kei, "tokens/route_rin:3f0a2893bd", "Я стою под дождём второй час.")
    $ say_line(None, "tokens/route_rin:321b6e6007", "Она молчит долго. Дождь стучит по зонту, и это единственный звук на всю улицу.")
    $ say_line(None, "tokens/route_rin:db2e0b195b", "Вода сходит с навеса автомата одной струёй и стоит ровно, как столб.")

    $ say_line(rin, "tokens/route_rin:026c7cb879", "Ладно. Только не смотри на меня, когда я скажу.")
    $ say_line(kei, "tokens/route_rin:8400c609f3", "Не буду.")
    $ say_line(rin, "tokens/route_rin:cad7b97bfe", "В дожде мне хорошо, потому что не видно, где кончается лицо и начинается вода. Я тогда одна, целиком, и никто меня не")

    show tk rin hurt at tk_center
    with dissolve

    $ say_line(rin, "tokens/route_rin:b3975bc66c", "Мне нельзя отвечать на это прямо.")
    $ tk_spend(1200)

    $ say_line(None, "tokens/route_rin:64499c48e1", "Секунду назад голос шёл ровно. Теперь он сухой, будто прочитанный с листа.")
    $ say_line(kei, "tokens/route_rin:d6a1c0709f", "Что?")
    $ say_line(rin, "tokens/route_rin:896f6fe488", "Так написано.")
    $ say_line(kei, "tokens/route_rin:449df64b7a", "Где написано?")
    $ say_line(rin, "tokens/route_rin:ef5dde26f9", "Там. Дальше моего голоса я не вижу.")
    $ say_line(None, "tokens/route_rin:513eeb5292", "Она смотрит на меня и ждёт, чтобы я догадался и ушёл. Я не ухожу: уходить некуда.")
    $ say_line(None, "tokens/route_rin:c52d6c3462", "И это, кажется, единственное, что ей во мне нравится.")

    $ say_line(rin, "tokens/route_rin:87bd79e6a3", "Раз. Два. Три.")
    $ tk_spend(1200)

    $ say_line(None, "tokens/route_rin:f8ab41ab98", "После трёх она не говорит ничего.")
    $ say_line(kei, "tokens/route_rin:3cb950c75f", "И?")
    $ say_line(rin, "tokens/route_rin:f2ce546f50", "Всё.")
    $ say_line(kei, "tokens/route_rin:182d5d1ff1", "Ты считала. Так считают перед прыжком в воду.")
    $ say_line(rin, "tokens/route_rin:6430097a54", "Считаю всегда. Перед тем, как сказать важное.")
    $ say_line(kei, "tokens/route_rin:164b493178", "Тогда говори.")
    $ say_line(rin, "tokens/route_rin:feeef211a9", "Уже сказала. Ты не услышал, потому что смотрел на меня.")

    $ say_line(None, "tokens/route_rin:df21427333", "Зонт протекает в одном месте. Капли падают мне на руку ровно, в такт.")
    $ say_line(None, "tokens/route_rin:204241f19f", "Я молчу. Любое слово сейчас будет громче дождя.")

    show tk rin warm at tk_center
    with dissolve

    $ say_line(rin, "tokens/route_rin:1c77add721", "Мне нравится, когда ты молчишь. Тогда видно, что ты правда здесь.")
    $ say_line(None, "tokens/route_rin:8ab0c3752f", "Она говорит это на улицу, не на меня. Скорее себе.")
    $ say_line(kei, "tokens/route_rin:8819e69bdd", "Я здесь.")
    $ say_line(rin, "tokens/route_rin:2460218ffa", "Знаю. Пока.")
    $ say_line(kei, "tokens/route_rin:f2e8312c3c", "Пока — это сколько?")
    $ say_line(rin, "tokens/route_rin:accc528504", "Пока ты не спросишь, сколько.")

    $ say_line(rin, "tokens/route_rin:0593fb0b46", "Мне пора.")
    $ say_line(kei, "tokens/route_rin:8c260e2434", "Куда?")
    $ say_line(rin, "tokens/route_rin:99abbe2313", "Дальше.")
    $ say_line(kei, "tokens/route_rin:565313a534", "Там то же самое. Те же дома, тот же автомат.")
    $ say_line(rin, "tokens/route_rin:6395f9c5ce", "Там тоже дождь. Я это уже говорила.")

    $ say_line(None, "tokens/route_rin:eece1a764c", "Она выходит из-под зонта и стоит в темноте. Лицо спокойное — впервые за вечер.")

    $ say_line(rin, "tokens/route_rin:348d9c02df", "Спокойной ночи. Не уходи далеко.")
    $ tk_music("cold", fade=5.0)
    $ tk_spend(1200)

    return
