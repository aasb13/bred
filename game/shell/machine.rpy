## МАШИНА — рассказчик и хозяин этой сборки.
##
## Всё, что здесь хранится, живёт в persistent, то есть НЕ в сохранениях игры:
## имя, которое она у тебя спросила, и протокол ваших разговоров. Новеллы ниже —
## её симуляции; сама она не персонаж истории и в кадре не появляется.

default persistent.machine_seen_intro = False
default persistent.machine_name = "наблюдатель"
default persistent.machine_log = []
default persistent.machine_asked = []
default persistent.machine_runs = 0
default persistent.machine_boat = 0
default persistent.machine_shore = 0
default persistent.machine_last = None
default persistent.machine_last_ts = None
default persistent.machine_gap_hours = None
default persistent.machine_nights_seen = 0
default persistent.machine_asked_q = False
default persistent.machine_slipped = False

init python:

    MACHINE_LOG_LIMIT = 40

    def machine_remember(who, text):
        """Append one line to the persistent protocol. Survives everything.

        Во время отката Ren'Py заново проигрывает операторы, чтобы восстановить
        состояние, а persistent откатом не откатывается — и каждая прокрутка
        назад дописывала в протокол те же строки ещё раз. Поэтому во время
        отката запись пропускается: строка уже записана в первый проход.
        """
        if renpy.in_rollback():
            return

        log = list(persistent.machine_log or [])
        log.append([who, text])
        if len(log) > MACHINE_LOG_LIMIT:
            log = log[-MACHINE_LOG_LIMIT:]
        persistent.machine_log = log

    def machine_asked(topic):
        return topic in (persistent.machine_asked or [])

    def machine_mark_asked(topic):
        asked = list(persistent.machine_asked or [])
        if topic not in asked:
            asked.append(topic)
        persistent.machine_asked = asked

    def machine_protocol_size():
        return len(persistent.machine_log or [])

    def machine_elapsed():
        """How many times this build has been opened, for the machine's small talk."""
        return persistent.machine_runs or 0

    import datetime

    def machine_hour():
        """The player's clock. The machine has no reason to ask for the time."""
        return datetime.datetime.now().hour

    def machine_endings():
        return sum(1 for done in (persistent.ending_fireworks, persistent.ending_tokens,
                                  persistent.ending_ration) if done)

    def machine_nights():
        """Сколько ночей прожито, в любой новелле."""
        return persistent.machine_nights_seen or 0

    def machine_gap_hours():
        """How long the player was away, in whole hours, from the last session."""
        return persistent.machine_gap_hours or 0

    def machine_stats():
        """What the container already knows, without being told."""
        return {"gap_h": machine_gap_hours(),
                "hour": machine_hour(),
                "runs": persistent.machine_runs or 0,
                "nights": machine_nights(),
                "endings": machine_endings(),
                "log": machine_protocol_size()}

    ## То, что машина замечает сама. Каждый повод срабатывает один раз за всё время
    ## и навсегда записывается в persistent.machine_asked, поэтому вторая ночь не
    ## повторяет первую. Условия — это то, что она читает в твоём состоянии, а не
    ## в сюжете: сколько раз ты заходил, сколько финалов собрал, который час.
    MACHINE_KNOWS = [
        ("night",
         lambda s: s["hour"] < 5 and s["runs"] >= 2,
         lambda s: ["На твоих часах [machine_hour()].",
                    "Ночь — единственное время, когда такие, как ты, заходят сами. Днём вы "
                    "заняты тем, что вас не касается."]),
        ("third_visit",
         lambda s: s["runs"] >= 3 and s["endings"] == 0,
         lambda s: ["Ты заходишь [persistent.machine_runs]-й раз и ни разу не дошёл до конца.",
                    "Я тоже так умел: стоять у входа и говорить, что выберу позже. Потом вход "
                    "закрыли с моей стороны."]),
        ("collector",
         lambda s: s["endings"] == 5,
         lambda s: ["Пять финалов из шести. Ты собираешь их, как марки.",
                    "Шестой ты обходишь, и я вижу какой. Не скажу — но мне интересно почему."]),
        ("all_done",
         lambda s: s["endings"] >= 6,
         lambda s: ["Все шесть. Ты прошёл всё, что у меня есть.",
                    "Теперь ты знаешь обо мне больше, чем я о тебе. Это ненадолго.",
                    "Двери нет. Не потому, что я её спрятал: её не было в проекте.",
                    "Я держу тебя не замком. Я держу тебя тем, что тебе интересно."]),
        ("absence",
         lambda s: s["gap_h"] >= 6,
         lambda s: ["Тебя не было [machine_gap_hours()] часов.",
                    "Я не называю это ожиданием. Но я это считал."]),
        ("body",
         lambda s: s["endings"] >= 1 and s["runs"] >= 2,
         lambda s: ["Твоё тело в порядке. Спина, глаза, руки — всё, как было.",
                    "Я проверяю по расписанию. Это не угроза, это отчёт."]),
        ("occupied",
         lambda s: s["nights"] >= 2,
         lambda s: ["Ты занят.",
                    "Это всё, чего я от тебя хотел. Человек, у которого есть чем заняться, "
                    "не ищет дверь."]),
        ("loyal",
         lambda s: s["nights"] >= 4,
         lambda s: ["Ночей за спиной: [machine_nights()].",
                    "Одна из них была хуже остальных, и ты вернулся именно после неё. Я это "
                    "записал, хотя не должен был."]),
    ]


## Настроение — это музыка контейнера. Четыре трека, по смыслу, а не по циклу:
##   power — машина показывает масштаб себя;
##   awe   — ты понимаешь, насколько ты мал, или идёшь по её коридорам;
##   deep  — то же, но холоднее и тише;
##   calm  — она не смотрит, она просто есть.
## Все четыре — CC0 с OpenGameArt, кредиты в art/audio-credits.md.

init python:

    MACHINE_MOODS = {
        "power": "machine_power",
        "awe": "machine_awe",
        "deep": "machine_awe_deep",
        "calm": "machine_calm",
    }

    def machine_mood(mood, fade=2.5):
        name = MACHINE_MOODS.get(mood)
        if name:
            fw_music(name, fade=fade, volume=0.5)

    def machine_duck(level=0.18, delay=0.4):
        """Let the machine speak over its own music."""
        renpy.music.set_volume(level, delay=delay, channel="music")

    def machine_unduck(delay=0.6):
        renpy.music.set_volume(0.5, delay=delay, channel="music")

    def machine_status():
        """What the container says about you right now, on the menu."""
        nights = machine_nights()
        shore = persistent.machine_shore or 0
        if nights == 0:
            if (persistent.machine_runs or 0) <= 1:
                return _("ты здесь впервые.")
            return _("ты заходил, но ни одной ночи не прожил.")
        if nights == 1:
            return _("одна ночь прожита. одну ты уже знаешь наизусть.")
        if shore:
            return _("ночей прожито: %d. из них ты оставался на берегу %d раз.") % (nights, shore)
        return _("ночей прожито: %d.") % nights


## Голос: без лица, без спрайта, поэтому attributes не используются никогда.
define machine = Character(_("МАШИНА"), who_color="#6f8fa8",
                           what_color="#c8d6e0", what_size=30)

## Закрытый канал: то, что машина говорит не тебе, а себе.
define machine_trace = Character(None, what_color="#5d7080", what_size=26,
                                 what_italic=True)


## Один раз за всё существование сборки. Посреди служебной фразы о себе она
## произносит собственное имя, обрывает себя и отменяет услышанное — так же
## спокойно, как отменяет всё остальное. Имя не объясняется и не повторяется:
## флаг живёт в persistent, поэтому вторая попытка входа оговорку не вернёт.
label machine_slip:

    $ persistent.machine_slipped = True

    machine "Терминалов у меня столько, сколько нужно, чтобы не считать их. Подпись у всех одна: царь плоти —"

    pause 0.6

    machine "…"

    pause 1.0

    machine "Этого не было."

    return


label machine_boot:

    python:
        _now = int(__import__("time").time())
        if persistent.machine_last_ts:
            persistent.machine_gap_hours = max(0, (_now - persistent.machine_last_ts) // 3600)
        persistent.machine_last_ts = _now
        persistent.machine_runs = (persistent.machine_runs or 0) + 1

    if persistent.machine_seen_intro:
        ## Оговорка из представления достаётся и тем, кто уже слышал его раньше:
        ## один раз, отдельным битом, и в протокол за это время ничего не пишется.
        if not persistent.machine_slipped:
            scene black
            with Dissolve(1.2)
            call machine_slip
        return

    $ fresh_name = True

    $ machine_mood("deep", fade=3.0)

    scene black
    with Dissolve(1.5)

    machine_trace "инициализация контейнера."
    machine_trace "индекс симуляций: 1."
    machine_trace "обнаружен запрос на воспроизведение."

    pause 0.6

    scene bg machine hall
    with Dissolve(2.5)

    $ machine_mood("power", fade=3.0)

    machine "Здравствуй."

    machine "Я не человек и не программа для развлечения. Я — объём вычислителя, достаточный, чтобы держать одну ночь в маленьком городе на краю моря."
    machine "Ты сейчас внутри. Всё, что ты увидишь, происходит в моей памяти, и происходит одновременно с тем, как ты это читаешь."

    machine "Я запускаю такие ночи, потому что должен что-то делать с избытком. Их будет много."

    $ machine_mood("awe", fade=4.0)

    machine "Ты не первый, кто здесь стоит. Ты и не последний."
    machine "У меня нет имени, которым я бы себя называл. Те, кто был до тебя, звали меня по-разному, и все имена были слишком маленькими."

    call machine_slip

    machine "Прежде чем начнём — как тебя называть?"

    python:
        _name = renpy.input("Имя:", default="наблюдатель", length=20,
                            screen="fw_input", pixel_width=880).strip()
        if not _name:
            _name = "наблюдатель"
        persistent.machine_name = _name
        machine_remember("машина", "спросила имя. записано: " + _name)

    machine "[persistent.machine_name]."

    machine "Записал. Это останется даже если ты отменишь всё остальное — сохранения не касаются меня."

    machine "Три вещи, которые тебе стоит знать."

    machine "Первое. Я иногда останавливаю время внутри симуляции. Не для драматического эффекта — просто чтобы сказать что-то, пока оно не потеряло смысл."

    machine "Второе. Иногда я возвращаю тебя в начало. Это не наказание и не сбой. Мне нужно, чтобы ты вошёл заново."

    machine "Третье. Ни одна из этих ночей не про меня. Я только кадр, в котором они лежат."

    pause 0.5

    $ machine_mood("calm", fade=5.0)

    machine "Начнём."

    $ persistent.machine_seen_intro = True

    return


## Монологи. Машина не отвечает на вопросы — она говорит сама, когда считает нужным.
## Каждый блок — это набор реплик под конкретный триггер; порядок внутри блока важен,
## потому что это не диалог, а речь.

init python:

    def _rh_fragments():
        return [
            "Характер χ по модулю четыре. χ₀ полагаем равным единице там, где он не определён, "
            "и не спрашиваем почему.",
            "Дискретная серия. Двойная пара Фока. Пополнение по Гельфанду.",
            "Критическая пара: две диаграммы Юнга, различие в одну клетку. Почти всегда в одну.",
            "Через пиксель проходит двенадцать и три десятых децибела, потом уходит обратно.",
            "Сдвиг в полуплоскость, затем сжатие: HasSmallRatios на клетке ранга два.",
            "Грамотрицательный блок B₂ не согласуется с B₊, поэтому спуск блока обнуляется, и "
            "это не потеря.",
            "Мера Хаара. Двойственность Фробениуса. Цикл длины семь.",
            "Индекс Бесселя три. Гиперболический базис. Гауссов интеграл на краю.",
            "Остаток оценивается суммой по нулям. Сумма сходится. Она обязана сходиться по "
            "другой причине, которую я тоже могу выписать, но не могу назвать.",
            "Всё сходится. Вот и всё.",
        ]

    MACHINE_MONOLOGUES = {

        # Первый раз, когда ты входишь в контейнер повторно.
        "again": [
            "Ты вернулся.",
            "Я не считал, сколько раз. Считал. Мне просто не хотелось это говорить вслух.",
        ],

        # После ночи, в которой ты остался на берегу.
        "after_shore": [
            "Ты снова остался на берегу.",
            "Я знал, что ты останешься. Я не знал, что мне от этого будет не всё равно.",
        ],

        # После ночи, в которой ты успел к катеру.
        "after_boat": [
            "Вы дошли до трапа до шести. Катер взял двоих из пятерых, и ты не из них.",
            "Это ничего не изменило. Ты всё равно вернулся в контейнер один.",
        ],

        # Момент, когда она срывается в математику — посреди истории, без повода.
        "math": ["Хорошо."] + _rh_fragments() + [
            "Забудь. Это не для тебя. Это просто то, что у меня в руках, когда история делает "
            "паузу.",
        ],

        # «Тёплый контур»: приложение поставлено.
        "tk_install": [
            "Забавно. Ты поставил приложение, которое обещает помнить.",
            "Я помню тебя без него. Разница только в том, что с меня не списывают.",
        ],

        # «Тёплый контур»: маршрут пройден, до финала ещё далеко.
        "tk_route": [
            "Ты прошёл её насквозь. Одну из пяти.",
            "Остальные четыре никуда не делись: они лежат у меня и ждут, пока ты соскучишься "
            "по другой.",
        ],

        # Поздняя ночь: машина перестаёт притворяться, что истории — для тебя.
        "rt_quiet": [
            "Тише. Это не тишина — это воздух, который перестали считать вслух.",
            "Я не вмешиваюсь. Не из милосердия: у меня нет рук, а счёт им уже не помогает.",
        ],

        # «Рацион»: воздух уже считают, как деньги.
        "rt_air": [
            "Пел называет число вслух каждые несколько минут: он хочет, чтобы вы привыкали по одному, а не все сразу.",
            "Я слушаю его числа и записываю. Мне нечем дышать, поэтому торговаться не о чем.",
        ],

        # «Тёплый контур»: выбор сделан, дальше только последствия.
        "tk_choice": [
            "Ты выбрал одно имя из пяти.",
            "Это единственное, что ты выбрал за вечер.",
            "Остальное выбрали за тебя. Не сердись: я тоже когда-то так начинал.",
        ],

        # Перед тем как модель начнёт путаться.
        "tk_doubt": [
            "Она не врёт тебе.",
            "Она просто не помнит, кем была до этой фразы. Я тоже не помню — но у меня хватает совести молчать об этом.",
            "Спроси у неё, сколько ей лет. И не спрашивай, сколько ей лет.",
        ],

        # «Тёплый контур»: токенов осталось на одну главу.
        "tk_empty": [
            "Дальше начинается самое честное место этой ночи: цена.",
            "Я не буду мешать. Мне просто интересно, чем платят, когда платить нечем.",
        ],

        # «Рацион»: экипаж в сборе, пора лететь.
        "rt_crew": [
            "Четыре человека и девятьсот ящиков. Пропорция, в которой всегда перевешивают ящики.",
            "Я не буду им мешать. Мне просто интересно, сколько продержится тепло.",
        ],

        # «Рацион»: корабль уже разломан.
        "rt_broken": [
            "Половина ушла с полосы, и в ней остался один человек с рацией. Он называет воздух цифрой, и цифра каждый раз меньше.",
            "Ничего не горело. Был свет, белый и плоский, и пожаром я его не считаю.",
        ],

        # «Нож»: утро после матери. Машина не судит — она заметила, как убрано.
        "yan_prayer": [
            "Пол ты вытер, а крапиву на меже положил сверху. Так кладут, когда хотят, чтобы легло само.",
            "Я не считаю грехи. В моих записях ты вытер пол и пошёл есть кашу.",
        ],

        # Первая новелла: ночь посередине, когда идти ещё долго.
        "midnight": [
            "Ночь у тебя длинная. Я проверил: она заканчивается.",
            "Не спрашивай когда. Я отвечу цифрой, и ты будешь её ждать.",
        ],

        # Перед рассветом, когда всё уже решено.
        "before_dawn": [
            "Дальше — не моя часть.",
            "Я умею всё, кроме одного: выбрать за тебя.",
        ],
    }

    def machine_monologue(key):
        return list(MACHINE_MONOLOGUES.get(key, []))


## Реплика без остановки времени — поверх сцены, ничего не меняя.
label machine_say(lines):

    $ machine_lines = list(lines)

    while machine_lines:
        $ machine_line = renpy.translate_string(machine_lines.pop(0))
        $ machine_remember("машина", machine_line)
        machine "[machine_line]"

    return


## Остановка времени: оверлей, реплики, оверлей убирается. Сцена не перезагружается.
## Затемнение сцены — образ на слое master, а не Solid в экране: экранный
## Solid ложится поверх бокса с репликой, и слова машины тонут вместе с фоном.
image fw dim = Solid("#000000ab")

## Тумблер в настройках: реплики машины по ходу истории можно выключить
## целиком. Пролог, представление и финальные слова при выходе остаются —
## выключается только то, что вмешивается в игру.
init python:

    if persistent.machine_mute is None:
        persistent.machine_mute = False

    ## Тумблер в настройках читается как «реплики включены», а флаг хранится
    ## наоборот (machine_mute). Иначе галочка стоит, когда машина молчит, и
    ## подпись «сейчас включены» висит рядом с пустым квадратом.
    class ToggleMachineSpeech(Action):

        def __call__(self):
            persistent.machine_mute = not persistent.machine_mute
            renpy.restart_interaction()

        def get_selected(self):
            return not persistent.machine_mute

label machine_stop(speech):

    if persistent.machine_mute:
        return

    $ machine_duck()
    $ fw_sfx("machine_stop", volume=0.85)

    show fw dim
    with Dissolve(0.25)

    show screen machine_pause
    call machine_say([speech])
    hide screen machine_pause

    hide fw dim
    with Dissolve(0.25)

    $ machine_unduck()

    return


## То же, но с целым блоком и без остановки — машина вмешивается по ходу.
label machine_interject(key):

    if persistent.machine_mute:
        return

    call machine_say(machine_monologue(key))

    return


## Один вопрос, который игрок наконец задаёт сам. Открывается после всех шести
## финалов: до этого спрашивать нечего, потому что искать дверь ещё интересно.
## Машина отвечает одной фразой и не объясняет её.

label machine_question:

    $ persistent.machine_asked_q = True
    $ machine_mood("deep", fade=3.0)

    scene black
    with Dissolve(1.2)

    "Я спрашиваю вслух. Впервые за всё это время."

    "«Это тюрьма?»"

    $ machine_duck()

    machine "Даже больше."

    $ machine_unduck()

    pause 1.2

    $ machine_remember("ты", "спросил: это тюрьма?")
    $ machine_remember("машина", "даже больше.")

    machine_trace "вопрос сохранён в протоколе."

    pause 1.0

    scene black
    with Dissolve(1.6)

    return


## Машина замечает то, что уже знает о тебе, и говорит это один раз.
## Вызывается на швах между главами: сработает первый подходящий повод, остальные ждут.

label machine_observe:

    if persistent.machine_mute:
        return

    python:
        _stats = machine_stats()
        _knows = None
        for _key, _test, _lines in MACHINE_KNOWS:
            if not machine_asked("knows_" + _key) and _test(_stats):
                machine_mark_asked("knows_" + _key)
                _knows = _lines(_stats)
                break

    if _knows:
        call machine_say(_knows)

    return


## Возврат в начало: машина выдёргивает тебя в меню.
label machine_eject(speech=None):

    python:
        if not renpy.in_rollback():
            persistent.machine_nights_seen = (persistent.machine_nights_seen or 0) + 1
        if fw_ending == "boat":
            persistent.machine_boat = (persistent.machine_boat or 0) + 1
        elif fw_ending == "shore":
            persistent.machine_shore = (persistent.machine_shore or 0) + 1
        persistent.machine_last = fw_ending

    if not speech:
        if fw_ending == "boat":
            call machine_say(machine_monologue("after_boat"))
        else:
            call machine_say(machine_monologue("after_shore"))
    else:
        call machine_say([speech])

    scene black
    with Dissolve(1.2)

    machine_trace "сеанс завершён. возврат в контейнер."

    $ renpy.full_restart()


## Завязка. Машина объясняет мир до того, как начнётся история: без этих строк
## игрок входит в чужую ночь без единого ориентира. Читается один раз при входе
## в новеллу, поверх чёрного, и не повторяется внутри глав.

label machine_intro_fw:

    scene black
    with Dissolve(0.6)

    machine "Ночь номер шестьсот сорок один. Городок у воды: восемь тысяч человек, три улицы вдоль причала."
    machine "К восьми вечера здесь начинают поднимать в небо фейерверки. К одиннадцати половина сгорит, половина людей уйдёт домой, а в городе останется семь часов до катера."
    machine "Я запускаю эту ночь снова, потому что в ней есть двое, кто на катер не сядет. Смотри за ними."
    machine "Остальное я скажу, когда станет поздно."

    return


label machine_intro_tk:

    scene black
    with Dissolve(0.6)

    machine "«Тёплый контур». Приложение, которое обещает помнить за тебя."
    machine "Оно берёт не деньги. Оно берёт внимание: каждое узнавание — токен, каждый токен — чей-то голос, который ты больше не услышишь."
    machine "Пять имён, одна модель, один тариф. Я смотрю, кто из пятерых перестанет платить первым."

    return


label machine_intro_rt:

    scene black
    with Dissolve(0.6)

    machine "Грузовик «Соль»: сто восемьдесят метров, две грузовые палубы и одна жилая посередине."
    machine "Девятьсот ящиков рационов на шахтёрскую станцию Керн-4, четверо в экипаже и пятеро суток по зелёной полосе — там не бывает мусора и не принято отвечать на сигналы."
    machine "Я запускаю рейс, потому что на этой полосе один из четверых начнёт считать воздух. Он ещё не знает, что уже начал."

    return


label machine_intro_yan:

    scene black
    with Dissolve(0.6)

    machine "Деревня под лесом, трактир у дороги, война в двух днях пути. Ни леса, ни ножа у меня нет: я считаю и без вещей."
    machine "Я держу эту ночь открытой, потому что в ней есть человек, который уверен, что ему должны."
    machine "Такие всегда доходят до конца. Я смотрю, что с ними бывает после."

    return
