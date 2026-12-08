## Глава пятая. Двадцать процентов.
##
## Задача главы: последние проценты батареи и один физический выбор — тепло на
## несколько часов или один длинный сигнал. Ветка beacon уходит в тишину и
## служебный голос; ветка drift — в одиннадцать суток молчания, сказанных одной
## строкой. В кадре никто не спасается и никто не умирает героически.

label rt_ch5:

    $ save_name = "Рацион — гл. 5"
    $ rt_power = 20
    $ rt_music("air", fade=6.0, volume=0.46)

    scene black
    with Dissolve(0.6)

    $ say_line(centered, "ration/ch5:a0d59e80a5", "{font=fonts/NotoSerif-Regular.ttf}{size=+26}{color=#d8c9a0}Глава пятая{/color}{/size}\n{size=+6}Двадцать процентов{/size}{/font}")

    scene bg rt bridge
    with Dissolve(1.2)

    show screen rt_comms(14)

    $ rt_sfx("alarm", volume=0.35)
    $ rt_hum(False, fade=2.0)

    $ say_line(None, "ration/ch5:41312c04ee", "В рубке горит одна лампа из четырёх. Остальные Сайя отключила сама три часа назад.")

    $ say_line(None, "ration/ch5:d773abdf6c", "Заплата на обшивке держит. Воздух в передней половине почти не уходит. Больше хорошего за сутки нет.")
    $ say_line(None, "ration/ch5:c30eb999da", "Воздуха в ней много: не один объём, а семь отсеков, и герметичны из них четыре. Считать его Тэсс начала ещё вчера, и цифра на пульте — не про корабль. Корабля больше нет. Цифра про то, что осталось.")

    show rt saya neutral at rt_left
    with dissolve

    $ say_line(None, "ration/ch5:c92714da2b", "Сайя сидит в кресле второго пилота, поджав ноги. Руки у неё в свежих ожогах, и она их не прячет.")

    $ say_line(None, "ration/ch5:ee4683a209", "На пульте одна цифра, на которую мы смотрим по очереди: двадцать процентов.")

    $ say_line(None, "ration/ch5:22b887718c", "Привод мёртв с самого разрыва. Передатчик жив только на аварийной батарее, маленькой и отдельной.")

    $ say_line(saya, "ration/ch5:38ae1d2fb2", "Если греть и дышать — часов пять. Может, шесть, если закроем коридор.")
    $ say_line(jorn, "ration/ch5:efe6cfba46", "А передатчик?")
    $ say_line(saya, "ration/ch5:59e864363a", "Передатчик один раз. Длинно. И после него ничего.")

    $ say_line(None, "ration/ch5:4a484caa0f", "Длинно — это значит на всю оставшуюся батарею. Один сигнал, который никто не обязан услышать.")

    $ rt_sfx("radio")

    $ say_line(radio_voice, "ration/ch5:65989994d1", "Йорн. Четырнадцать.")
    $ say_line(jorn, "ration/ch5:35eacba91d", "Слышу.")
    $ say_line(radio_voice, "ration/ch5:4391043ec1", "Ты не понял. Я про то, что у меня четырнадцать.")

    $ say_line(None, "ration/ch5:7580262176", "Он называет число так, как называют время до автобуса.")

    $ say_line(pel, "ration/ch5:1b56f24eac", "Тут темно, но не страшно. Страшно будет, когда я начну читать стихи.")
    $ say_line(jorn, "ration/ch5:ff42e4fdda", "Не начинай.")
    $ say_line(pel, "ration/ch5:bdb6086ec7", "Тогда поговори со мной. Стихи у меня плохие.")

    show rt tess neutral at rt_right
    with dissolve

    $ say_line(None, "ration/ch5:95e34856ea", "Тэсс стоит у окна и смотрит не в окно, а на пластик под ним — туда, где обшивка светлее.")

    $ say_line(tess, "ration/ch5:7be32b7484", "Это зелёная полоса.")
    $ say_line(jorn, "ration/ch5:6e7ccc8df5", "Знаю.")
    $ say_line(tess, "ration/ch5:8287ba089d", "На зелёной не бывает мусора.")

    $ say_line(None, "ration/ch5:e4fac81f94", "Вторую половину она оставляет мне. В прошлый раз я её договорил, и с тех пор она не сказала её ни разу.")

    $ say_line(jorn, "ration/ch5:7084cd381f", "Не буду. Я сказал её тогда, и она сбылась.")
    $ say_line(tess, "ration/ch5:87c03f9eef", "Хорошо. Значит, ты и так знаешь.")

    $ say_line(None, "ration/ch5:5566a7e4ea", "Она поворачивает голову к окну. Разговор кончился, и никто из нас его не выиграл.")

    $ rt_sfx("radio")

    $ say_line(pel, "ration/ch5:0f41809622", "Йорн. Мышь мёртвая?")
    $ say_line(jorn, "ration/ch5:92fc17f5f2", "Мёртвая.")
    $ say_line(pel, "ration/ch5:1f628acee1", "Вот и всё. Она не любила, когда её будят.")

    $ say_line(None, "ration/ch5:014ec6fe28", "Он замолкает на шесть секунд. Я считаю, потому что больше считать нечего.")

    $ say_line(pel, "ration/ch5:dc27ba337f", "Ты только не сиди и не жди. Ждать хуже, чем темно.")

    $ say_line(None, "ration/ch5:9f7164af5a", "Двадцать процентов — это пять часов тепла для троих. Или один голос, который уйдёт дальше, чем мы.")

    $ say_line(jorn, "ration/ch5:897a45cb4a", "Маяк уходит в полосу. Кто его услышит?")
    $ say_line(tess, "ration/ch5:5bcb928f9c", "Любой, кто там есть.")
    $ say_line(jorn, "ration/ch5:8c729a0e32", "А кто там есть?")
    $ say_line(tess, "ration/ch5:8824b3dca2", "На этой полосе сигнал слышат не люди. Я поэтому и боюсь его включать.")

    $ say_line(None, "ration/ch5:d8ceab0811", "Тэсс говорит это как человек, который давно перестал спорить с картой.")

    $ say_line(None, "ration/ch5:e2fd86db42", "Сайя смотрит на меня снизу. Тэсс не смотрит вообще — так она даёт мне решать.")

    menu:

        "Включить маяк":
            jump rt_ch5_beacon

        "Молчать и экономить":
            jump rt_ch5_drift


label rt_ch5_beacon:

    $ say_line(None, "ration/ch5:82b667abb7", "Сайя встаёт и отходит от пульта на два шага. Она не спорит, просто освобождает место.")

    $ rt_sfx("radio")

    $ say_line(None, "ration/ch5:64024d7a20", "Я нажимаю. Передатчик берёт всё, что осталось, и не отдаёт назад.")

    $ rt_power = 3

    $ say_line(None, "ration/ch5:e08e88965c", "Лампа над пультом гаснет. Тепло уходит из труб медленно, как вода из бутылки, поставленной вверх дном.")

    show screen rt_comms(3)

    $ rt_sfx("radio")

    $ say_line(radio_voice, "ration/ch5:9fd55e4807", "Йорн. Три.")

    $ say_line(pel, "ration/ch5:73ec795b82", "Слушай. Кружку мою забери, оранжевую. У неё ручка приварена, а то все смеются.")
    $ say_line(jorn, "ration/ch5:9e800612aa", "Заберу.")
    $ say_line(pel, "ration/ch5:27948a1a6b", "И сигареты забери. Я их в вентиляции прятал, за третьей решёткой.")
    $ say_line(jorn, "ration/ch5:c94e08ffc7", "Это запрещено.")
    $ say_line(pel, "ration/ch5:65da560b65", "Вот пусть теперь лежат запрещённые.")

    $ say_line(None, "ration/ch5:baabc59d51", "Он смеётся. Смех у него короткий и сухой, и через рацию похож на кашель.")

    show screen rt_comms(1)

    $ rt_sfx("radio")

    $ say_line(radio_voice, "ration/ch5:d07846c9f1", "Йорн. Одна.")
    $ say_line(jorn, "ration/ch5:d694d646b6", "Говори.")
    $ say_line(pel, "ration/ch5:e1a621f6cc", "Нечего. Просто хотел, чтобы в рации кто-то был.")

    $ say_line(None, "ration/ch5:6fae892dec", "Ещё три слова, и это будут не про смерть. Я это знаю и всё равно жду.")

    $ say_line(pel, "ration/ch5:f5150855d9", "Посуду помой. Она в тазике стоит.")

    $ rt_sfx("radio")

    $ say_line(None, "ration/ch5:d2042b0ac4", "Рация щёлкает и больше не отвечает.")

    $ say_line(None, "ration/ch5:98fc1bfed9", "Я держу кнопку нажатой ещё минуту, хотя нажимать уже нечего.")

    show screen rt_comms(0)

    $ say_line(None, "ration/ch5:e24e21c7f7", "Сорок минут мы сидим в темноте. Никто не считает вслух — считать умел только он.")

    $ say_line(None, "ration/ch5:cd5ae67db6", "Тэсс один раз говорит «двадцать минут» и больше не говорит ничего.")

    $ say_line(None, "ration/ch5:a737bb5e37", "Потом передатчик что-то ловит.")

    $ say_line(None, "ration/ch5:d9cbfdb4e2", "На экране встаёт решётка. Ровные клетки, одинаковые, слишком ровные для помех.")

    show rt saya hurt at rt_left
    show rt tess guarded at rt_right
    with dissolve

    $ say_line(reclaimer, "ration/ch5:4fbea7bfd2", "сколько вас.")

    $ say_line(None, "ration/ch5:f0f6d6553b", "Ни «кто вы». Ни «что случилось». Только цифра, которую нужно вписать в графу.")

    $ say_line(jorn, "ration/ch5:fca513c48f", "Трое. Четвёртый на корме. Он больше не отвечает.")

    $ say_line(reclaimer, "ration/ch5:37bcd25ae9", "назовите статус органики.")

    $ say_line(None, "ration/ch5:3de20f476f", "Сайя берёт меня за руку. Чтобы в комнате было два человека, а не один.")

    $ say_line(jorn, "ration/ch5:964a1f947d", "Живые. Одна с ожогами. Воздух на пять часов.")

    $ say_line(reclaimer, "ration/ch5:f119cb81ac", "запрос принят. ожидайте.")

    $ say_line(None, "ration/ch5:27a95aa243", "Больше ничего.")

    scene black
    with Dissolve(1.5)

    $ say_line(None, "ration/ch5:5d5ba9b70b", "Экран гаснет, но решётка остаётся. Она не меняется ни через час, ни через два.")

    $ say_line(None, "ration/ch5:135ebb2a15", "Мы ждём. Тепла нет, и никто не говорит, чего именно мы ждём.")

    $ rt_ending = "beacon"
    hide screen rt_comms

    return


label rt_ch5_drift:

    $ say_line(None, "ration/ch5:418eac6113", "Кнопка маленькая и мягкая, как будто ничего не решает. Я выключаю передатчик.")

    $ say_line(None, "ration/ch5:d3060cee1d", "Тэсс выдыхает. Один раз, тихо, и отходит от окна.")

    $ rt_sfx("radio")

    $ say_line(radio_voice, "ration/ch5:2374f61be7", "Йорн. Двенадцать.")
    $ say_line(jorn, "ration/ch5:b11222b80d", "Пел. Мы молчим.")
    $ say_line(pel, "ration/ch5:fd8f38b978", "Логично. Тепло лучше, чем надежда. Надежда не греет.")

    $ rt_sfx("radio")

    $ say_line(None, "ration/ch5:ffc55a4aa6", "Через несколько минут рация щёлкает последний раз и больше не щёлкает.")

    $ say_line(None, "ration/ch5:0378268ef9", "Об этом мы не говорим. Просто переносим в рубку три ящика рационов — то, что везли шахтёрам.")

    $ say_line(None, "ration/ch5:5304e4f4c1", "Внутри одинаковые бруски в серой плёнке. Сайя вскрывает первый ящик и раздаёт.")

    $ say_line(None, "ration/ch5:2b875d222e", "В трюме их девятьсот. Мы съели четыре, и от этого числа никому не легче.")

    show rt saya neutral at rt_left
    with dissolve

    $ say_line(saya, "ration/ch5:41755811d1", "Если бы у меня был один день, я бы приварила все заплаты, какие есть.")
    $ say_line(tess, "ration/ch5:c1999ac561", "Их две.")
    $ say_line(saya, "ration/ch5:5b5d95550e", "Значит, две.")

    $ say_line(None, "ration/ch5:53845fea50", "Бруски тёплые от батареи, если подержать в ладонях. Вкуса нет, но мы жуём медленно, как будто есть.")

    $ say_line(None, "ration/ch5:d93e2b87b1", "Тепло держится восемь часов. Потом гаснет лампа, и мы закрываем коридор.")

    $ say_line(None, "ration/ch5:e232763a82", "В коридоре становится тише, чем было. Я не знал, что тишина тоже отнимает тепло.")

    $ say_line(None, "ration/ch5:45166cf22b", "Мы спим по очереди, чтобы не спать всем сразу. Тэсс будит меня за плечо, ровно через четыре часа.")

    $ say_line(None, "ration/ch5:46ae6419f9", "Она сидит рядом и смотрит на пустой экран, на котором ничего нет и не будет.")

    $ say_line(tess, "ration/ch5:b76ba77985", "Мы бы всё равно не успели.")

    $ say_line(None, "ration/ch5:a30458f568", "Мусорный буксир подбирает нас через одиннадцать суток — он идёт за обломками, а не за нами.")

    $ rt_ending = "drift"
    hide screen rt_comms

    return
