## Глава третья. Попадание.
##
## Задача главы: обычное утро в рубке, удар, вторая половина отходит, голос Пела
## по радио и первое число — сорок минут. Сайя уходит к обшивке.
## Экран rt_comms остаётся включённым: его двигают в главе четвёртой.

label rt_ch3:

    $ save_name = "Рацион — гл. 3"
    $ rt_hum(True, fade=3.0)
    $ rt_music("hull", fade=6.0)

    scene bg rt bridge
    with dissolve

    $ say_line(None, "ration/ch3:0fc390eb5b", "Третьи сутки мы идём по одной полосе. С начала и до конца — ни одного поворота.")
    $ say_line(None, "ration/ch3:185e057bd3", "Мне это нравится. Прямая — единственное место, где не надо ничего решать.")

    show rt tess neutral at rt_right
    with dissolve

    $ say_line(None, "ration/ch3:0c814ccc8d", "Тэсс сидит в правом кресле, как в своём. Ноги на перекладине, руки на коленях, глаза на полосу.")
    $ say_line(None, "ration/ch3:ad0a6b9f2c", "Она ведёт её так, будто это двухсотое плечо. Оно и есть двухсотое.")

    $ say_line(jorn, "ration/ch3:52e88d5e7d", "Сколько нам ещё?")
    $ say_line(tess, "ration/ch3:72f30250b7", "Двадцать шесть часов. Если ничего не сломается.")
    $ say_line(jorn, "ration/ch3:b79746a72b", "А если сломается?")
    $ say_line(tess, "ration/ch3:370d1bc909", "Тогда двадцать семь.")

    show rt pel warm at rt_left
    with dissolve

    $ say_line(None, "ration/ch3:7f816cddf2", "Пел стоит у переборки с банкой в руке и ест стоя, потому что сидеть ему скучно.")
    $ say_line(pel, "ration/ch3:57dc34f971", "Рацион номер четыре. Вкус — как у коробки, в которой он лежал.")
    $ say_line(jorn, "ration/ch3:a41a2178f0", "Это шахтёрам на Керн-4.")
    $ say_line(pel, "ration/ch3:60bf4ebe4a", "Значит, у шахтёров будет очень честная еда.")

    show rt saya warm at rt_center
    with dissolve

    $ say_line(saya, "ration/ch3:b89dffa52b", "Он вчера съел две.")
    $ say_line(pel, "ration/ch3:6a8e5365a0", "Я проверял партию. Это работа.")
    $ say_line(saya, "ration/ch3:4722c40681", "Это была вторая банка за час.")
    $ say_line(pel, "ration/ch3:83f1eab37b", "Проверка была тщательная.")

    $ say_line(None, "ration/ch3:df1eee5cd8", "Сайя сидит на подлокотнике моего кресла. Она первый раз в таком полёте и всё ещё смотрит в окно, а не на приборы.")
    $ say_line(None, "ration/ch3:b6386c84d8", "Кружка приклеена к панели изолентой в двух местах. Изоленту наклеил я вчера, чтобы не искать её по всей рубке.")

    $ say_line(tess, "ration/ch3:9b3e622619", "Вчера сканер поймал мусор.")
    $ say_line(pel, "ration/ch3:5d7cf5c696", "И?")
    $ say_line(tess, "ration/ch3:d1da556a06", "И сегодня пусто.")
    $ say_line(pel, "ration/ch3:05f2812620", "Значит, мусор улетел.")
    $ say_line(tess, "ration/ch3:5633afc746", "Значит, мусор улетел.")

    $ say_line(None, "ration/ch3:723fa7fb4b", "Она повторила это ровно. Так складывают вещь и закрывают крышку.")
    $ say_line(None, "ration/ch3:8d8eb788f1", "Тэсс не любит участки, где на карте пусто. Она не объясняет почему, и я давно перестал спрашивать.")
    $ say_line(None, "ration/ch3:4535b9fb64", "У неё в этой полосе двести плеч и одна история, которую она рассказывает только после второй кружки.")

    $ say_line(saya, "ration/ch3:d876fa04a9", "А на Керн-4 что?")
    $ say_line(jorn, "ration/ch3:1daa2f362c", "Станция. Столовая, шахты, шестьсот человек.")
    $ say_line(saya, "ration/ch3:b1e4f11e0b", "Мы там будем сутки?")
    $ say_line(jorn, "ration/ch3:bdf47477fc", "Сутки. Потом обратно.")
    $ say_line(pel, "ration/ch3:6ae40095ee", "Обратно — это другая история. В порту нас ждёт один человек. Ждёт три месяца.")
    $ say_line(jorn, "ration/ch3:bdc2d11e26", "Он ждёт не нас, а запчасти.")
    $ say_line(pel, "ration/ch3:4e5fa36625", "Он ждёт запчасти с надеждой, что они придут в форме людей.")

    $ say_line(saya, "ration/ch3:2510242ebc", "Пел, ты посуду помыл?")
    $ say_line(pel, "ration/ch3:a473623ca4", "Помыл три тарелки.")
    $ say_line(saya, "ration/ch3:70adb48382", "Нас четверо.")
    $ say_line(pel, "ration/ch3:b6092f2cb8", "Одну я помыл дважды.")

    $ say_line(None, "ration/ch3:e6cd7a0af3", "Я не спросил, что Тэсс об этом думает. Я писал бумаги на станцию и хотел кофе.")
    $ say_line(None, "ration/ch3:10f4c1dc7e", "Сайя смотрит в окно. Я смотрю на неё и на полосу и прикидываю, что напишу в отчёте, если всё будет хорошо.")

    $ rt_sfx("impact", volume=1.0)
    $ rt_hum(False, fade=1.0)
    $ rt_music(None, fade=1.0)

    $ rt_sfx("rockfall", volume=0.7)
    $ say_line(None, "ration/ch3:85e49761b5", "Звук приходит раньше света, и не сразу: волной — сначала удар в левый борт, потом через трюм, потом уже в корму, и в корме что-то перестаёт держать.")

    show cg rt impact
    with Fade(0.12, 0.22, 0.90, color="#ffffff")

    $ say_line(None, "ration/ch3:25308d233f", "Вспышка у левого борта. Не огонь — свет, белый и плоский, как экран на полной яркости.")
    $ say_line(None, "ration/ch3:fda156ddbd", "Потом металл делает то, чего металл делать не должен.")
    $ say_line(None, "ration/ch3:c81af9c447", "Он не лопается пополам, как в кино. Сто восемьдесят метров — это слишком много, чтобы разойтись одним движением: он рвётся по одному шпангоуту, и каждый следующий отдаётся в палубе под ногами.")

    scene bg rt wreck
    with dissolve

    $ say_line(None, "ration/ch3:d063133551", "Кормовая камера показывает то, что снаружи, и я вижу это раньше, чем понимаю.")
    $ say_line(None, "ration/ch3:4c8da56cd5", "Наша корма уходит. Девяносто метров из ста восьмидесяти, боком, медленно, как лодка от причала, и она всё ещё поворачивается вокруг того, чего у неё больше нет.")
    $ say_line(None, "ration/ch3:aa3c0c71f4", "Между нами и ей — пустота и немного искр.")

    with vpunch

    $ say_line(None, "ration/ch3:ac1d7656df", "Потом падает свет.")
    $ say_line(None, "ration/ch3:f7b189ee6d", "Я не помню, как оказался на полу. Помню запах — горячая изоляция и кофе.")
    $ say_line(None, "ration/ch3:e992287bc3", "И то, что первым делом проверил, на месте ли мои ноги.")

    scene bg rt corridor
    with Dissolve(0.6)

    $ rt_music(None, fade=1.5)

    $ say_line(None, "ration/ch3:077ac275f5", "Гул кончился.")
    $ say_line(None, "ration/ch3:0e9b6d2cf4", "Он шёл под нами все трое суток, и я перестал его слышать. Теперь слышно, как я дышу.")
    $ say_line(None, "ration/ch3:9067e18c7a", "И как где-то капает.")

    show rt saya guarded at rt_left
    with dissolve

    $ say_line(saya, "ration/ch3:dcb1b34616", "Йорн. Ты целый?")
    $ say_line(jorn, "ration/ch3:05fc588805", "Целый.")
    $ say_line(saya, "ration/ch3:1a78e5c034", "У тебя кровь на рукаве.")
    $ say_line(jorn, "ration/ch3:4aa068a3d9", "Это кофе. Кружка отвалилась.")
    $ say_line(saya, "ration/ch3:a5dd3ef192", "Тогда вставай, кофейный.")

    $ say_line(None, "ration/ch3:7a59eaf517", "Она подаёт мне руку. Ладонь у неё сухая и горячая, как всегда.")

    show rt tess neutral at rt_right
    with dissolve

    $ say_line(tess, "ration/ch3:a0ff3f55b6", "Корма отошла.")
    $ say_line(jorn, "ration/ch3:b7020b9f94", "С Пел.")
    $ say_line(tess, "ration/ch3:a0509180cb", "С Пел.")

    $ say_line(None, "ration/ch3:5b67422eec", "Тэсс говорит это так, будто называет цифру, а не беду.")

    $ rt_sfx("radio")

    $ say_line(radio_voice, "ration/ch3:09049cc36f", "Слышу вас. Плохо, но слышу.")

    $ say_line(jorn, "ration/ch3:496605fbdc", "Пел. Ты целый?")
    $ rt_sfx("radio")
    $ say_line(radio_voice, "ration/ch3:667c62886b", "Целый. Сижу в темноте на чьих-то ящиках. Довольно удобно, если честно.")
    $ rt_sfx("radio")
    $ say_line(radio_voice, "ration/ch3:d30048401a", "У вас там свет выключили? У меня тоже. Это считается равенством.")

    $ say_line(None, "ration/ch3:a35be276af", "Он шутит. Я это слышу и ничего не могу с этим сделать.")
    $ say_line(None, "ration/ch3:d9a611b5f3", "Из коридора пахнет пылью и чем-то ещё, от чего щиплет в горле. Я дышу через рукав, как учили на погрузке.")

    $ say_line(None, "ration/ch3:5a34482a10", "Я иду по коридору до конца, где раньше была переборка, а теперь ничего нет.")
    $ say_line(None, "ration/ch3:e1847ab647", "Оттуда далеко видно внутрь кормы. Она открыта с нашей стороны, как ящик без крышки.")

    scene bg rt aft
    with dissolve

    $ say_line(None, "ration/ch3:e6814526b8", "Кабели вырваны и висят. Искры падают на пол и гаснут. Аварийный свет один, у самого края, и от него всё кажется чужим.")
    $ say_line(None, "ration/ch3:6e2a3dbf3e", "Пела там нет. Есть его отсек — тёмный и пустой, — и есть его голос, который идёт по рации с шипением.")
    $ say_line(None, "ration/ch3:71026d1b9a", "От разрыва тянет холодом. Это чувствуется пальцами, а не приборами.")

    $ rt_sfx("radio")
    $ say_line(radio_voice, "ration/ch3:ff6a7066d3", "Йорн. Ты у разрыва стоишь?")
    $ say_line(jorn, "ration/ch3:6a6b265d5b", "Стою.")
    $ rt_sfx("radio")
    $ say_line(radio_voice, "ration/ch3:608807de4c", "Не стой. Оттуда видно мой беспорядок, а я его не убирал.")

    scene bg rt bridge
    with dissolve

    $ say_line(None, "ration/ch3:66204554d4", "Я возвращаюсь к пульту и пробую запустить привод — так поступают все, когда не знают, что ещё сделать.")
    $ say_line(None, "ration/ch3:cf383372da", "Кнопка под пальцем нажимается легко. Она нажимается в пустоту.")

    $ say_line(jorn, "ration/ch3:17ef5451aa", "Я пытаюсь запустить привод.")
    $ rt_sfx("radio")
    $ say_line(radio_voice, "ration/ch3:fa928a8fd9", "Мышь не любит, когда её будят.")
    $ say_line(jorn, "ration/ch3:80e959f323", "Пел.")
    $ rt_sfx("radio")
    $ say_line(radio_voice, "ration/ch3:ff7011f32f", "Её тут нет, Йорн. Привод в корме. Ты сидишь в передней половине пустого корабля, и из удобств у тебя кресла и кружка.")

    $ say_line(None, "ration/ch3:928972a200", "Я убираю палец с кнопки. В рубке становится тихо, и тишина эта тяжелее прежней.")

    $ rt_sfx("radio")
    $ say_line(radio_voice, "ration/ch3:e67137ecef", "Ладно. Считаем, пока вы можете слушать.")
    $ rt_sfx("radio")
    $ say_line(radio_voice, "ration/ch3:419bcbe47c", "Воздуха у меня сорок минут.")
    $ say_line(None, "ration/ch3:7d3e9c156b", "Это не запас корабля. Корабль в оторванной корме держит давление на честном слове, и воздух Пел носит с собой — в баллоне, за спиной, вместе с фонарём.")

    $ say_line(None, "ration/ch3:4a3c4c3312", "Это звучит как цифра в накладной.")

    show screen rt_comms(40)

    $ say_line(None, "ration/ch3:e05468105e", "Сорок. В углу экрана загорается строка, мелкая и аккуратная, как объявление в порту.")
    $ say_line(None, "ration/ch3:1e4fa6ea46", "Пел сказал это тем же голосом, каким говорил про банку рациона. Я тогда решил, что он нас пугает цифрой.")

    show rt tess neutral at rt_right
    with dissolve

    $ say_line(tess, "ration/ch3:be5967eb04", "Если не тратить лишнего.")
    $ rt_sfx("radio")
    $ say_line(radio_voice, "ration/ch3:c5bbc72141", "Тэсс, я и не тратил. Я тут сижу и не дышу.")

    $ say_line(None, "ration/ch3:8bf9d3b5ef", "Тэсс не отвечает. Она смотрит на строку в углу ровно столько, сколько нужно, чтобы запомнить, и отворачивается.")

    show rt saya guarded at rt_left
    with dissolve

    $ say_line(saya, "ration/ch3:3a727504cd", "Мне надо к обшивке.")
    $ say_line(jorn, "ration/ch3:679da34599", "Сайя.")
    $ say_line(saya, "ration/ch3:88ca78ec41", "По левому борту трещина по шву, я её видела на экране. До утра она разойдётся.")
    $ say_line(jorn, "ration/ch3:a32c907d3d", "Ты слышала, что он сказал.")
    $ say_line(saya, "ration/ch3:b666337e0e", "Слышала. Он сказал про себя, а не про нас.")

    $ say_line(None, "ration/ch3:804560dfc8", "Она уже достаёт из-под сиденья сумку, и в ней стучит железо.")
    $ say_line(None, "ration/ch3:659e54e024", "Ожоги на руках старые, мелкие. Она ими не трясёт, а держит ключ и смотрит на меня.")

    $ rt_sfx("radio")
    $ say_line(radio_voice, "ration/ch3:38a5c200dd", "Сайя. Не лезь наружу одна.")

    $ say_line(saya, "ration/ch3:4be5cb3dc4", "Я не одна. Я с ключом.")

    $ say_line(None, "ration/ch3:5958c48dda", "Я говорю ей в спину, что наружу — не дольше часа. Она поднимает руку, не оборачиваясь.")

    scene bg rt bridge
    with dissolve

    $ say_line(None, "ration/ch3:aec61efda6", "Она уходит, и лампа в коридоре качает её тень по трубам.")
    $ say_line(None, "ration/ch3:3ad48bbdd1", "В рубке остаётся Тэсс, кресло с прямой спиной и кнопка привода, которая нажимается в пустоту.")

    $ say_line(None, "ration/ch3:10fe882ef2", "В углу висит «воздух 40 мин». Строка не мигает и не гаснет. Она просто есть.")
    $ say_line(None, "ration/ch3:390f38e8cc", "И где-то за разрывом Пел сидит на чужих ящиках и считает.")

    $ rt_music("adrift", fade=8.0, volume=0.50)

    return
