## Пролог. Кадр из финала, чтобы вечер сразу шёл под уклон.
##
## Здесь только голос Рена и одно время: шесть ноль пять. Дальше — по порядку.

label fw_prologue:

    $ save_name = "Ночь фейерверков — пролог"
    $ fw_music("night", fade=4.0)

    scene black
    with Dissolve(1.5)

    $ say_line(None, "fireworks/prologue:3b1a084c3b", "В шесть ноль пять утра от порта Хамады отходит катер.")
    $ say_line(None, "fireworks/prologue:09e6b3bf50", "Я знал это ещё вчера — стоял на платформе и читал объявление под стеклом. Запоминаю всё, что вижу, и до сих пор это мне ни разу не помогало.")
    $ say_line(None, "fireworks/prologue:73a50e3287", "В тот вечер помогло.")
    $ say_line(None, "fireworks/prologue:190f34dd76", "До шести ноль-ноль оставалось восемь часов двадцать минут. В эти восемь часов уместился весь город.")

    scene bg fw fireworks sky
    with Dissolve(2.0)

    $ say_line(None, "fireworks/prologue:1e6401fcec", "Начну с салюта.")
    $ say_line(None, "fireworks/prologue:65454fcd9c", "Он был красивый. Это важно: последнее, что в тот вечер было красивым.")

    scene black
    with Dissolve(1.0)

    return
