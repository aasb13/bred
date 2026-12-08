## Глава пятая. Тоннель.
##
## Самая тёмная глава. Здесь вскрывается секрет Хинаты и здесь же единственная
## развилка новеллы. Выбор не меняет прохождение — он меняет только то, каким
## будет рассвет: успеют ли они на катер.

label fw_chapter_five:

    $ save_name = "Ночь фейерверков — гл. 5"
    $ fw_music("tension", fade=3.0)

    $ say_line(centered, "fireworks/ch5:d1eada1774", "{font=fonts/NotoSerif-Regular.ttf}{size=+26}{color=#d8c9a0}Глава пятая{/color}{/size}\n{size=+6}Тоннель{/size}{/font}")

    scene bg fw tunnel
    with Dissolve(1.5)

    $ say_line(None, "fireworks/ch5:3fe1411450", "Тоннель был старый, построенный ещё до того, как в Хамаду пришло шоссе. Восемьсот метров сквозь скалу, две полосы, и ни одного кармана для остановки.")

    show kaede neutral at fw_left
    with dissolve

    $ say_line(kaede, "fireworks/ch5:9f21459fcf", "Восемьсот метров. Шаг — семьдесят сантиметров. Это тысяча сто сорок шагов.")
    $ say_line(daichi, "fireworks/ch5:7ee905fa6f", "Ты правда это посчитала?")
    $ say_line(kaede, "fireworks/ch5:1071e5c94c", "Я это посчитала, пока мы шли сюда.")

    $ say_line(None, "fireworks/ch5:ab334a3727", "Внутри горела одна лампа — натриевая, у самого входа. Она давала жёлтый круг на асфальте и больше ничего.")

    show daichi sad at fw_right
    with dissolve

    $ say_line(daichi, "fireworks/ch5:76888a96ee", "Там внутри темно.")
    $ say_line(kaede, "fireworks/ch5:a58f2b2884", "Да.")
    $ say_line(daichi, "fireworks/ch5:c9ed8add16", "Совсем темно.")
    $ say_line(kaede, "fireworks/ch5:a58f2b2884", "Да.")
    $ say_line(daichi, "fireworks/ch5:a9bc54b869", "Каэдэ, я не могу идти в полной темноте. Я серьёзно. У меня… я не знаю, как это называется. Я теряюсь.")

    $ say_line(None, "fireworks/ch5:cd639f7dca", "Шутки в его голосе не было совсем, и от этого стало страшнее, чем от всего, что было за вечер.")

    hide daichi
    hide kaede
    with dissolve

    show hinata pale at fw_center
    with dissolve

    $ say_line(None, "fireworks/ch5:e75c78f8c5", "Хината села на бетонный отбойник у входа и ничего не сказала.")

    $ say_line(ren, "fireworks/ch5:c0deb64034", "Хината.")

    $ say_line(None, "fireworks/ch5:ddf8ed314e", "Она подняла голову. И я наконец увидел её лицо при настоящем свете.")

    $ say_line(None, "fireworks/ch5:950d2b1efa", "Она была серая. Губы сухие, глаза блестят слишком сильно, и на левом предплечье, под задранным рукавом, была повязка из оторванного подола — пропитанная насквозь.")

    $ say_line(ren, "fireworks/ch5:6749bb6ef9", "Покажи.")

    $ say_line(None, "fireworks/ch5:5e46d757b7", "Она посмотрела на меня. Потом на остальных. Потом размотала ткань.")

    $ say_line(None, "fireworks/ch5:a60bb57e1c", "Укус был глубокий и уже плохой. Не свежий. Часа три, может больше.")

    show kaede surprised at fw_left
    show daichi surprised at fw_right
    with dissolve

    $ say_line(daichi, "fireworks/ch5:1717088e9b", "…Хината.")
    $ say_line(kaede, "fireworks/ch5:71dc668959", "Когда.")

    $ say_line(None, "fireworks/ch5:2fa9b24ce5", "Хината ответила не сразу.")

    $ say_line(hinata, "fireworks/ch5:979b90c681", "На фестивале. За ларьками.")
    $ say_line(hinata, "fireworks/ch5:650efa2f6d", "Там правда был ребёнок. Я не соврала. Там был ребёнок, и он был… неправильный. Я подумала, что он просто испугался и упал.")
    $ say_line(hinata, "fireworks/ch5:1c8ec67c47", "Я подошла. Он схватил меня за руку и укусил. И убежал.")

    $ say_line(None, "fireworks/ch5:2648548d7d", "Она сказала это ровно, как человек, который репетировал эту фразу всю дорогу от станции.")

    $ say_line(ren, "fireworks/ch5:15ebcd44b8", "Почему ты не сказала.")

    $ say_line(None, "fireworks/ch5:180485e0b7", "Вот тут её голос сломался.")

    $ say_line(hinata, "fireworks/ch5:f641dcba94", "Потому что вы бы пошли медленнее.")
    $ say_line(hinata, "fireworks/ch5:a2a1640a85", "Или оставили бы меня. Я не хотела ни того, ни другого.")

    $ say_line(hinata, "fireworks/ch5:d67a56f368", "Можно я скажу одну вещь, и вы не будете спорить?")
    $ say_line(kaede, "fireworks/ch5:30b632f2f6", "Говори.")
    $ say_line(hinata, "fireworks/ch5:75d133ea52", "Если я начну… если станет понятно, что я уже не я — вы не будете ждать. Ни минуты. Ни «давай ещё попробуем».")

    $ say_line(None, "fireworks/ch5:52b5300001", "Никто не ответил.")

    $ say_line(hinata, "fireworks/ch5:027da75fca", "Каэдэ. Обещай.")
    $ say_line(kaede, "fireworks/ch5:93174832c2", "…Обещаю.")
    $ say_line(hinata, "fireworks/ch5:48024694ee", "Рен.")
    $ say_line(ren, "fireworks/ch5:986b6dc0a5", "Нет.")
    $ say_line(hinata, "fireworks/ch5:48024694ee", "Рен.")
    $ say_line(ren, "fireworks/ch5:d9ef1ebef1", "Я сказал нет.")
    $ say_line(hinata, "fireworks/ch5:ee11fe0760", "Тогда обещай, что не будешь делать вид, что всё нормально.")

    $ say_line(None, "fireworks/ch5:f57ec73776", "Это было хуже.")

    $ say_line(ren, "fireworks/ch5:cd43c157d7", "Обещаю.")

    $ say_line(None, "fireworks/ch5:0dacf41381", "Каэдэ закрыла глаза. На секунду. Может, на две.")

    $ say_line(kaede, "fireworks/ch5:45cd22d20c", "Ты понимаешь, что ты сделала?")
    $ say_line(hinata, "fireworks/ch5:dc94a01894", "Да.")
    $ say_line(kaede, "fireworks/ch5:011d4af57c", "Ты понимаешь, что мы всю ночь шли рядом с тобой.")
    $ say_line(hinata, "fireworks/ch5:dc94a01894", "Да.")
    $ say_line(kaede, "fireworks/ch5:793ad145dd", "И что если бы ты…")
    $ say_line(hinata, "fireworks/ch5:345099ac6d", "Каэдэ.")

    $ say_line(None, "fireworks/ch5:872345bcb4", "Хината подняла на неё глаза, и Каэдэ замолчала.")

    $ say_line(hinata, "fireworks/ch5:545638e286", "Я знаю. Я всё знаю. Три часа знаю, и всё это время думаю только об этом.")

    hide kaede
    hide daichi
    with dissolve

    show mio sad at fw_center
    with dissolve

    $ say_line(mio, "fireworks/ch5:1558c6a43e", "Хината.")

    $ say_line(None, "fireworks/ch5:7cb301873b", "Мио подошла и опустилась рядом. Не обняла, не заплакала. Взяла её за здоровую руку.")

    $ say_line(mio, "fireworks/ch5:efcfc8c328", "Я знала.")
    hinata surprised "Что?"
    $ say_line(mio, "fireworks/ch5:91a65090f2", "Что ты врёшь. Я слышала, как ты дышишь ещё в комбини.")

    $ say_line(None, "fireworks/ch5:00a1af3885", "Хината засмеялась. Один короткий, невесёлый звук.")

    $ say_line(hinata, "fireworks/ch5:348bfa1931", "Все слышали, кроме Кисараги.")
    $ say_line(ren, "fireworks/ch5:e161cb8943", "Я тоже слышал.")
    $ say_line(hinata, "fireworks/ch5:24376c466e", "Тогда почему не спросил?")
    $ say_line(ren, "fireworks/ch5:3575077290", "Спросил. Ты сказала «отстань».")

    $ say_line(None, "fireworks/ch5:eb0f8d5b54", "Она кивнула.")

    $ say_line(hinata, "fireworks/ch5:004dc050d6", "Справедливо.")

    hide mio
    with dissolve

    $ say_line(None, "fireworks/ch5:21ad9248b5", "Я сел на асфальт рядом с ней. Восемьсот метров темноты были впереди, шесть часов утра — где-то за ними, и всё это уже случилось однажды, а я медленно это вспоминал.")

    show kaede neutral at fw_left
    with dissolve

    $ say_line(kaede, "fireworks/ch5:17f58b7f40", "Рен. Нам надо решить.")

    $ say_line(None, "fireworks/ch5:c612313395", "Она стояла с листком в руке, и в её голосе не было ни капли жалости. Не холодность — способ не развалиться.")

    $ say_line(kaede, "fireworks/ch5:4b31a78728", "Сейчас два пятьдесят. Если мы идём прямо сейчас, мы выходим из тоннеля около трёх сорока и в порту будем к пяти. У нас будет время.")
    $ say_line(kaede, "fireworks/ch5:6fbada5d4c", "Если мы ждём — ждём сколько?")
    $ say_line(ren, "fireworks/ch5:de69c90265", "Пока она не сможет идти.")
    $ say_line(kaede, "fireworks/ch5:bae9f6006b", "Она не сможет. Она не станет лучше, Рен. Ты это знаешь.")

    $ say_line(None, "fireworks/ch5:8ad18a313b", "Я знал.")

    $ say_line(None, "fireworks/ch5:1d452f847a", "Я смотрел на её руку и вспоминал тот момент на фестивале.")

    $ say_line(None, "fireworks/ch5:6be79d8546", "Коралловая юката. Соломинка в волосах. Три секунды. Может, четыре.")

    $ say_line(None, "fireworks/ch5:e0b7d78e87", "Я запомнил всё, кроме того, что было важно.")

    $ say_line(kaede, "fireworks/ch5:a9de2866cf", "Если сядем здесь и подождём рассвета — пойдём по открытой дороге, где нас видно. Это хуже, но это тоже выбор.")

    $ say_line(ren, "fireworks/ch5:77c82c4406", "Ты уже решила.")

    $ say_line(kaede, "fireworks/ch5:ebfb6328e3", "Я решила ещё в комбини. Я спрашиваю тебя, потому что решение должен принять ты.")

    $ say_line(ren, "fireworks/ch5:de3b445c4f", "Почему?")

    $ say_line(kaede, "fireworks/ch5:5f30cd7971", "Потому что я не хочу, чтобы это было моим.")

    $ say_line(None, "fireworks/ch5:3004a46388", "Она сказала это и посмотрела на меня, и я впервые за всю ночь увидел, что она устала. Не телом. Тем, чем она весь вечер держалась.")

    $ say_line(None, "fireworks/ch5:05e9e526aa", "Хината слушала, закрыв глаза.")

    $ say_line(hinata, "fireworks/ch5:0bc36e82aa", "Решай ты.")
    $ say_line(ren, "fireworks/ch5:ed070c7f8c", "Почему я?")
    $ say_line(hinata, "fireworks/ch5:0d23b56363", "Потому что ты запоминаешь. Значит, тебе потом с этим жить.")

    scene black
    with Dissolve(1.0)

    $ say_line(None, "fireworks/ch5:bcc3e9f555", "Я думал недолго. Может, десять секунд.")

    menu:

        "Идти. Все вместе. Сейчас.":
            $ fw_ending = "boat"
            jump fw_tunnel_go

        "Остаться с ней. Пока она не встанет.":
            $ fw_ending = "shore"
            jump fw_tunnel_wait


label fw_tunnel_go:

    scene bg fw tunnel
    with Dissolve(0.6)

    show kaede neutral at fw_left
    with dissolve

    $ say_line(ren, "fireworks/ch5:0f0b191e5d", "Идём. Все пятеро, прямо сейчас, и мы не останавливаемся.")

    $ say_line(None, "fireworks/ch5:d85619491f", "Каэдэ кивнула. Один раз, коротко, как будто поставила галочку.")

    $ say_line(kaede, "fireworks/ch5:8d52abd4f7", "Тогда правило одно. Держимся за стену. Правая рука на бетоне, и не отпускаем. Если отпустил — стой и ищи стену, не иди.")
    $ say_line(kaede, "fireworks/ch5:e32ec949cb", "И ещё. Кто-то один считает шаги вслух. Тихо. Я не могу одновременно считать и слушать.")

    $ say_line(ren, "fireworks/ch5:b39468b9c6", "Я буду считать.")

    hide kaede
    with dissolve

    show hinata pale at fw_center
    with dissolve

    $ say_line(None, "fireworks/ch5:4aaccad038", "Я взял Хинату за руку. Она встала. Медленно, но встала.")

    $ say_line(hinata, "fireworks/ch5:d85cb5c752", "Я могу.")
    $ say_line(ren, "fireworks/ch5:efc9ed1a5e", "Я знаю.")

    $ say_line(None, "fireworks/ch5:3be7607ab5", "Она не могла.")

    jump fw_tunnel_crossing


label fw_tunnel_wait:

    scene bg fw tunnel
    with Dissolve(0.6)

    show kaede neutral at fw_left
    with dissolve

    $ say_line(ren, "fireworks/ch5:dc52b3c611", "Мы подождём. Полчаса. Потом пойдём.")

    $ say_line(kaede, "fireworks/ch5:f300fa19ee", "Полчаса — это шесть ноль-ноль минус тридцать минут. Ты понимаешь?")
    $ say_line(ren, "fireworks/ch5:72619fb4da", "Понимаю.")
    $ say_line(kaede, "fireworks/ch5:3b0ddb8015", "Тогда ты понимаешь, что мы можем не успеть.")
    $ say_line(ren, "fireworks/ch5:72619fb4da", "Понимаю.")

    $ say_line(None, "fireworks/ch5:07215f58c7", "Она долго смотрела на меня. Потом убрала листок в карман.")

    $ say_line(kaede, "fireworks/ch5:f7821ae46b", "Хорошо.")

    $ say_line(None, "fireworks/ch5:790f49c612", "И села рядом. Не ушла вперёд, не стала спорить дальше. Села на холодный бетон в своей ночной юкате и стала ждать вместе со всеми.")

    hide kaede
    with dissolve

    show hinata pale at fw_center
    with dissolve

    $ say_line(None, "fireworks/ch5:b61e35c4bc", "Хината положила голову мне на плечо. Она была горячая. Слишком горячая.")

    $ say_line(hinata, "fireworks/ch5:1b6bd82ea4", "Ты знаешь, что я подумала тогда, за ларьками?")
    $ say_line(ren, "fireworks/ch5:b6a95e92e9", "Что?")
    $ say_line(hinata, "fireworks/ch5:581fc65629", "Что если я успею добежать до катера и сесть на него, то всё обойдётся. Как будто это зависит от расстояния.")

    $ say_line(None, "fireworks/ch5:690a540a47", "Она помолчала.")

    $ say_line(hinata, "fireworks/ch5:2c95373f72", "А потом я подумала: если я сяду на катер, я буду там одна. И это было хуже.")

    $ say_line(None, "fireworks/ch5:70da713797", "Мы просидели тридцать одну минуту.")

    jump fw_tunnel_crossing


label fw_tunnel_crossing:

    scene black
    with Dissolve(1.5)

    $ fw_music("tension", fade=1.5)

    show daichi serious at fw_right
    with dissolve

    $ say_line(daichi, "fireworks/ch5:4bf4371878", "Подождите.")

    $ say_line(None, "fireworks/ch5:bcdc4b38aa", "Он достал из кармана петарду и зажигалку.")

    $ say_line(kaede, "fireworks/ch5:24425f5236", "Ты сказал, что оставил их в комбини.")
    $ say_line(daichi, "fireworks/ch5:97f6cc094f", "Я сказал, что оставил почти все.")

    $ say_line(None, "fireworks/ch5:be6b51bc53", "Он зажёг фитиль, размахнулся и бросил — далеко, в темноту, метров на сорок.")

    $ fw_sfx("boom", volume=1.0)

    $ say_line(None, "fireworks/ch5:d9ee3b81b2", "Хлопок был резкий и глухой одновременно, и он покатился по тоннелю, как по трубе.")

    pause 1.5

    $ say_line(None, "fireworks/ch5:7ca0181bd5", "И темнота впереди зашевелилась. Я услышал, как много ног одновременно пошли в одну сторону — туда, где хлопнуло.")

    $ say_line(daichi, "fireworks/ch5:1b30039885", "Теперь можно. Минут пять у нас есть.")

    hide daichi
    with dissolve

    $ say_line(None, "fireworks/ch5:5df9a3ecf1", "Мы вошли в темноту.")

    $ say_line(None, "fireworks/ch5:1845b90868", "Первые двадцать метров ещё был свет от лампы за спиной. Потом пропал и он.")

    $ say_line(None, "fireworks/ch5:fa963a9f9c", "Я положил правую руку на бетон и начал считать.")

    $ say_line(None, "fireworks/ch5:074c0f3f2c", "Один. Два. Три. Четыре.")

    $ say_line(None, "fireworks/ch5:e015b431da", "Бетон был холодный и шершавый, и в нём были борозды от опалубки — ровные, вертикальные, через каждые полметра. Я считал шаги и считал борозды, и это было единственное, что держало меня в мире.")

    $ say_line(None, "fireworks/ch5:fdd7676ef9", "Пятьдесят. Сто.")

    $ say_line(None, "fireworks/ch5:3f61eebe61", "Где-то впереди, очень далеко, был красный огонёк. Аварийная лампа. Она не столько светила, сколько обозначала, что тоннель не бесконечный.")

    pause 1.0

    $ say_line(None, "fireworks/ch5:a461fc51b6", "Двести. Двести пятьдесят.")

    $ say_line(None, "fireworks/ch5:4aaed0aab4", "И тогда я услышал дыхание.")

    $ say_line(None, "fireworks/ch5:2d12f8e5c9", "Не наше. Чужое. Ровное, глубокое, спокойное — так дышит человек, который крепко спит.")

    $ say_line(None, "fireworks/ch5:99fbf4deab", "Оно было справа, у противоположной стены.")

    $ say_line(None, "fireworks/ch5:bfd4a68af8", "Я остановился. За мной остановились все.")

    $ say_line(None, "fireworks/ch5:6489730516", "Мы стояли в полной темноте, и в двух метрах от нас кто-то дышал.")

    pause 2.5

    $ fw_sfx("step", volume=0.6)

    $ say_line(None, "fireworks/ch5:cd214647ab", "Шаг. Потом ещё один. Он шёл к красному огоньку — медленно, не к нам.")

    $ say_line(None, "fireworks/ch5:45026a0f29", "Я тронул стену и пошёл дальше.")

    $ say_line(None, "fireworks/ch5:f95f014fd2", "Триста.")

    $ say_line(None, "fireworks/ch5:841185904b", "Потом мы вышли к первой лампе.")

    $ say_line(None, "fireworks/ch5:3fcc6733dd", "Она была не красная. Она была тёмно-оранжевая, и в её свете стояли четверо.")

    $ say_line(None, "fireworks/ch5:bb16626447", "Они стояли неподвижно, лицом к огню, плечом к плечу. Один был в пиджаке. У другого на ногах остался только один ботинок.")

    $ say_line(None, "fireworks/ch5:ed023a7277", "Мы прошли в полутора метрах.")

    $ say_line(None, "fireworks/ch5:cf3e3bcfc9", "Я слышал, как Хината задержала дыхание и не выдохнула до самого конца света.")

    $ say_line(None, "fireworks/ch5:445c47f318", "Никто из них не повернулся.")

    $ say_line(None, "fireworks/ch5:8bd4a3053b", "Они пришли на свет и остались на свету — как мотыльки, которым больше некуда лететь.")

    $ say_line(None, "fireworks/ch5:f0c0126095", "И я подумал: если бы в тоннеле не было этих ламп, мы прошли бы его за двадцать минут. И если бы в нём не было этих ламп, здесь никого бы не было.")

    $ say_line(None, "fireworks/ch5:e6f216f7d5", "Всё в этом городе работало против нас. Кроме одного: он был маленький.")

    $ say_line(None, "fireworks/ch5:554b6c4bd3", "Четыреста.")

    scene cg fw tunnel dark
    with Dissolve(2.0)

    $ say_line(None, "fireworks/ch5:17041a2abf", "В тоннеле было слышно воду. Она капала где-то справа, ровно, с интервалом в две секунды.")

    $ say_line(None, "fireworks/ch5:9a029121b0", "Я сбился со счёта на третьей минуте и начал заново, потому что ничего другого не оставалось.")

    $ say_line(None, "fireworks/ch5:a7cb95b15d", "Кто-то впереди споткнулся — я услышал, как по бетону скребёт ткань, — и тут же замер, и никто не сказал ни слова.")

    $ say_line(None, "fireworks/ch5:3a1cdc46e9", "Потом опять тишина. Опять вода.")

    $ say_line(None, "fireworks/ch5:5049783f20", "Я держал стену правой рукой и думал: если сейчас кто-нибудь закрикнет, всё кончится за три секунды. И в этом было почти облегчение — знать, что конец может быть таким быстрым.")

    $ say_line(None, "fireworks/ch5:1949080ad6", "На шестистах я на секунду убрал руку от стены, чтобы поправить рукав, и не нашёл её обратно.")

    $ say_line(None, "fireworks/ch5:382ed6b5ee", "Я стоял в темноте, вытянув руку, и не было ничего. Ни холодного, ни шершавого. Только воздух.")

    $ say_line(None, "fireworks/ch5:9e4678b5ca", "Может, две секунды. Может, десять.")

    $ say_line(None, "fireworks/ch5:e32a2c0068", "Потом я сделал шаг назад — и бетон нашёлся.")

    $ say_line(None, "fireworks/ch5:addd0926bb", "Я сказал себе, что не испугался. И запомнил, что это была неправда.")

    $ say_line(None, "fireworks/ch5:536dcbd388", "На четырёхсотом шаге я понял, что Хината тяжелее, чем должна быть. Она шла сама, но её вес всё время уходил в мою руку, как будто она уже не очень понимала, куда ставить ноги.")

    $ say_line(None, "fireworks/ch5:b9a36fdb61", "На пятистах она остановилась.")

    $ say_line(hinata, "fireworks/ch5:48024694ee", "Рен.")
    $ say_line(ren, "fireworks/ch5:c8539d2ee3", "Идём.")
    $ say_line(hinata, "fireworks/ch5:d272b95393", "Рен, подожди.")
    $ say_line(ren, "fireworks/ch5:14ae3cbcd5", "Хината, здесь нельзя стоять.")
    $ say_line(hinata, "fireworks/ch5:f547ee4efc", "Я знаю. Просто…")

    $ say_line(None, "fireworks/ch5:a735628037", "Она тяжело выдохнула.")

    $ say_line(hinata, "fireworks/ch5:3d626099d3", "Просто скажи мне, что мы дойдём.")

    $ say_line(None, "fireworks/ch5:d36b265e93", "Я мог соврать. Я всю ночь врал себе про очень многое.")

    $ say_line(ren, "fireworks/ch5:551dd23ead", "Мы дойдём.")

    $ say_line(None, "fireworks/ch5:7ec312dc1b", "Я не соврал. Я просто не сказал, кто именно.")

    pause 1.5

    scene black
    with Dissolve(1.0)

    $ say_line(None, "fireworks/ch5:41a6536e1e", "Семьсот. Восемьсот.")

    $ say_line(None, "fireworks/ch5:28afa1cd16", "Свет в конце тоннеля был не белый. Он был серый — цвет неба, которое ещё не решило, наступает ли утро.")

    $ say_line(None, "fireworks/ch5:0e8bcc5047", "Мы вышли.")

    $ fw_music("night", fade=3.0)

    $ say_line(None, "fireworks/ch5:ff7fea3bd6", "Мы сели на бетон у выхода. Ноги не держали.")

    $ say_line(None, "fireworks/ch5:280f238ff5", "Небо было серое, но уже не чёрное. Где-то внизу, за поворотом дороги, было море.")

    show hinata pale at fw_center
    with dissolve

    $ say_line(None, "fireworks/ch5:8736053081", "Хината сидела рядом. Она дышала тяжело и ровно, как человек, который очень долго шёл в гору.")

    $ say_line(hinata, "fireworks/ch5:48024694ee", "Рен.")
    $ say_line(ren, "fireworks/ch5:cfbf5152cf", "Да.")
    $ say_line(hinata, "fireworks/ch5:6bf0d5bf4a", "Сколько нам ещё?")
    $ say_line(ren, "fireworks/ch5:902af4c3b2", "Двадцать минут. Может, меньше.")
    $ say_line(hinata, "fireworks/ch5:1396a5c7d3", "Хорошо.")

    $ say_line(None, "fireworks/ch5:c6fae36a3f", "Она закрыла глаза.")

    $ say_line(hinata, "fireworks/ch5:3c02fb44f3", "Разбуди меня, когда будет катер.")

    $ say_line(None, "fireworks/ch5:9804d3f097", "Я не разбудил её. Она встала сама — через минуту, без напоминания.")

    hide hinata
    with dissolve

    return
