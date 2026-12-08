## Пролог. Стряпня.
##
## Задача: показать еду, из-за которой всё начнётся, и дом, в котором
## единственный грех — пресность. Бусины лежат не в шкатулке, а в тряпке под
## лавкой, потому что мать не верит ни в шкатулки, ни в людей.

label yan_prologue:

    $ save_name = "Нож — пролог"
    $ yan_music("hearth", fade=6.0)

    scene bg yan izba with dissolve

    $ say_line(None, "yan/prologue:209572bd0c", "В доме пахнет репой.")
    $ say_line(None, "yan/prologue:2358106309", "Репа — это не запах. Это отсутствие запаха, которое греют в печи и подают на стол с поклоном.")

    $ yan_sfx("bowl", 0.5)

    $ say_line(None, "yan/prologue:9ab0b959db", "Мать ставит передо мной миску. В миске репа, капуста и вода. Вода называется похлёбкой, потому что в неё положили ложку жира и честно об этом сказали.")

    show mother neutral at yan_near_left
    with dissolve

    $ say_line(mother, "yan/prologue:93b42ffcab", "Ешь.")
    $ say_line(None, "yan/prologue:bfc37b7c27", "Она садится напротив и берёт свою ложку. Ест тем же, что и я, и лицо у неё при этом такое, будто она делает работу.")

    $ say_line(None, "yan/prologue:d229a6d401", "Еда — это первое, что я помню про этот дом. И первое, что я в нём возненавидел.")
    $ say_line(None, "yan/prologue:ea57c2a646", "Дело не в том, что она плохая. Ей всё равно. Репа не хочет быть вкусной. Никто в этом доме не хочет, чтобы что-нибудь было вкусным.")

    $ say_line(yan, "yan/prologue:3b95cfedce", "Не буду.")
    $ say_line(mother, "yan/prologue:fd9164ea4b", "Почему?")
    $ say_line(yan, "yan/prologue:1df18ab75b", "Потому что это репа.")
    $ say_line(mother, "yan/prologue:7dba1bf5a3", "Это еда.")
    $ say_line(yan, "yan/prologue:f87f3e5fa3", "Это репа.")

    $ say_line(None, "yan/prologue:6f0c99ad1e", "Она не отвечает. Она ест, и её ложка стучит о дно ровно, как часы в церкви, которые я слышу отсюда каждое утро.")

    $ say_line(None, "yan/prologue:64df9d7546", "Через дорогу стоит трактир. Оттуда в полдень пахнет так, что у меня сводит челюсть: луком, салом, печёным мясом, хлебом, который ещё тёплый.")
    $ say_line(None, "yan/prologue:a7727a9d0c", "Хлеб там белый. Я знаю это потому, что раз в год, на Пасху, нам дают оттуда по куску.")
    $ say_line(None, "yan/prologue:2aee6bb97a", "Хозяйка трактира солит еду. У неё есть соль, и она её не считает. Вот и вся разница между тем домом и этим.")

    hide mother
    with dissolve

    $ say_line(None, "yan/prologue:8846db38f7", "Отец на войне, второй год. Он мечник, и это значит, что за нас платят тем, что он умеет делать.")
    $ say_line(None, "yan/prologue:b4c03879f7", "Пока он умеет, мы едим репу. Когда перестанет, мы будем есть меньше.")
    $ say_line(None, "yan/prologue:e1c3b5df19", "От него в доме осталась только сабля, которая висит на стене без ножен. Мать говорит, что ножны он продал в первый год.")

    $ say_line(None, "yan/prologue:6a4bceb79e", "Под лавкой, у самой печи, лежит тряпка.")
    $ say_line(None, "yan/prologue:8a90a50b9f", "В тряпке три серебряные бусины, которые ей остались от её матери, и две серьги, которые она надевает только на Пасху.")
    $ say_line(None, "yan/prologue:962139847c", "Это всё, что у нас есть, кроме дома и меня.")

    $ say_line(None, "yan/prologue:4168bf8a31", "Я знал про тряпку с семи лет. Прятать она её не прятала и не считала. Считала хлеб, дрова и меня — и меня последним.")

    scene bg yan izba with dissolve

    $ say_line(None, "yan/prologue:a1ded491ed", "В среду она уходит к колодцу. Ведро тяжёлое, и она возвращается через четверть часа, а не через пять минут.")
    $ say_line(None, "yan/prologue:ac36eb7969", "Я жду, пока за дверью станет тихо, и ещё жду, потому что не решаюсь. В окно видно, как она идёт по двору: спина прямая, ведро в двух руках, вода через край.")

    $ say_line(None, "yan/prologue:e36bb7a224", "Тряпка на месте. Бусины на месте. Я беру их и кладу за пазуху, и в этот момент дверь открывается.")

    show mother neutral at yan_center
    with dissolve

    $ say_line(None, "yan/prologue:17e9d27e12", "Она ставит ведро, садится на лавку и вытирает руки о передник. Не кричит. Смотрит на мою грудь и всё уже знает.")

    $ say_line(mother, "yan/prologue:c396593521", "Ты взял бусины.")
    $ say_line(yan, "yan/prologue:2c821680ce", "Взял.")
    show mother sad at yan_center
    with dissolve

    $ say_line(mother, "yan/prologue:f267785802", "Зачем?")
    $ say_line(yan, "yan/prologue:5d4c0e41e0", "Затем, что я хочу есть.")
    $ say_line(mother, "yan/prologue:92b1c65c0a", "Ты не голоден.")

    $ say_line(None, "yan/prologue:647a3a440c", "Я молчу. Спорить тут не о чем: она права, и права она в самом простом, а самое простое всегда против меня.")

    $ say_line(mother, "yan/prologue:8123c5bc27", "Отдай.")
    $ say_line(yan, "yan/prologue:06854efa48", "Нет.")

    show mother angry at yan_center
    with dissolve

    $ say_line(mother, "yan/prologue:a7edc34903", "Отдай, Ян.")
    $ say_line(yan, "yan/prologue:06854efa48", "Нет.")

    $ say_line(None, "yan/prologue:c29831c712", "Она встаёт. Я жду удара и напрягаюсь: удар — это разговор, а разговор я умею.")
    $ say_line(None, "yan/prologue:c739fd84f2", "Она не бьёт. Она вытирает руки ещё раз, хотя они уже сухие.")

    show mother cold at yan_center
    with dissolve

    $ say_line(mother, "yan/prologue:9264510d49", "Тогда иди.")
    $ say_line(yan, "yan/prologue:68a5df23bf", "Куда?")
    $ say_line(mother, "yan/prologue:f8b80a3973", "Куда хочешь. Иди, пока не поумнеешь.")

    $ say_line(None, "yan/prologue:c1e6f8226d", "Она берёт мою миску и выливает её обратно в горшок, и это хуже любого удара, потому что миска была моей.")

    $ say_line(mother, "yan/prologue:fb9badfa33", "Ты не ребёнок. Ребёнок не считает, что ему должны.")
    $ say_line(mother, "yan/prologue:617127a94e", "Иди.")

    hide mother
    with dissolve

    $ yan_sfx("door", 0.7)

    scene bg yan yard with dissolve

    $ say_line(None, "yan/prologue:320e0b0ba0", "Я выхожу. Двор серый, куры в грязи, забор, за забором дорога.")
    $ say_line(None, "yan/prologue:df4c81d2ca", "Я стою у калитки и жду. Кажется, за дверью ещё что-то будет. Что она выйдет и скажет другое слово.")

    $ yan_sfx("door", 0.5)

    $ say_line(None, "yan/prologue:545620ef6a", "Дверь закрывается. Потом я слышу засов: короткий деревянный стук, и всё.")
    $ say_line(None, "yan/prologue:8969b70a20", "Засов в этом доме не закрывали никогда. Даже ночью. Даже когда шли тати.")

    $ say_line(None, "yan/prologue:ad10bc8a7d", "Я стою ещё немного. Бусины в пазухе холодные, и это единственное, что у меня теперь есть.")

    return
