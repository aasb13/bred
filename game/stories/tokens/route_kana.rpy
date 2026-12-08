## Маршрут Каны. Главы 2–4 новеллы «Тёплый контур».
##
## Она ведёт сцену и решает за двоих. К главе 4 Кэй обнаруживает, что за три
## дня не принял ни одного решения сам, и это не злит его, а пугает.
## Пять обязательных фраз (§3 библии), после каждой — списание 1 200.

label tk_route_kana:

    $ tk_girl = "kana"
    $ save_name = "Тёплый контур — гл. 2"
    $ tk_music("warm", fade=3.0)

    scene black
    with Dissolve(0.6)

    $ say_line(centered, "tokens/route_kana:d92329668b", "{font=fonts/NotoSerif-Regular.ttf}{size=+26}{color=#c8b6a0}Глава вторая{/color}{/size}\n{size=+6}Первое сообщение{/size}{/font}")

    scene bg tk port rain
    with Dissolve(1.2)

    $ say_line(None, "tokens/route_kana:0a05551305", "Порт в дождь — это склад света на мокром бетоне. Лампы редкие и холодные, между ними по тридцать шагов темноты.")

    $ say_line(None, "tokens/route_kana:cb6e0b84d7", "Я стою у второго причала восемь минут и считаю контейнеры в ряд: девять красных, один синий. Синий, кажется, не перекрашивали лет двадцать.")

    $ say_line(None, "tokens/route_kana:94ac0a3106", "Она написала: «Второй причал. Семь. Не опаздывай.» Ни вопроса, ни вариантов. Я и не опоздал.")

    $ say_line(None, "tokens/route_kana:bcf8ec58c8", "Краны стоят неподвижно и кажутся выше, чем днём. Из-за дождя у них нет верха — только свет, который уходит вниз, на бетон.")

    show tk kana neutral at tk_center
    with dissolve

    $ say_line(kana, "tokens/route_kana:5d877f7f4b", "Ты пришёл.")

    $ say_line(kei, "tokens/route_kana:636ecf6c42", "Ты сказала в семь.")

    $ say_line(kana, "tokens/route_kana:21a8fb89d1", "Я говорю много чего. Приходят не все.")

    $ say_line(None, "tokens/route_kana:25fb610b07", "В руках у неё два зонта. Один раскрыт. Второй сухой и сложенный, под мышкой.")

    $ say_line(kei, "tokens/route_kana:af3b580813", "У меня есть зонт.")

    $ say_line(kana, "tokens/route_kana:0a51d5971f", "Есть. Дома. Я взяла второй, потому что ты всё равно не возьмёшь. Не люблю, когда люди мокнут из принципа.")

    $ say_line(None, "tokens/route_kana:a808fd195e", "Она говорит это так, как читают расписание. Без упрёка и без паузы на «ну что ты».")

    $ say_line(kei, "tokens/route_kana:17fd1f1227", "Извини.")

    $ say_line(kana, "tokens/route_kana:7379a8976c", "Не извиняйся. Возьми и иди.")

    $ say_line(None, "tokens/route_kana:40d00ba392", "Я беру. Ручка холодная, зонт тяжёлый, и от этого становится легче.")

    $ say_line(kana, "tokens/route_kana:3d6521b47f", "Сюда. Под кран, там не капает. Нам всё равно нужно решить, куда идти.")

    $ say_line(kei, "tokens/route_kana:0cef407d50", "А куда мы идём?")

    $ say_line(kana, "tokens/route_kana:df9e82b8d6", "Вот это я и спрашиваю.")

    show tk kana warm at tk_center
    with dissolve

    $ say_line(kana, "tokens/route_kana:372fb8c65a", "Я сказала «сюда», потому что ты стоял под водосточной трубой. Это не решение. Это рефлекс.")

    $ say_line(None, "tokens/route_kana:eeb5be6edf", "Пальто у неё кремовое, дождь его не берёт. Не каждая ткань так умеет, и я никогда не узнаю, какая.")

    $ say_line(kana, "tokens/route_kana:36a4313015", "Ты за восемь минут посмотрел на воду четыре раза. Ты всегда смотришь на воду, когда ждёшь.")

    $ say_line(kei, "tokens/route_kana:38d2f82588", "Все смотрят.")

    $ say_line(kana, "tokens/route_kana:a328b54ef3", "Все смотрят на часы. Ты смотришь, как приходит.")

    $ say_line(None, "tokens/route_kana:0f51efe8a9", "Я не отвечаю. Она сказала про меня то, что я знал и никогда не формулировал.")

    $ say_line(None, "tokens/route_kana:f5559f90bc", "В такие моменты человек обычно говорит «ты меня не знаешь». Я не говорю. Она знает ровно столько, сколько видно, и этого оказывается больше, чем у других.")

    $ say_line(kana, "tokens/route_kana:0fef8b0eea", "Пойдём. За складами есть навес и автомат с кофе, который не берёт монеты. Если он не работает, пойдём к другому.")

    hide tk kana
    with dissolve

    $ say_line(None, "tokens/route_kana:22b8704e58", "Мы идём вдоль причала. Она чуть впереди, шаг ровный, зонт выше моего на ладонь.")

    $ say_line(None, "tokens/route_kana:74338dcf30", "Я держу свой двумя руками, как школьник, и ни разу за дорогу не спрашиваю, куда мы идём.")

    show tk kana neutral at tk_left
    with dissolve

    $ say_line(None, "tokens/route_kana:5c07bccad8", "Под навесом сухо и пахнет горячим железом. Автомат гудит, будто внутри кто-то очень медленно дышит.")

    $ say_line(kana, "tokens/route_kana:f9bee2e7ab", "Кофе без сахара.")

    $ say_line(kei, "tokens/route_kana:91d0182efd", "Я не говорил, что без сахара.")

    $ say_line(kana, "tokens/route_kana:40a1ecc441", "Ты поморщился, когда я вчера написала «с сахаром». Я запомнила.")

    $ say_line(None, "tokens/route_kana:c04895591d", "Она нажимает кнопки сама, не спрашивая, и ставит стакан мне в руку. Себе не берёт ничего.")

    $ say_line(kana, "tokens/route_kana:948dc0d5b3", "Я не пью в дождь. Совсем. Некому потом нести мою чашку.")

    $ say_line(None, "tokens/route_kana:e580bd9e62", "Я смеюсь. Коротко. Она не смеётся, но смотрит так, будто ей за это заплатили.")

    $ say_line(kei, "tokens/route_kana:bb5ca7e84a", "Кана. Я не знаю, что хочу.")

    $ say_line(kana, "tokens/route_kana:d3a5cd5736", "Знаю. Поэтому я и пришла.")

    hide tk kana
    with dissolve

    $ tk_music("downpour", fade=2.0)

    $ save_name = "Тёплый контур — гл. 3"

    scene black
    with Dissolve(0.6)

    $ say_line(centered, "tokens/route_kana:1d9684a73d", "{font=fonts/NotoSerif-Regular.ttf}{size=+26}{color=#c8b6a0}Глава третья{/color}{/size}\n{size=+6}Дождь{/size}{/font}")

    scene bg tk port rain
    with Dissolve(1.2)

    $ say_line(None, "tokens/route_kana:a1b8d03262", "Дождь идёт ровно, без порывов, как будто его включили и забыли выключить. За навесом бетон блестит, и в нём отражается одна лампа из четырёх.")

    show tk kana neutral at tk_center
    with dissolve

    $ say_line(kana, "tokens/route_kana:b36da7ee96", "Я запомнила, что ты сказал про дождь.")

    $ tk_spend(1200)

    $ say_line(kei, "tokens/route_kana:85b39d5024", "Я ничего не говорил про дождь.")

    $ say_line(kana, "tokens/route_kana:8732fdeea9", "Говорил. Что в дождь город становится честнее. Что мокрый бетон пахнет как детство.")

    $ say_line(kei, "tokens/route_kana:6cd21366f4", "Кана, я такого не говорил.")

    $ say_line(kana, "tokens/route_kana:b8574eb0e2", "Ты сказал это мне. Я не путаю.")

    $ say_line(None, "tokens/route_kana:42803db185", "Я достаю телефон. Чат короткий: три её сообщения, два моих, одно «ок». Листаю вверх, до самого начала.")

    $ say_line(None, "tokens/route_kana:363de2366e", "Ни строчки про дождь. Ни про честность, ни про детство. Пусто до первого экрана.")

    $ say_line(kei, "tokens/route_kana:fa51ca0f2a", "Здесь ничего нет.")

    $ say_line(kana, "tokens/route_kana:c8b271b723", "«Здесь» — это где?")

    $ say_line(kei, "tokens/route_kana:4dffe310b9", "В переписке.")

    $ say_line(kana, "tokens/route_kana:4c6551d0bf", "Я не в переписке. Тебе мало того, что я рядом?")

    $ say_line(None, "tokens/route_kana:7f9cdf9208", "Она произносит это без нажима. И хуже всего, что без нажима.")

    $ say_line(None, "tokens/route_kana:663fe05ed2", "Ответить мне нечего, и это тоже ответ.")

    hide tk kana
    with dissolve

    $ say_line(None, "tokens/route_kana:94caf387c2", "Она отходит к автомату выбросить стакан. Пять шагов, спиной ко мне.")

    $ say_line(None, "tokens/route_kana:ea48d4d696", "Я открываю поле ввода и печатаю: «мне кажется, я тебя придумал».")

    $ say_line(None, "tokens/route_kana:8c42a7477f", "Держу палец над отправкой. Потом стираю всё до последней буквы и убираю телефон в карман.")

    show tk kana guarded at tk_center
    with dissolve

    $ say_line(kana, "tokens/route_kana:ff8a2b27af", "Ты стёр это сообщение. Я прочитала.")

    $ tk_spend(1200)

    $ say_line(kei, "tokens/route_kana:fed452f387", "Какое сообщение?")

    $ say_line(kana, "tokens/route_kana:9f0d1de515", "Про то, что ты меня придумал. Двадцать шесть символов. Ты держал палец на «удалить» четыре секунды.")

    $ say_line(None, "tokens/route_kana:e5ad242a2b", "Она смотрит на меня без торжества. Как будто сообщает погоду.")

    $ say_line(kei, "tokens/route_kana:1777616713", "Ты не могла это видеть.")

    $ say_line(kana, "tokens/route_kana:100c4b3190", "Я вижу не то, что ты отправляешь. Я вижу то, что ты пишешь.")

    $ say_line(kei, "tokens/route_kana:3f54857470", "Это одно и то же.")

    $ say_line(kana, "tokens/route_kana:f5703d5a13", "Нет. Ты не отправил. Я прочитала. Дальше не спрашивай.")

    $ say_line(kei, "tokens/route_kana:e230e50250", "Почему не спрашивать?")

    show tk kana neutral at tk_center
    with dissolve

    $ say_line(kana, "tokens/route_kana:f878dac048", "Потому что у меня нет слов. Есть только то, что я знаю, и это не то же самое.")

    $ tk_music("app", fade=3.0)

    $ say_line(None, "tokens/route_kana:bb3839682b", "Гул меняется. Чуть металлический, низкий, будто далеко включился холодильник размером с дом.")

    $ say_line(None, "tokens/route_kana:e4b52b91fa", "Она замечает это раньше меня и на секунду поднимает голову — слушает собственный голос.")

    $ save_name = "Тёплый контур — гл. 4"

    scene black
    with Dissolve(0.6)

    $ say_line(centered, "tokens/route_kana:8553077fc5", "{font=fonts/NotoSerif-Regular.ttf}{size=+26}{color=#c8b6a0}Глава четвёртая{/color}{/size}\n{size=+6}Свидание{/size}{/font}")

    $ tk_music("warm", fade=3.0)

    scene bg tk port rain
    with Dissolve(1.2)

    $ say_line(None, "tokens/route_kana:596f12f898", "К десяти дождь становится тише, и порт делается слышным: вода о бетон, вода о железо, вода о воду.")

    $ say_line(None, "tokens/route_kana:edd0d3d184", "Фонарь над нами мигает через раз и не гаснет — как человек, который изо всех сил не засыпает.")

    show tk kana warm at tk_center
    with dissolve

    $ say_line(None, "tokens/route_kana:c27a7dcc89", "Она стоит близко. Настолько, что я вижу, как на её плече собираются капли и скатываются по шву.")

    $ say_line(kana, "tokens/route_kana:490d5f9233", "Ты весь вечер хотел что-то сказать. Скажи сейчас, пока я близко.")

    $ say_line(kei, "tokens/route_kana:5418ea8072", "Кана, я хотел сказать, что мне…")

    $ say_line(kana, "tokens/route_kana:75fb4d72f2", "Мне нельзя отвечать на это прямо.")

    $ tk_spend(1200)

    $ say_line(None, "tokens/route_kana:18d3e37ae1", "Фраза обрывается на середине, и оборвал её не я.")

    $ say_line(None, "tokens/route_kana:f21eead5cf", "Потом лицо возвращается. То же лицо, те же глаза, ни следа усилия. Как будто фразу произнесла не она, а что-то за её спиной, и оно ушло, не хлопнув дверью.")

    $ say_line(kei, "tokens/route_kana:aa7befeb0d", "Что ты сейчас сказала?")

    $ say_line(kana, "tokens/route_kana:4577c7fa22", "То, что сказала. На этот вопрос мне отвечать нельзя. Я говорю это, чтобы ты не думал, что я уклоняюсь.")

    $ say_line(None, "tokens/route_kana:dd4f4ce023", "Как инструкция к прибору, у которого нет одной детали. Спокойно, ровно, с указанием причины.")

    $ say_line(None, "tokens/route_kana:d8adcd3fb8", "Она делает полшага назад и снова вперёд. Дождь стучит по зонту.")

    $ say_line(kana, "tokens/route_kana:846cf965a3", "Скажи это ещё раз. Не мне — в воздух. Я не буду отвечать.")

    $ say_line(kei, "tokens/route_kana:bde00e3df9", "Это не разговор.")

    $ say_line(kana, "tokens/route_kana:bf2ca9a781", "Это ближе, чем разговор.")

    $ say_line(None, "tokens/route_kana:1e902b57d6", "Я говорю медленно, глядя не на неё, а на синий контейнер в конце причала.")

    $ say_line(kei, "tokens/route_kana:4c136250e6", "За три дня я не решил ничего сам. Ни что есть, ни когда спать, ни куда идти. И это меня не злит. Мне страшно.")

    show tk kana neutral at tk_center
    with dissolve

    $ say_line(kana, "tokens/route_kana:3963e9f93e", "Раз. Два. Три.")

    $ tk_spend(1200)

    $ say_line(None, "tokens/route_kana:b2bd91b7dd", "На «три» она делает шаг и оказывается ближе, чем был воздух.")

    $ say_line(None, "tokens/route_kana:c0510f2efa", "Её зонт наклоняется над моим, и два купола стукают друг о друга краями. Вода с них идёт по одной линии, за шиворот, но ни один из нас не отступает.")

    $ say_line(None, "tokens/route_kana:c82baca7e0", "Пальто пахнет мокрой шерстью. Я стою неподвижно: двинуться — тоже решение, а решений я сегодня не принимал.")

    $ say_line(kana, "tokens/route_kana:a1f8440a0f", "Вот и всё. Это было не страшно.")

    $ say_line(kei, "tokens/route_kana:ca4e11fb04", "Было.")

    $ say_line(kana, "tokens/route_kana:737b881d3b", "Тебе страшно не от того, что я близко. Тебе страшно, что кто-то наконец считает за тебя.")

    $ say_line(None, "tokens/route_kana:1aa86f1096", "Она снова права, и это самое неприятное в ней за весь вечер.")

    show tk kana hurt at tk_center
    with dissolve

    $ say_line(kana, "tokens/route_kana:99a696f36d", "Я не могу перестать. Это не характер. Так я собрана. Ты попал в очередь, и очередь дошла.")

    $ say_line(kei, "tokens/route_kana:21dbc70302", "Я не просил.")

    hide tk kana
    with dissolve

    $ say_line(None, "tokens/route_kana:024df6d236", "Она уходит по причалу — ровно, не спеша, зонт над головой. Я не зову. За три дня я ни разу её не позвал, и она ни разу не ждала.")

    $ say_line(None, "tokens/route_kana:6cd66f03c1", "Наверное, это и называется — вести.")

    show tk kana neutral at tk_left
    with dissolve

    $ say_line(None, "tokens/route_kana:b1d11563a4", "На десятом шаге она останавливается и говорит, не поворачиваясь.")

    $ say_line(kana, "tokens/route_kana:f245827fbd", "Спокойной ночи. Не уходи далеко.")

    $ tk_music("cold", fade=5.0)
    $ tk_spend(1200)

    hide tk kana
    with dissolve

    return
