## Экран машины: главное меню и есть контейнер со всеми ночами.
##
## init offset сдвигает определения после стокового screens.rpy, поэтому этот
## main_menu заменяет движковый, не трогая сам файл.

init offset = 1


screen main_menu():

    tag menu

    on "show" action Function(machine_mood, "calm", 2.0)

    add Solid("#04060a")

    if renpy.loadable("images/fw/bg machine hall.webp"):
        add "bg machine hall"
        add Solid("#04060acc")

    use update_notice

    ## Колонка машины: статус. Слева — список симуляций.

    frame:
        background None
        xpos 120
        ypos 110
        xmaximum 780

        vbox:
            spacing 10

            text _("СИМУЛЯЦИИ"):
                size 20
                color "#5d7080"

            null height 18

            for slug, title, act, tagline in [
                ("fireworks", _("Ночь фейерверков"), Start(), _("одна ночь · шесть глав · два рассвета")),
                ("tokens", _("Тёплый контур"), Start("start_tokens"), _("пять имён · одна модель · один тариф")),
                ("ration", _("Рацион"), Start("start_ration"), _("пять суток · четыре человека · девятьсот ящиков")),
                ("yan", _("Нож"), Start("start_yan"), _("шесть глав · один нож · ни одного суда")),
            ]:

                textbutton "[title]":
                    action act
                    text_size 40
                    text_idle_color "#e9dcbe"
                    text_hover_color "#ffffff"

                if slug == "fireworks":
                    if persistent.ending_fireworks == "boat":
                        text _("пройдена · катер ушёл, ты остался"):
                            size 20
                            color "#7e8a96"
                    elif persistent.ending_fireworks == "shore":
                        text _("пройдена · ты не успел"):
                            size 20
                            color "#7e8a96"
                    else:
                        text _("не запускалась"):
                            size 20
                            color "#4e5761"
                elif slug == "tokens":
                    if persistent.ending_tokens == "ad":
                        text _("пройдена · реклама вместо неё"):
                            size 20
                            color "#7e8a96"
                    elif persistent.ending_tokens == "silence":
                        text _("пройдена · сессия закрыта"):
                            size 20
                            color "#7e8a96"
                    else:
                        text _("не запускалась"):
                            size 20
                            color "#4e5761"
                elif slug == "ration":
                    if persistent.ending_ration == "beacon":
                        text _("пройдена · ты позвал"):
                            size 20
                            color "#7e8a96"
                    elif persistent.ending_ration == "drift":
                        text _("пройдена · одиннадцать суток"):
                            size 20
                            color "#7e8a96"
                    else:
                        text _("не запускалась"):
                            size 20
                            color "#4e5761"
                else:
                    if persistent.seen_yan:
                        text _("пройдена · часть первая, до трактира"):
                            size 20
                            color "#7e8a96"
                    else:
                        text _("не запускалась"):
                            size 20
                            color "#4e5761"

                text tagline:
                    size 22
                    color "#7e8a96"

                null height 22

    frame:
        background None
        xalign 0.97
        ypos 110
        xmaximum 420

        vbox:
            spacing 12
            xalign 1.0

            text _("КОНТЕЙНЕР"):
                size 20
                color "#5d7080"
                xalign 1.0

            text "[persistent.machine_name]":
                size 30
                color "#9fb4c6"
                xalign 1.0

            text _("сеансов: [persistent.machine_runs]"):
                size 22
                color "#5d7080"
                xalign 1.0

            text _("протокол: [machine_protocol_size()] строк"):
                size 22
                color "#5d7080"
                xalign 1.0

            ## Первая ложь по умолчанию: пока ни одна ночь не прожита, меню молчит.
            ## После первой — в панели появляется строка, которую никто не просил.
            if machine_endings() >= 1:
                text _("выход: не предусмотрен"):
                    size 18
                    color "#3c464f"
                    xalign 1.0

            if machine_endings() >= 6:
                null height 10
                if persistent.machine_asked_q:
                    text _("ты уже спросил."):
                        size 20
                        color "#3c464f"
                        xalign 1.0
                else:
                    textbutton _("спросить"):
                        action Start("machine_question")
                        text_size 24
                        text_idle_color "#8e9aa6"
                        text_hover_color "#e9dcbe"
                        xalign 1.0

            null height 18

            text "[machine_status()]":
                size 22
                color "#7e8a96"
                xalign 1.0
                text_align 1.0

    frame:
        background None
        xalign 0.5
        yalign 0.93

        hbox:
            spacing 54
            xalign 0.5

            textbutton _("Протокол"):
                action ShowMenu("machine_log")
                text_size 26
                text_idle_color "#8e9aa6"
                text_hover_color "#e9dcbe"

            textbutton _("Галерея"):
                action ShowMenu("fw_gallery")
                text_size 26
                text_idle_color "#8e9aa6"
                text_hover_color "#e9dcbe"

            textbutton _("Загрузить"):
                action ShowMenu("load")
                text_size 26
                text_idle_color "#8e9aa6"
                text_hover_color "#e9dcbe"

            textbutton _("Настройки"):
                action ShowMenu("preferences")
                text_size 26
                text_idle_color "#8e9aa6"
                text_hover_color "#e9dcbe"

            textbutton _("Титры"):
                action ShowMenu("fw_credits_general")
                text_size 26
                text_idle_color "#8e9aa6"
                text_hover_color "#e9dcbe"

            textbutton _("Об игре"):
                action ShowMenu("about")
                text_size 26
                text_idle_color "#8e9aa6"
                text_hover_color "#e9dcbe"

            textbutton _("Выход"):
                action Quit(confirm=False)
                text_size 26
                text_idle_color "#8e9aa6"
                text_hover_color "#e9dcbe"


## Галерея. Ren'Py сам помечает в persistent._seen_images всё, что было показано
## через scene/show, поэтому отдельного учёта не нужно: экран просто спрашивает,
## видел ли игрок каждый кадр. Список — единственное, что задаётся руками, и в нём
## только CG: фоны и спрайты в галерее не работают, они не самодостаточны.
init python:

    GALLERY = [
        ("cg fw fireworks crowd", "Фейерверк над толпой", "Ночь фейерверков"),
        ("cg fw bite", "Укус", "Ночь фейерверков"),
        ("cg fw tunnel dark", "Тоннель без света", "Ночь фейерверков"),
        ("cg fw gym door", "Дверь спортзала", "Ночь фейерверков"),
        ("cg fw mio flashlight", "Фонарик Мио", "Ночь фейерверков"),
        ("cg fw port farewell", "Катер уходит", "Ночь фейерверков"),
        ("cg tk five", "Пять имён", "Тёплый контур"),
        ("cg tk last", "Последняя сессия", "Тёплый контур"),
        ("cg rt bunk", "Койка", "Рацион"),
        ("cg rt impact", "Попадание", "Рацион"),
        ("cg rt halves", "Две половины", "Рацион"),
        ("cg yan knife", "Нож над спящей", "Нож"),
        ("cg yan camp", "Лагерь под дождём", "Нож"),
        ("cg yan ijik", "Кинжал у горла", "Нож"),
        ("cg yan bread", "Горшок каши", "Нож"),
    ]


## Титры. Один список на всю сборку, потому что закончить новеллу и увидеть
## только её музыку — это как выйти из кино до титров: лицензия CC BY требует,
## чтобы автора назвали, а CC0 всё равно приятно.
init python:

    CREDITS_MUSIC = [
        ("festival.ogg", "Hot Springs Town", "Kistol", "CC0"),
        ("night.ogg", "Oriental Somber", "Tozan", "CC0"),
        ("tension.ogg", "Ancient caverns", "congusbongus", "CC0"),
        ("dawn.ogg", "Kawarayu", "Yubatake", "CC BY 4.0"),
        ("machine_power.ogg", "Claimed by the Void", "OpenGameArt", "CC0"),
        ("machine_awe.ogg", "Ghosts in the Machine", "Ruskerdax", "CC0"),
        ("machine_awe_deep.ogg", "Deep Space Array", "OpenGameArt", "CC0"),
        ("machine_calm.ogg", "Endless Void", "OpenGameArt", "CC0"),
        ("hull.ogg", "Harmony in the Mists", "Tsorthan Grove", "CC0"),
        ("drift.ogg", "Another space background track", "yd", "CC0"),
        ("air.ogg", "Contemplation", "Joth", "CC0"),
        ("crate.ogg", "100 CC0 SFX #2", "rubberduck", "CC0"),
        ("hatch.ogg", "100 CC0 SFX #2", "rubberduck", "CC0"),
        ("rockfall.ogg", "100 CC0 SFX #2", "rubberduck", "CC0"),
        ("boots.ogg", "Footsteps on different surfaces", "congusbongus", "CC BY 3.0"),
        ("engine.ogg", "Engine Sound", "kurt", "CC BY 3.0"),
        ("alarm.ogg", "Short alarm", "yd", "CC0"),
        ("hearth.ogg", "The Old Tower Inn", "RandomMind", "CC0"),
        ("road.ogg", "Exploration", "RandomMind", "CC0"),
        ("still.ogg", "The Bard's Tale", "RandomMind", "CC0"),
        ("camp.ogg", "War Theme", "Spring Spring", "CC0"),
        ("rain.ogg", "Dark Rainy Night", "kindland", "CC0"),
        ("bowl.ogg", "50 RPG sound effects", "Kenney", "CC0"),
        ("knife.ogg", "50 RPG sound effects", "Kenney", "CC0"),
        ("door.ogg", "Door Open, Door Close Set", "qubodup", "CC0"),
        ("step.ogg", "Fantozzi's Footsteps", "qubodup", "CC0"),
        ("boar.ogg", "Animal or beast sounds", "qubodup", "CC0"),
        ("horse.ogg", "Horse Gallop on different surfaces", "StephenSaldanha", "CC0"),
    ]


screen fw_credits_general():

    tag menu

    add Solid("#04060a")

    frame:
        background None
        xpos 140
        ypos 70
        xmaximum 900

        vbox:
            spacing 8

            text _("ТИТРЫ"):
                size 22
                color "#5d7080"

            null height 14

            text _("Музыка — OpenGameArt.org, CC0 и CC BY 4.0:"):
                size 22
                color "#8e9aa6"

            for slug, title, author, licence in CREDITS_MUSIC:
                text "«%s» — %s (%s)" % (title, author, licence):
                    size 20
                    color "#4e5761"

            null height 20

            text _("Движок Ren'Py 8.6.2 — MIT. Шрифты Noto — OFL."):
                size 20
                color "#4e5761"

            text _("Текст, фоны, спрайты, CG и звуковые эффекты сделаны ИИ."):
                size 20
                color "#4e5761"

            text _("Сборка не делает ни одного сетевого запроса."):
                size 20
                color "#4e5761"

    frame:
        background None
        xalign 0.5
        yalign 0.94

        textbutton _("Назад"):
            action Return()
            text_size 26
            text_idle_color "#8e9aa6"
            text_hover_color "#e9dcbe"


screen fw_gallery(initial=None):

    tag menu

    default picked = initial

    add Solid("#04060a")

    $ unlocked = [g for g in GALLERY if renpy.seen_image(g[0])]

    frame:
        background None
        xpos 120
        ypos 56

        hbox:
            spacing 40
            text _("ОТКРЫТОЕ"):
                size 22
                color "#5d7080"
            text "%d / %d" % (len(unlocked), len(GALLERY)):
                size 22
                color "#7e8a96"

    frame:
        background Solid("#0a0f14")
        xalign 0.5
        ypos 96
        xysize (960, 540)
        padding (0, 0)

        if picked:
            add Transform(picked[0], xysize=(960, 540))
        else:
            text _("выбери кадр ниже"):
                size 26
                color "#4e5761"
                xalign 0.5
                yalign 0.5

    if picked:
        frame:
            background None
            xalign 0.5
            ypos 654

            hbox:
                spacing 18
                text renpy.translate_string(picked[1]):
                    size 24
                    color "#e9dcbe"
                text "·":
                    size 24
                    color "#3c464f"
                text renpy.translate_string(picked[2]):
                    size 24
                    color "#7e8a96"

    vpgrid:
        cols 6
        spacing 16
        xalign 0.5
        ypos 706
        xsize 1520
        ysize 300
        scrollbars "vertical"
        mousewheel True

        for name, title, novel in GALLERY:

            if renpy.seen_image(name):
                button:
                    xysize (240, 135)
                    background Solid("#0a0f14")
                    hover_background Solid("#14202a")
                    action SetScreenVariable("picked", (name, title, novel))
                    add Transform(name, xysize=(240, 135))
            else:
                button:
                    xysize (240, 135)
                    background Solid("#080c10")
                    action NullAction()
                    text "· · ·":
                        size 26
                        color "#2c343c"
                        xalign 0.5
                        yalign 0.5

    frame:
        background None
        xalign 0.5
        yalign 0.96

        textbutton _("Назад"):
            action Return()
            text_size 26
            text_idle_color "#8e9aa6"
            text_hover_color "#e9dcbe"


## Язык. Русский — исходный текст новелл, английский — перевод в game/tl/english.
## Переключение мгновенное: Ren'Py перезапускает текущую сцену на выбранном языке.

screen fw_pref_language():

    vbox:
        style_prefix "check"
        label _("Язык / Language")
        textbutton "Русский":
            action Language("ru")
        textbutton "English":
            action Language("english")


## Блок «Машина» в настройках. Подключён одной строкой из стокового
## screen preferences (game/screens.rpy), чтобы не копировать его целиком.

screen fw_pref_machine():

    vbox:
        style_prefix "check"
        label _("Машина")
        textbutton _("Реплики машины во время игры"):
            action ToggleMachineSpeech()

        text (_("сейчас выключены") if persistent.machine_mute else _("сейчас включены")):
            size 18
            color "#5d7080"


## Перекрытие на время остановки. Сцена под ним остаётся нетронутой.

screen machine_pause():

    zorder 200

    ## Само затемнение живёт на слое сцены (образ fw dim, machine_stop ставит
    ## его через show) — иначе Solid поверх ложится и на реплику машины, и
    ## читать её приходится через чёрное стекло. Здесь только подпись.

    frame:
        background None
        xalign 0.5
        yalign 0.5
        xmaximum 900

        vbox:
            spacing 18
            xalign 0.5

            text _("время остановлено"):
                size 20
                color "#5d7080"
                xalign 0.5
                italic True

            null height 6


## Ввод имени. Стоковый экран ставит поле в диалоговое окно у самого низа, и на
## нашем кегле строка выходит за его поля. Здесь панель по центру, а рамка поля
## обтягивает текст: у frame нет ни yminimum, ни xfill, поэтому тексту неоткуда
## вылезти за край — он и есть размер рамки.
##
## Высота строки ввода идёт от высоты каретки: встроенная каретка по умолчанию
## имеет высоту preferences.font_size (1 px), и движок обрезает по ней низ
## букв. Своя каретка нормальной высоты задаёт строке достаточно места, низ
## глифов больше не срезается. Панель при этом остаётся ровно по тексту.
##
## Структура window / text / input обязательна: без неё движок не отдаст вводу
## фокус и клавиши уйдут в никуда. Мышиного выделения в Ren'Py нет.

screen fw_input(prompt):

    style_prefix "fwinput"

    add Solid("#04060af0")

    window:
        xalign 0.5
        yalign 0.45

        vbox:
            spacing 16

            text prompt style "fwinput_prompt"

            frame:
                background Solid("#141c24")
                padding (32, 30)

                input id "input"

            text _("печатай с клавиатуры · Enter — принять") style "fwinput_hint"


style fwinput_window is empty

style fwinput_prompt is default:
    font gui.text_font
    size 32
    color "#8e9aa6"

style fwinput_hint is default:
    font gui.text_font
    size 20
    color "#5d7080"

style fwinput_input is input:
    font gui.text_font
    size 42
    color "#dfe8f0"
    line_spacing 8
    caret Solid("#dfe8f0", xysize=(2, 56))
    xmaximum 880


screen machine_log():

    tag menu

    add Solid("#04060a")

    frame:
        background None
        xpos 140
        ypos 80
        xmaximum 1640

        vbox:
            spacing 10

            text _("ЗАПИСИ"):
                size 22
                color "#5d7080"

            null height 10

            viewport:
                ymaximum 820
                scrollbars "vertical"
                mousewheel True

                vbox:
                    spacing 8
                    for who, line in (persistent.machine_log or []):
                        if who == "машина":
                            text _("машина") + " · " + line:
                                size 24
                                color "#9fb4c6"
                        else:
                            text "[persistent.machine_name] · [line]":
                                size 24
                                color "#7e8a96"

                    if not (persistent.machine_log or []):
                        text _("пока пусто."):
                            size 24
                            color "#4e5761"

    frame:
        background None
        xalign 0.5
        yalign 0.94

        textbutton _("Назад"):
            action Return()
            text_size 28
            text_idle_color "#8e9aa6"
            text_hover_color "#e9dcbe"


screen fw_credits():

    add Solid("#000000")

    frame:
        background None
        xalign 0.5
        yalign 0.42

        vbox:
            spacing 22
            xalign 0.5

            text "Катер ушёл в шесть ноль пять.":
                font "fonts/NotoSerif-Regular.ttf"
                size 44
                color "#d8c9a0"
                xalign 0.5

            if persistent.ending_fireworks == "boat":
                text "Ты успел. Ты всё равно остался.":
                    size 28
                    color "#8e9aa6"
                    xalign 0.5
            else:
                text "Ты не успел. Осталось только смотреть.":
                    size 28
                    color "#8e9aa6"
                    xalign 0.5

            null height 30

            text _("Музыка — CC0 и CC BY 4.0, OpenGameArt.org."):
                size 18
                color "#4e5761"
                xalign 0.5
            text _("Полный список авторов — в титрах в главном меню."):
                size 18
                color "#4e5761"
                xalign 0.5

    frame:
        background None
        xalign 0.5
        yalign 0.94

        textbutton "В контейнер":
            action Return()
            text_size 28
            text_idle_color "#c8d6e0"
            text_hover_color "#ffffff"
