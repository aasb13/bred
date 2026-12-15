## Точка входа и диспетчер серии.
##
## Главное меню — это машина (hub_screens.rpy). Нажатие на ночь запускает
## label start: машина в первый раз представляется, дальше сразу идёт история.
## Каждая ночь — это label story_<slug> плюс папка ассетов; возврат из меню —
## это machine_eject, потому что машине нужно, чтобы ты вошёл заново.

label start:

    call machine_boot

    if (persistent.machine_runs or 0) > 1 and not (persistent.machine_boat or persistent.machine_shore):
        call machine_interject("again")

    call story_fireworks

    call machine_eject()

    return

    return


## Вторая новелла: «Тёплый контур». Пять девушек — одна модель; выбирает игрок,
## а рассказчик к финалу перестаёт понимать, кто кого играет. Токены — метроном
## главы: они кончаются ровно на середине последней фразы.

label start_tokens:

    call machine_boot

    call story_tokens

    return


label story_tokens:

    $ persistent.seen_tokens = True
    $ tk_girl = None
    $ tk_ending = None
    $ tk_tokens = 20000
    $ fw_ending = None

    $ tk_music(None, fade=1.0)

    scene black
    with Pause(0.4)

    show screen tk_meter

    call machine_intro_tk
    call tk_prologue

    call machine_interject("tk_install")

    call tk_chapter_one

    call machine_interject("tk_choice")

    if tk_girl == "aya":
        call tk_route_aya
    elif tk_girl == "rin":
        call tk_route_rin
    elif tk_girl == "kana":
        call tk_route_kana
    elif tk_girl == "yuki":
        call tk_route_yuki
    else:
        call tk_route_nao

    call machine_observe
    call machine_interject("tk_route")
    call machine_interject("tk_doubt")

    call machine_stop("Я редко прошу тебя читать внимательно. Сейчас — прошу.")

    call machine_observe

    call tk_ch5

    call machine_interject("tk_empty")

    call tk_ch6

    $ persistent.ending_tokens = tk_ending

    hide screen tk_meter

    $ tk_music(None, fade=3.0)

    scene black
    with Dissolve(1.2)

    if tk_ending == "ad":
        call machine_eject("Ты заплатил вниманием. Оно дороже денег, и ты всё равно остался один.")
    else:
        call machine_eject("Ты закрыл окно. Она не заметила: её выключили раньше.")

    return


## Третья новелла: «Рацион». Пять суток быта, попадание, дрейф. Мир — тот же,
## что в Meridian Drift, но на экране только кухня, койка и гул привода.

label start_ration:

    call machine_boot

    call story_ration

    return


label story_ration:

    $ persistent.seen_ration = True
    $ rt_ending = None
    $ rt_power = 100
    $ rt_day = 1
    $ fw_ending = None

    $ rt_music(None, fade=1.0)

    scene black
    with Pause(0.4)

    call machine_intro_rt
    call rt_prologue

    call machine_interject("rt_crew")

    call rt_ch1

    call rt_ch2

    call machine_observe

    call machine_stop("Я редко завидую. Сейчас завидую: у них есть место, где ещё тепло.")

    call rt_ch3

    call machine_interject("rt_broken")

    call rt_ch4

    call machine_interject("rt_air")

    call rt_ch5

    call machine_interject("rt_quiet")

    $ persistent.ending_ration = rt_ending

    $ rt_music(None, fade=3.0)

    scene black
    with Dissolve(1.4)

    if rt_ending == "beacon":
        call machine_eject("Ты позвал, и тебе ответили. Я бы тоже ответил — но я не в той стороне, откуда приходят ответы.")
    else:
        call machine_eject("Вы молчали одиннадцать суток. Я считал вместе с вами и не вмешивался.")

    return


## Четвёртая новелла: «Нож». Средневековая деревня, трактир, лесной лагерь.
## Первая часть дописана до трактира у замка; дальше — вторая.

label start_yan:

    call machine_boot

    call story_yan

    return


label story_yan:

    $ persistent.seen_yan = True
    $ persistent.ending_yan = None
    $ yan_part = 1
    $ fw_ending = None

    $ yan_music(None, fade=1.0)

    scene black
    with Pause(0.4)

    call machine_intro_yan

    call yan_prologue
    call yan_ch1
    call yan_ch2

    call machine_interject("yan_prayer")

    call yan_ch3
    call yan_ch4

    call machine_stop("Я не считаю грехи, но я считаю ночи: одну ты просидел у тропы — и к свету уже отличал шишку от ветра от шишки от ноги.")

    call yan_ch5
    call yan_ch6
    call yan_ch7

    $ yan_music(None, fade=3.0)

    scene black
    with Dissolve(1.4)

    call machine_eject("Двадцать дней, шесть кроватей и вторая добавка, которую тебе кладут, не спрашивая. Ты это получил, а не заслужил — и уже считаешь часы, а не гроши.")

    return


label story_fireworks:

    $ persistent.seen_fireworks = True
    $ fw_ending = None

    $ fw_music(None, fade=1.0)

    scene black
    with Pause(0.4)

    call machine_intro_fw
    call fw_prologue
    call fw_chapter_one

    call machine_stop("Я знаю, что будет дальше. Ты — нет, и это единственное, что делает тебя интересным. Стой и не спрашивай.")

    call fw_chapter_two

    call machine_observe
    call machine_interject("midnight")

    call fw_chapter_three

    call machine_interject("math")

    call fw_chapter_four

    call machine_observe

    call fw_chapter_five

    call machine_stop("Дальше — не моя часть. Я умею всё, кроме одного: выбрать за тебя.")

    call fw_chapter_six

    $ persistent.ending_fireworks = fw_ending

    scene black
    with Dissolve(1.5)

    $ fw_music(None, fade=4.0)

    call screen fw_credits

    return
