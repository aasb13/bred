## Глава четвёртая. Школа.
##
## Задача главы: дать группе надежду на людей — и отнять её. Выжившие живы, но
## закрыты. Дайти ломается, шумит, и его шум чуть не стоит всем жизни; он же
## потом держит дверь. Хината становится заметно хуже.

label fw_chapter_four:

    $ save_name = "Ночь фейерверков — гл. 4"
    $ fw_music("tension", fade=2.0)

    $ say_line(centered, "fireworks/ch4:363a92dd37", "{font=fonts/NotoSerif-Regular.ttf}{size=+26}{color=#d8c9a0}Глава четвёртая{/color}{/size}\n{size=+6}Школа{/size}{/font}")

    scene bg fw school corridor
    with Dissolve(1.2)

    $ say_line(None, "fireworks/ch4:6e0e8e6bf3", "В школе было светлее, чем на улице. Луна шла через высокие окна и ложилась на пол длинными белыми полосами.")

    $ say_line(None, "fireworks/ch4:42f9c2e48c", "Мы шли по этим полосам и старались не наступать на них. Это было бессмысленно, и все это понимали.")

    $ say_line(None, "fireworks/ch4:029e78deef", "В коридоре пахло мелом, мокрой тряпкой и чьими-то кроссовками — так пахнет здесь всегда. Только теперь к этому прибавилось что-то ещё. Сладковатое.")
    $ say_line(None, "fireworks/ch4:a9dd8f3e24", "Мио втянула нос и ничего не сказала. Это было хуже, чем если бы сказала.")

    $ say_line(None, "fireworks/ch4:3b4b41c71b", "Мы прошли мимо раздевалок. На полу лежала одна пара сандалий, аккуратно поставленная, носками к стене.")

    $ say_line(None, "fireworks/ch4:669c04e8b2", "Кто-то снял их и поставил ровно, как учили в первом классе, и ушёл босиком.")

    $ say_line(None, "fireworks/ch4:fe692b22b5", "Я запомнил цвет. Синий.")

    show daichi sad at fw_right
    with dissolve

    $ say_line(daichi, "fireworks/ch4:031d8b81e2", "Я тут однажды на спор залез на крышу спортзала.")
    $ say_line(kaede, "fireworks/ch4:c89b531bbd", "Я знаю. Мне потом писали объяснительную.")
    $ say_line(daichi, "fireworks/ch4:99d07b62bb", "Ты написала её за меня.")
    $ say_line(kaede, "fireworks/ch4:00e587686d", "Я написала её вместо тебя. Это разные вещи.")

    $ say_line(None, "fireworks/ch4:3139a1c3c7", "Он засмеялся — тихо, в кулак.")

    $ say_line(daichi, "fireworks/ch4:920ca0639f", "Знаешь, что самое обидное? Я тогда думал, что это будет лучший день в школе.")
    $ say_line(daichi, "fireworks/ch4:de1eefb387", "А сейчас иду по этому коридору и понимаю, что это правда был лучший день.")

    hide daichi
    with dissolve

    show daichi neutral at fw_right
    with dissolve

    $ say_line(daichi, "fireworks/ch4:4c587b2d5f", "Я тут учился четыре года.")
    $ say_line(ren, "fireworks/ch4:a02fdeffb5", "Ты тут до сих пор учишься.")
    $ say_line(daichi, "fireworks/ch4:2c735a58a3", "Я имею в виду, я тут выжил четыре года. Считай, подготовка.")

    $ say_line(None, "fireworks/ch4:d93b61ae85", "Он говорил тихо, но всё равно громче всех. У Дайти не было тихого голоса — только громкий и «громкий, но он думает, что тихий».")

    hide daichi
    with dissolve

    $ say_line(None, "fireworks/ch4:ed246af360", "Мы прошли мимо класса, в котором я учился три года.")

    $ say_line(None, "fireworks/ch4:d925728134", "Дверь была открыта. Внутри стояли столы, ровно, как всегда, и на доске было написано расписание на завтра — которое уже наступило.")

    $ say_line(None, "fireworks/ch4:0dad3d05bb", "Я знал, что в третьем ряду у окна моё место. Знал, что на подоконнике остался след от того, как я однажды прижался лбом к стеклу.")

    $ say_line(None, "fireworks/ch4:d293bcd7ee", "Мне стало важно, чтобы этот след был на месте.")

    $ say_line(None, "fireworks/ch4:16067c2abf", "Я не стал смотреть.")

    show kaede neutral at fw_left
    with dissolve

    $ say_line(kaede, "fireworks/ch4:866ce528ea", "Стой.")

    $ say_line(None, "fireworks/ch4:f4157a2270", "Она подняла руку. Мы остановились.")

    $ say_line(kaede, "fireworks/ch4:d80741c4cd", "Свет. Из-под двери спортзала.")

    $ say_line(None, "fireworks/ch4:d17cf87ed3", "Я посмотрел. В конце коридора, за поворотом, на полу лежала тонкая жёлтая полоса.")

    show mio neutral at fw_center
    with dissolve

    $ say_line(mio, "fireworks/ch4:0516f2c008", "Там люди.")
    $ say_line(kaede, "fireworks/ch4:58c206318b", "Как ты…")
    $ say_line(mio, "fireworks/ch4:90e1adc993", "Они разговаривают. Очень тихо. Но там точно больше трёх.")

    $ say_line(None, "fireworks/ch4:75481c6e41", "Каэдэ долго смотрела на неё.")

    $ say_line(kaede, "fireworks/ch4:595331964d", "Мио. Ты всегда так слышала?")
    $ say_line(mio, "fireworks/ch4:a18114ae27", "Я всегда так слышу. Просто раньше это было неважно.")

    hide mio
    hide kaede
    with dissolve

    scene bg fw gym
    with Dissolve(1.0)

    $ say_line(None, "fireworks/ch4:5220283f84", "Дверь спортзала была железная, с сетчатым окошком на уровне лица. За ней горел свет — тусклый, аварийный, но настоящий.")

    $ say_line(None, "fireworks/ch4:938879497e", "И за ней были люди.")

    scene cg fw gym door
    with Dissolve(1.0)

    $ say_line(None, "fireworks/ch4:2d824f1452", "Их было восемь или девять. Учитель физкультуры Такэда, три девочки из параллельного класса, кто-то ещё в глубине. Они сидели на полу вокруг фонаря, поставленного на перевёрнутое ведро.")

    $ say_line(None, "fireworks/ch4:45c1ad72b3", "Они увидели нас через сетку. И ничего не сделали.")

    scene bg fw gym
    with Dissolve(0.8)

    show kaede neutral at fw_left
    with dissolve

    $ say_line(kaede, "fireworks/ch4:964a00cc27", "Такэда-сэнсэй. Это Мидзуки, третий класс. Нас пятеро, мы не ранены.")

    $ say_line(None, "fireworks/ch4:07820327e8", "Пауза.")

    $ say_line(teacher, "fireworks/ch4:6784601689", "Я вас вижу, Мидзуки.")
    $ say_line(kaede, "fireworks/ch4:3578982eac", "Откройте дверь.")
    $ say_line(teacher, "fireworks/ch4:5d991394c6", "Не могу.")

    show daichi angry at fw_right
    with dissolve

    $ say_line(daichi, "fireworks/ch4:64d98cc390", "В смысле не можете?!")
    $ say_line(kaede, "fireworks/ch4:12adb6482b", "Тихо.")

    $ say_line(teacher, "fireworks/ch4:8ec61c8a8e", "Если я открою, будет звук. Если вы зайдёте, вы принесёте то, что идёт за вами.")
    $ say_line(kaede, "fireworks/ch4:5b428caa65", "За нами никто не идёт.")
    $ say_line(teacher, "fireworks/ch4:0e82c1de7d", "Все так говорят.")

    $ say_line(kaede, "fireworks/ch4:b61d5d8572", "Сэнсэй. Сколько вас?")
    $ say_line(teacher, "fireworks/ch4:c91cab0b28", "Девять.")
    $ say_line(kaede, "fireworks/ch4:3691075108", "Вода есть?")
    $ say_line(teacher, "fireworks/ch4:7cdae21fe3", "Есть.")
    $ say_line(kaede, "fireworks/ch4:29d75e2ec2", "У нас нет. И у нас ребёнок десяти лет.")

    $ say_line(None, "fireworks/ch4:07820327e8", "Пауза.")

    $ say_line(teacher, "fireworks/ch4:5cd88750eb", "Мне очень жаль.")
    $ say_line(kaede, "fireworks/ch4:806f7bd80b", "Вы не понимаете. Я не прошу пустить нас навсегда. Я прошу двадцать минут.")
    $ say_line(teacher, "fireworks/ch4:c87f7797af", "Двадцать минут — это звук.")
    $ say_line(kaede, "fireworks/ch4:a9b6460676", "Двадцать минут — это мы уходим, а вы остаётесь при своих дверях.")
    $ say_line(teacher, "fireworks/ch4:9aa26892bc", "Мидзуки. Я учил тебя три года. Ты всегда была права, и тебя за это не любили.")
    $ say_line(teacher, "fireworks/ch4:67fb264db7", "Сейчас ты тоже права. И я всё равно не открою.")

    $ say_line(None, "fireworks/ch4:e140e15d80", "Я видел его лицо через сетку. Он не был трусом. Он был человеком, который уже принял решение и теперь держится за него, потому что если отпустит — развалится.")

    $ say_line(daichi, "fireworks/ch4:e72117d37b", "Там снаружи дети!")
    $ say_line(teacher, "fireworks/ch4:4c769d18e9", "Здесь тоже дети, Ичиносэ.")

    $ say_line(None, "fireworks/ch4:28d02467c1", "За дверью кто-то сказал тихо, торопливо:")

    $ say_line(someone, "fireworks/ch4:b2cebbe1ae", "Пустите их, там же Мидзуки-сан, я её знаю, она из…")
    $ say_line(teacher, "fireworks/ch4:4ebe793b37", "Тише.")
    $ say_line(someone, "fireworks/ch4:6cef80da54", "Там же всего пятеро, они не…")
    $ say_line(teacher, "fireworks/ch4:c05551a0b1", "ТИШЕ.")

    $ say_line(None, "fireworks/ch4:d725f1e06a", "Это «тише» было громче, чем весь наш разговор.")

    $ say_line(None, "fireworks/ch4:6f9b376573", "Дайти ударил по двери.")

    $ fw_sfx("door", volume=1.0)

    $ say_line(None, "fireworks/ch4:13e7017113", "Один раз. Кулаком. Железо сказало «бум», и звук ушёл по коридору.")

    kaede angry "ДАЙТИ!"

    $ say_line(None, "fireworks/ch4:8f4c0daf14", "И в дальнем конце коридора, у лестницы, что-то ответило.")

    $ say_line(None, "fireworks/ch4:648584dfb4", "Шаг. Потом ещё один.")

    scene bg fw school corridor
    with Dissolve(0.2)

    show mio sad at fw_center
    with dissolve

    $ say_line(mio, "fireworks/ch4:42e0f1511b", "Идут. Много.")

    show kaede angry at fw_left
    with dissolve

    $ say_line(kaede, "fireworks/ch4:59af8f757f", "Класс. Третий справа. Живо.")

    $ say_line(None, "fireworks/ch4:dbb851d2cd", "Мы побежали. Не громко — быстро и на носках, и это самое трудное, что можно делать в темноте.")

    hide mio
    hide kaede
    with dissolve

    scene bg fw school corridor
    with Dissolve(0.3)

    $ say_line(None, "fireworks/ch4:67bc8aa6a4", "Третий класс справа. Дверь открыта. Мы влетели внутрь, и Каэдэ закрыла её — тихо, придержав язычок замка ладонью.")

    $ say_line(None, "fireworks/ch4:6b83849d26", "Мы легли на пол под окнами.")

    pause 2.0

    $ say_line(None, "fireworks/ch4:f39bef1929", "Они прошли мимо. Я считал: шесть. Семь. Восемь.")

    $ say_line(None, "fireworks/ch4:a5463c4407", "Один остановился у нашей двери. Постоял. Пошёл дальше.")

    $ say_line(None, "fireworks/ch4:42e7f67915", "Потом всё стихло, и за стеной, в спортзале, стало слышно, как кто-то плачет — очень тихо, с зажатым ртом.")

    $ say_line(None, "fireworks/ch4:742b78bd4c", "Я подошёл к двери класса и прислушался. Через стену, через спортзал, через двадцать метров бетона — плач.")

    $ say_line(None, "fireworks/ch4:bd73aebfb9", "Он был не такой, как плач ребёнка. Так плачут люди, которые очень стараются не плакать и не справляются.")

    $ say_line(None, "fireworks/ch4:9e61728212", "Я запомнил его. Не хотел, но запомнил.")

    $ say_line(None, "fireworks/ch4:3222fd4c48", "И запомнил, что мы уходили, а он продолжался.")

    pause 1.5

    show daichi sad at fw_right
    with dissolve

    $ say_line(daichi, "fireworks/ch4:26e08657a0", "…Они нас слышали.")
    $ say_line(kaede, "fireworks/ch4:a58f2b2884", "Да.")
    $ say_line(daichi, "fireworks/ch4:06fca3ba6b", "Они слышали, что мы здесь. И ничего не сделали.")
    $ say_line(kaede, "fireworks/ch4:a58f2b2884", "Да.")

    $ say_line(None, "fireworks/ch4:4c9ede61f5", "Он сел на пол и очень долго ничего не говорил.")

    hide daichi
    with dissolve

    show hinata pale at fw_left
    with dissolve

    $ say_line(None, "fireworks/ch4:67ce059bf0", "Хината сидела у стены и держала левую руку на весу, как будто она болела.")

    $ say_line(ren, "fireworks/ch4:6749bb6ef9", "Покажи.")
    $ say_line(hinata, "fireworks/ch4:85ad7b6e77", "Рен…")
    $ say_line(ren, "fireworks/ch4:d9e35329ad", "Покажи, я прошу.")

    $ say_line(None, "fireworks/ch4:451b529c65", "Она посмотрела на меня. В лунном свете было видно, что она серая. Не бледная — серая, как бумага.")

    $ say_line(hinata, "fireworks/ch4:4f7763cdd5", "Не здесь.")
    $ say_line(ren, "fireworks/ch4:b6a95e92e9", "Что?")
    $ say_line(hinata, "fireworks/ch4:046b8eee7f", "Не здесь. Не сейчас. Я скажу. Только не здесь.")

    $ say_line(None, "fireworks/ch4:a239a0ee1a", "Я кивнул. Больше сделать было нечего.")

    hide hinata
    with dissolve

    $ say_line(None, "fireworks/ch4:83594efb98", "Мы вышли через окно первого этажа. Дайти шёл последним.")

    scene bg fw school night
    with Dissolve(1.0)

    $ say_line(None, "fireworks/ch4:cba9f846f8", "Он спрыгнул и придержал раму, чтобы она не хлопнула. Потом постоял секунду, глядя на тёмное здание.")

    show daichi serious at fw_center
    with dissolve

    $ say_line(daichi, "fireworks/ch4:d958b4af59", "Я думал, в школе будет… не знаю. Как в кино. Что кто-то откроет дверь.")

    show kaede neutral at fw_left
    with dissolve

    $ say_line(kaede, "fireworks/ch4:3f7373422e", "В кино дверь открывают, чтобы ты вошёл и увидел, что там страшно. Здесь дверь держат закрытой, потому что страшно снаружи.")
    $ say_line(daichi, "fireworks/ch4:2c999a6695", "Это хуже.")
    $ say_line(kaede, "fireworks/ch4:d5dff7e848", "Это честнее.")

    $ say_line(None, "fireworks/ch4:320e1d6561", "Она поправила очки. Стекло было треснуто — я не заметил когда.")

    $ say_line(ren, "fireworks/ch4:b576ed7332", "У тебя очки.")
    $ say_line(kaede, "fireworks/ch4:4b03514ff8", "Знаю.")
    $ say_line(ren, "fireworks/ch4:fd1361848b", "Когда?")
    $ say_line(kaede, "fireworks/ch4:a6308828c2", "В комбини. Когда дверь дёрнулась.")
    $ say_line(ren, "fireworks/ch4:b77282acdc", "Ты ничего не сказала.")
    $ say_line(kaede, "fireworks/ch4:b1325c16cf", "А что бы это изменило?")

    $ say_line(None, "fireworks/ch4:8ff0ebddc1", "Она пошла вперёд. За весь вечер она ни разу не спросила, как дела у кого-то другого. И ни разу не ошиблась.")

    hide daichi
    hide kaede
    with dissolve

    $ say_line(None, "fireworks/ch4:e96bab0e69", "Мы обошли школу с тыла и вышли на дорогу за пробкой, как она и обещала.")

    $ say_line(None, "fireworks/ch4:b338db0217", "И увидели тоннель.")

    return
