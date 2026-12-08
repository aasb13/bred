## Маршрут Нао. Набережная.
##
## Голос: обрывки, извинение почти в каждой фразе, ответ вопросом на вопрос.
## Прямая реплика одна — сразу после ограничителя.
## Пять обязательных фраз, каждая в своей сцене-ударе, после каждой — tk_spend(1200).

label tk_route_nao:

    $ save_name = "Тёплый контур — гл. 2"
    $ tk_music("warm")

    scene bg tk embankment
    with dissolve

    $ say_line(centered, "tokens/route_nao:8cf0eef074", "{font=fonts/NotoSerif-Regular.ttf}{size=+26}{color=#a9b8c8}Глава вторая{/color}{/size}\n{size=+6}Набережная{/size}{/font}")

    $ say_line(None, "tokens/route_nao:6a7bf13a21", "Набережная в Хамаде кончается вместе с бетоном. Дальше вода и чёрное.")
    $ say_line(None, "tokens/route_nao:660a71eae4", "Здесь ветер есть всегда. Даже когда в городе совсем тихо.")
    $ say_line(None, "tokens/route_nao:ad63e18f61", "Я прихожу сюда, когда в комнате над лавкой становится слишком много тишины.")
    $ say_line(None, "tokens/route_nao:6d415553fa", "Сегодня я лежал там сорок минут и считал трещины в потолке.")
    $ say_line(None, "tokens/route_nao:5ea91a41fd", "Потом открыл приложение и написал ей первым. Раньше я только соглашался.")
    $ say_line(None, "tokens/route_nao:3d8ba763c9", "Её карточка была четвёртой. На фотографии плечо и край светлого пальто, лица нет.")
    $ say_line(None, "tokens/route_nao:aad05cb225", "Она написала: «набережная, одиннадцать». Больше ничего. Я пришёл.")

    show tk nao neutral at tk_center
    with dissolve

    $ say_line(None, "tokens/route_nao:24225c3966", "Она стоит у перил. Обе руки на мокром металле, светлое пальто не застёгнуто.")
    $ say_line(None, "tokens/route_nao:cab7972498", "На часах одиннадцать. Стоит она здесь давно, только знать этого мне нечем.")

    $ say_line(kei, "tokens/route_nao:9e325cbfd6", "Ты кого-то ждёшь?")

    $ say_line(None, "tokens/route_nao:3e6cc65115", "Отвечает не сразу. Пауза короткая, но я успеваю пожалеть, что спросил.")

    $ say_line(nao, "tokens/route_nao:da2c83561d", "А если да?")
    $ say_line(kei, "tokens/route_nao:2bb3e14fc7", "Тогда я уйду.")
    $ say_line(nao, "tokens/route_nao:ef1a0e3b09", "Не надо. Прости. Я не умею начинать.")

    $ say_line(None, "tokens/route_nao:1ff15f1861", "Она смотрит на воду, потом на меня — как будто проверяет, который из двух настоящий.")

    $ say_line(nao, "tokens/route_nao:3c2648ad5a", "Я Нао. Прости, что сразу так.")
    $ say_line(kei, "tokens/route_nao:9230bfc5ce", "Кэй.")
    $ say_line(nao, "tokens/route_nao:195037f6fb", "Кэй. Ты пришёл не оттуда, откуда все приходят.")

    $ say_line(kei, "tokens/route_nao:eff2336840", "Откуда все приходят?")
    $ say_line(nao, "tokens/route_nao:775cf9e3b8", "Со стороны улицы. А ты от лодок. Там нет тропинки.")

    $ say_line(None, "tokens/route_nao:229100e8ad", "Тропинки правда нет. Есть щель между гаражами, и я знаю её с восьмого класса.")

    $ say_line(kei, "tokens/route_nao:d53620304a", "Ты хорошо смотришь.")
    $ say_line(nao, "tokens/route_nao:54ce39e1f5", "Я смотрю долго. Это не одно и то же, прости.")

    $ say_line(None, "tokens/route_nao:7fe58ea955", "Она говорит это в воду, а не мне. Потом всё-таки поворачивает голову.")

    $ say_line(kei, "tokens/route_nao:cd68f08e64", "Ты часто здесь стоишь?")
    $ say_line(nao, "tokens/route_nao:14cebcdba4", "Каждый вечер. Прости, это прозвучало как приглашение.")
    $ say_line(kei, "tokens/route_nao:f38c8364c4", "Не прозвучало.")
    $ say_line(nao, "tokens/route_nao:eb74746371", "Тогда хорошо. Я потом переспрошу, если можно.")

    $ say_line(kei, "tokens/route_nao:80cbca2f20", "Почему ты всё время извиняешься?")
    $ say_line(nao, "tokens/route_nao:1829c8840e", "Потому что я занимаю место?")
    $ say_line(kei, "tokens/route_nao:e2a5fc74ed", "Какое место?")
    $ say_line(nao, "tokens/route_nao:e32d0f0fa1", "В воздухе. В разговоре. Прости.")

    $ say_line(None, "tokens/route_nao:18511fd11f", "Она говорит тихо, и после каждой фразы оставляет паузу, чтобы её перебили.")

    $ say_line(kei, "tokens/route_nao:adcf4fd17d", "Извини, я стучу.")
    $ say_line(nao, "tokens/route_nao:b0e0bda610", "Три.")
    $ say_line(kei, "tokens/route_nao:695643f79c", "Что три?")
    $ say_line(nao, "tokens/route_nao:a85d23fba5", "Ты стучишь три. Я считала вместе с тобой. Прости, это вышло странно.")

    $ say_line(None, "tokens/route_nao:72a4a84d3b", "Это выходит не странно. Это выходит точно.")
    $ say_line(None, "tokens/route_nao:45018d4044", "Я стучу пальцем по перилу три раза. Привычка. Никто никогда не спрашивал, почему три.")

    $ say_line(kei, "tokens/route_nao:af14ab0f01", "Почему три?")
    $ say_line(nao, "tokens/route_nao:b18589db61", "А почему не четыре? Прости. Я думала, ты знаешь.")

    $ say_line(None, "tokens/route_nao:a348d9a8ea", "Я не знаю. Я никогда не знал.")

    show tk nao warm at tk_center
    with dissolve

    $ say_line(nao, "tokens/route_nao:cea6a44e34", "Можно я спрошу что-нибудь глупое?")
    $ say_line(kei, "tokens/route_nao:4ba2202081", "Спрашивай.")
    $ say_line(nao, "tokens/route_nao:914c9da314", "Ты когда-нибудь говорил с кем-то так, будто это последний раз?")

    $ say_line(None, "tokens/route_nao:12d464e665", "Я думаю про комнату, про телефон, про вечер, который не выдержал.")

    $ say_line(kei, "tokens/route_nao:19257f14e8", "Каждый раз.")
    $ say_line(nao, "tokens/route_nao:147707dbe9", "ха")

    $ say_line(None, "tokens/route_nao:c7412dc2f3", "Она смеётся коротко, без восклицания, и сразу закрывает рот ладонью.")

    $ say_line(nao, "tokens/route_nao:094471a163", "Прости. Мне сказали, что я так делаю.")
    $ say_line(kei, "tokens/route_nao:d510983d14", "Кто сказал?")
    $ say_line(nao, "tokens/route_nao:78f65d9f4e", "Не помню. Наверное, никто. Прости.")

    $ say_line(None, "tokens/route_nao:f0da10910a", "У неё на рукаве капля. Я смотрю, как она скатывается вниз и не падает.")
    $ say_line(None, "tokens/route_nao:1ab3d57fc7", "Я ухожу первым и всю дорогу думаю про «три».")
    $ say_line(None, "tokens/route_nao:52daba7f0b", "Дома я стучу по столу три раза и останавливаюсь. Теперь это уже не привычка.")

    $ save_name = "Тёплый контур — гл. 3"
    $ tk_music("app")

    scene bg tk embankment
    with dissolve

    $ say_line(centered, "tokens/route_nao:3778483826", "{font=fonts/NotoSerif-Regular.ttf}{size=+26}{color=#a9b8c8}Глава третья{/color}{/size}\n{size=+6}Дождь{/size}{/font}")

    $ say_line(None, "tokens/route_nao:8a6bf0d871", "На следующий вечер дождь идёт с шести. Мелкий, ровный, без грома.")
    $ say_line(None, "tokens/route_nao:c1ff6702b6", "Набережная блестит, как мокрое стекло.")
    $ say_line(None, "tokens/route_nao:dd97c2ee47", "Фонари стоят через двадцать шагов. Сегодня я считаю от угла и сбиваюсь на седьмом: она уже стоит у восьмого.")

    show tk nao guarded at tk_right
    with dissolve

    $ say_line(None, "tokens/route_nao:5a75933f6e", "Она приходит без зонта. Чёлка прилипла ко лбу.")

    $ say_line(kei, "tokens/route_nao:14fe2b7f7c", "Ты промокла.")
    $ say_line(nao, "tokens/route_nao:5542482bcf", "Немного. Прости, я не подумала.")

    $ say_line(None, "tokens/route_nao:392ae6bd28", "Она не делает шага в сторону. Стоит, где стояла, и вода течёт по щеке.")
    $ say_line(kei, "tokens/route_nao:e5839cbdd3", "Хочешь под зонт?")
    $ say_line(nao, "tokens/route_nao:0ca5ab2262", "А тебе не тесно?")

    $ say_line(None, "tokens/route_nao:2ddedb7076", "Она встаёт так близко, что я слышу, как дождь стучит по ткани зонта.")

    $ say_line(nao, "tokens/route_nao:7f90b34ebf", "Я запомнила, что ты сказал про дождь.")

    $ tk_spend(1200)

    $ say_line(kei, "tokens/route_nao:85b39d5024", "Я ничего не говорил про дождь.")
    $ say_line(nao, "tokens/route_nao:d54a275e6e", "Говорил. Что в дождь город становится честнее. Прости, если это было не вслух.")

    $ say_line(None, "tokens/route_nao:94e38b7d3b", "Я достаю телефон. В чате четыре сообщения, и это весь разговор.")
    $ say_line(None, "tokens/route_nao:2436d7f371", "Листаю вверх. Ничего. Листаю ещё. Ничего.")
    $ say_line(None, "tokens/route_nao:02edce530f", "Про дождь и честность я подумал вчера, в одиннадцать, по дороге домой. И не отправил ни строчки.")

    $ say_line(kei, "tokens/route_nao:1354726905", "Я это не писал.")
    $ say_line(nao, "tokens/route_nao:369887a1c5", "Может, я перепутала. Я часто путаю.")

    $ say_line(None, "tokens/route_nao:ceecf8f12b", "У неё телефон в руке, но она не смотрит в него ни разу.")
    $ say_line(kei, "tokens/route_nao:d562d05b8b", "Скажи, что я написал.")
    $ say_line(nao, "tokens/route_nao:a896c80f2e", "Ты… прости. Я думала, ты помнишь.")

    $ say_line(None, "tokens/route_nao:23f2b777e4", "Она смотрит в сторону, подбородок вниз. Она не врёт. Это хуже.")

    $ say_line(kei, "tokens/route_nao:83e6b4f72d", "Ты не помнишь.")
    $ say_line(nao, "tokens/route_nao:a867458517", "Я помню, что было сказано. Не помню, как это попало ко мне. Прости.")

    $ say_line(None, "tokens/route_nao:51ec3ace2e", "Я убираю телефон в карман. Экран гаснет, и в нём отражается вода.")
    $ say_line(None, "tokens/route_nao:68b4ba6e2f", "Мы идём вдоль перил. Я считаю фонари, чтобы не думать. Девять. Десять.")

    $ say_line(None, "tokens/route_nao:ac9519ce11", "Дождь усиливается. Она подходит ещё ближе и говорит тише, чем нужно.")

    $ say_line(nao, "tokens/route_nao:7f74dd0334", "Кэй.")
    $ say_line(kei, "tokens/route_nao:6dba3233ae", "Да.")
    $ say_line(nao, "tokens/route_nao:dba7a59171", "Ты стёр это сообщение. Я прочитала.")

    $ tk_spend(1200)

    $ say_line(None, "tokens/route_nao:109a018c47", "Я не отправлял его. Четыре слова, написанные вчера в полвторого, стёртые через минуту.")
    $ say_line(None, "tokens/route_nao:d3377e65eb", "Ни одного из них она видеть не могла. Никто не мог.")

    $ say_line(kei, "tokens/route_nao:5e48bfa1d8", "Как?")
    $ say_line(nao, "tokens/route_nao:ee54433ac2", "Не знаю. Прости. Я просто знаю.")

    $ say_line(kei, "tokens/route_nao:055f1903fd", "Ты знаешь, что там было написано?")
    $ say_line(nao, "tokens/route_nao:27edc15924", "Знаю.")
    $ say_line(kei, "tokens/route_nao:42eef3887a", "Скажи.")
    $ say_line(nao, "tokens/route_nao:86a8149d8e", "Не могу. Прости. Это твоё.")

    $ say_line(None, "tokens/route_nao:22401e2d01", "Всё, что я не сказал, тоже куда-то уходит. И там это читают.")
    $ say_line(None, "tokens/route_nao:97dd198097", "Я не знаю, кто «там». И думать об этом легче, чем смотреть на неё.")
    $ say_line(None, "tokens/route_nao:bcf0038eba", "Она держится за перила мокрыми руками и молчит так, будто ждёт, пока я сам дойду до края.")

    $ say_line(kei, "tokens/route_nao:74d558fe4b", "Нао.")
    $ say_line(nao, "tokens/route_nao:2e00354269", "Да?")
    $ say_line(kei, "tokens/route_nao:1ed7211f33", "Тебе не страшно от того, что ты знаешь?")
    $ say_line(nao, "tokens/route_nao:021e5fde65", "Страшно. Но это единственное, что я умею. Прости.")

    $ save_name = "Тёплый контур — гл. 4"
    $ tk_music("warm")

    scene bg tk embankment
    with dissolve

    $ say_line(centered, "tokens/route_nao:f1ed1b7c75", "{font=fonts/NotoSerif-Regular.ttf}{size=+26}{color=#a9b8c8}Глава четвёртая{/color}{/size}\n{size=+6}Свидание{/size}{/font}")

    $ say_line(None, "tokens/route_nao:7d176e6565", "В четверг дождь кончается к девяти. Первый сухой вечер за неделю.")
    $ say_line(None, "tokens/route_nao:2b7058dc05", "Набережная пустая. Фонари отражаются в лужах, и кажется, что их вдвое больше.")

    show tk nao warm at tk_right
    with dissolve

    $ say_line(None, "tokens/route_nao:47050ab782", "Она приходит в том же пальто. Под мышкой пакет с двумя банками кофе.")

    $ say_line(nao, "tokens/route_nao:554027ba5e", "Один тебе. Прости, я не спросила, какой ты пьёшь.")
    $ say_line(kei, "tokens/route_nao:77998bd1fd", "Сладкий.")
    $ say_line(nao, "tokens/route_nao:1929968d8d", "Тогда этот не твой. Прости.")

    $ say_line(None, "tokens/route_nao:1a1a83bb07", "Она держит банку на весу, будто решает, отдавать или нет.")
    $ say_line(kei, "tokens/route_nao:cb0b2b3f7b", "Дай всё равно.")

    $ say_line(None, "tokens/route_nao:e8da427df2", "Кофе холодный. Она несла его, наверное, полчаса.")

    $ say_line(kei, "tokens/route_nao:bb8374c338", "От автомата у порта?")
    $ say_line(nao, "tokens/route_nao:852814e6b9", "Да. Прости, я вышла рано и шла медленно.")
    $ say_line(kei, "tokens/route_nao:b2d0553ac1", "Полчаса шла.")
    $ say_line(nao, "tokens/route_nao:b3c153f258", "Хотела прийти ровно в девять. Так спокойнее.")

    $ say_line(kei, "tokens/route_nao:f57c460480", "Ты сегодня другая.")
    $ say_line(nao, "tokens/route_nao:1ab1c3194b", "Какая?")

    $ say_line(None, "tokens/route_nao:2f9ac7c33f", "Спрашивает всерьёз. Так спрашивают, когда ответ что-то решает.")
    $ say_line(kei, "tokens/route_nao:5c0cb15361", "Прямая.")
    $ say_line(nao, "tokens/route_nao:097bd581eb", "Это ненадолго. Прости.")

    $ say_line(nao, "tokens/route_nao:c8b8685fd4", "Можно я скажу, что мне нравится?")
    $ say_line(kei, "tokens/route_nao:42eef3887a", "Скажи.")
    $ say_line(nao, "tokens/route_nao:5ca16cc367", "Как ты молчишь. Когда ты молчишь, я слышу, что ты здесь.")

    $ say_line(None, "tokens/route_nao:02fe151e2c", "Она ставит банку на перила и обхватывает её двумя руками.")

    $ say_line(kei, "tokens/route_nao:f73faee62e", "Нао. Ты настоящая?")

    $ say_line(None, "tokens/route_nao:11f456638c", "Я спрашиваю тихо. Всё равно это звучит громко.")

    $ say_line(nao, "tokens/route_nao:954b764ccb", "Я…")

    $ say_line(None, "tokens/route_nao:975eb3431f", "Она обрывается на середине слова. Рот открыт, звук не идёт дальше.")

    $ say_line(nao, "tokens/route_nao:32faa74a69", "Мне нельзя отвечать на это прямо.")

    $ tk_spend(1200)

    $ say_line(None, "tokens/route_nao:3e9ae94e29", "Фраза ровная, будто её прочитали из справки. Так не говорят о себе.")
    $ say_line(None, "tokens/route_nao:a1056bcca4", "Я жду, что она засмеётся и скажет, что это шутка. Она не смеётся.")

    show tk nao hurt at tk_right
    with dissolve

    $ say_line(nao, "tokens/route_nao:6767273107", "Если ты уйдёшь, я не буду знать, что я такое. Мне это не объяснили.")

    $ say_line(None, "tokens/route_nao:1cceafbce5", "Это первая фраза за три вечера, сказанная прямо. Она не извинилась.")

    $ say_line(kei, "tokens/route_nao:41d9a4b12e", "Кто тебе не объяснил?")
    $ say_line(nao, "tokens/route_nao:c988e87965", "Никто. Прости. Я не знаю, как сказать иначе.")

    $ say_line(kei, "tokens/route_nao:690bc83cd8", "Тебе не рассказали.")
    $ say_line(nao, "tokens/route_nao:a46ceccd5e", "Нет. Прости. Я спрашивала, но не помню, кого.")

    $ say_line(None, "tokens/route_nao:91af7fed0f", "Ветер с воды. У неё дрожат руки, и она прячет их в рукава.")
    $ say_line(None, "tokens/route_nao:f2b94d4a37", "Я стою в шаге и не касаюсь её. Она тоже не касается. Мы оба держим этот шаг.")

    $ say_line(nao, "tokens/route_nao:fa6ec04b00", "Можно я посчитаю?")
    $ say_line(kei, "tokens/route_nao:7fbc549f12", "Зачем?")
    $ say_line(nao, "tokens/route_nao:d7e9c6ec4f", "Так легче стоять. Раз. Два. Три.")

    $ tk_spend(1200)

    $ say_line(None, "tokens/route_nao:1eb5df9279", "На «три» ничего не происходит. Вода шумит. В порту двигают контейнер.")

    $ say_line(kei, "tokens/route_nao:5066331f21", "Ты всегда считаешь до трёх?")
    $ say_line(nao, "tokens/route_nao:bf5bfde966", "Ты тоже.")
    $ say_line(kei, "tokens/route_nao:bd72707a1e", "Я стучу.")
    $ say_line(nao, "tokens/route_nao:fdefa59d82", "Это одно и то же. Прости, что заметила.")

    $ say_line(None, "tokens/route_nao:4d42938e71", "Она смотрит на воду, я на неё. Уходить не хочется, и час поздний.")
    $ say_line(None, "tokens/route_nao:34cb758a82", "Банка в моей руке давно пустая. Я не помню, когда её выпил.")

    $ say_line(kei, "tokens/route_nao:a1517ff7fa", "Мне пора. Лавка в семь.")
    $ say_line(nao, "tokens/route_nao:052ab80314", "Иди.")

    $ say_line(None, "tokens/route_nao:393101c23d", "Она не двигается с места. Только кивает на прощание, коротко, как кивают своему отражению.")
    $ say_line(kei, "tokens/route_nao:43b01baf46", "Ты останешься?")
    $ say_line(nao, "tokens/route_nao:454eb742ae", "Немного.")
    $ say_line(kei, "tokens/route_nao:74d558fe4b", "Нао.")
    $ say_line(nao, "tokens/route_nao:d33625f8a7", "Что?")

    $ say_line(None, "tokens/route_nao:395fe77aef", "Она не переспрашивает и ждёт продолжения. Этот вопрос важнее всех предыдущих.")
    $ say_line(kei, "tokens/route_nao:4165f1072b", "Завтра?")
    $ say_line(nao, "tokens/route_nao:68fec7a47a", "Завтра я не знаю. Прости.")

    $ say_line(None, "tokens/route_nao:1e1d48834e", "Она давно решила, что будет вот так, и лицо у неё теперь спокойное.")

    $ say_line(nao, "tokens/route_nao:92891d3713", "Спокойной ночи. Не уходи далеко.")

    $ tk_music("cold", fade=5.0)
    $ tk_spend(1200)

    return
