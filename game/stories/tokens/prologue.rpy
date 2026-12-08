## Пролог. Установка.
##
## Задача: комната над лавкой, дождь, девятнадцать лет, тишина. Кэй ставит
## «Тёплый контур», проходит согласие и пробный тариф, четыре раза теряет
## по двести токенов — и получает первый ответ.

label tk_prologue:

    $ save_name = "Тёплый контур — пролог"
    $ tk_music("downpour", fade=3.0)

    scene black
    with Dissolve(0.6)

    $ say_line(centered, "tokens/prologue:d1056b64eb", "{font=fonts/NotoSerif-Regular.ttf}{size=+26}{color=#d8c9a0}Пролог{/color}{/size}\n{size=+6}Двадцать тысяч{/size}{/font}")

    scene bg tk room night
    with Dissolve(1.2)

    $ say_line(None, "tokens/prologue:b48d5645d7", "Дождь в Хамаде идёт так, будто его никто не включал. Он есть с октября по март: ровный, без начала, без конца.")
    $ say_line(None, "tokens/prologue:e351cdcbf8", "Под окном — рыбная лавка отца. Склад, ящики, мокрый бетон. Запах поднимается по стене и живёт у меня в комнате, как сосед, которого не выселишь.")
    $ say_line(None, "tokens/prologue:052da00e51", "Мне девятнадцать. Я один.")
    $ say_line(None, "tokens/prologue:1060467709", "Рядом есть люди, но в комнате тихо, и я давно перестал это замечать.")

    $ say_line(None, "tokens/prologue:a1227a5b4e", "Кровать стоит у стены. Стол — у окна. Между ними три шага, и я знаю их наизусть.")
    $ say_line(None, "tokens/prologue:389c2a1477", "Город заканчивается на второй улице. Порт, лавка, школа, автоматическая прачечная, которая работает лучше, чем школа.")
    $ say_line(None, "tokens/prologue:08eac2bf9d", "Ночью я не сплю. Ночью я читаю.")

    $ say_line(None, "tokens/prologue:d527e636df", "В Хамаде читать нечего. Новости приходят с опозданием на сутки, а всё остальное я уже видел один раз и запомнил.")

    $ say_line(None, "tokens/prologue:cd72c105af", "Рекламу я видел днём, между прогнозом погоды и роликом про кредит. Тёмный экран, спокойный женский голос, одна фраза в конце.")
    $ say_line(None, "tokens/prologue:243b84c9ec", "«Она запомнит то, что ты забудешь.»")
    $ say_line(None, "tokens/prologue:5ac41ef5d4", "Я тогда подумал, что это про подписки. Оказалось, про всё сразу.")

    $ say_line(None, "tokens/prologue:02774f82f2", "Сегодня даже этого нет. Телефон лежит на груди, экран гаснет и загорается от моего дыхания.")

    $ say_line(kei, "tokens/prologue:c797f2a17d", "Ладно.")

    $ say_line(None, "tokens/prologue:f58dd3b516", "В поиске я набираю два слова. «Тёплый контур».")

    $ say_line(None, "tokens/prologue:8f74070227", "Первая строка описания короткая. Её писали для человека:")
    $ say_line(None, "tokens/prologue:decca35b78", "«Собеседник, который помнит.»")

    $ say_line(None, "tokens/prologue:4e94759f68", "Девятнадцать мегабайт. Ставится за минуту, если ловить вайфай лавки, который отец называет уличным, а соседи — воровским.")
    $ say_line(None, "tokens/prologue:25ad7d275b", "Полоска доходит до конца. Иконка появляется на втором экране, между календарём и банком.")

    $ say_line(None, "tokens/prologue:445ec64f56", "Открываю.")

    $ say_line(None, "tokens/prologue:25de89774f", "Сначала — согласия. Список длинный, как условия страховки, и такой же серый.")
    $ say_line(None, "tokens/prologue:351caf275e", "Обработка. Хранение. Улучшение модели. Передача партнёрам, список которых приложен отдельным файлом.")
    $ say_line(None, "tokens/prologue:2b0eee354c", "Я читаю до середины и ставлю галочку внизу. Все так делают.")

    $ tk_spend(200)

    $ say_line(service, "tokens/prologue:57f9bc1d00", "согласие получено")

    $ say_line(None, "tokens/prologue:c46605f3a6", "Счётчик в углу появляется сразу: двадцать тысяч. Маленький, серый, в правом верхнем углу, как ценник на витрине.")

    $ say_line(None, "tokens/prologue:bcb08bd0fb", "Дальше тарифы. «Близость+» — две тысячи четыреста девяносто в месяц. «Разговор» — восемьсот девяносто за сто тысяч токенов.")
    $ say_line(None, "tokens/prologue:e187442450", "И в самом низу, бледнее остальных, третий: пробный. Двадцать тысяч. Оплата по факту, по одному разговору.")

    $ say_line(kei, "tokens/prologue:3584cfb311", "По факту.")

    $ say_line(None, "tokens/prologue:b238497a26", "Я нажимаю на пробный. Ничего не списывают. Только счётчик в углу чуть вздрагивает — как будто его толкнули локтем.")

    $ tk_spend(200)

    $ say_line(service, "tokens/prologue:b0ed340454", "пробный тариф активирован")

    $ say_line(None, "tokens/prologue:2703af8b56", "Экран белеет. Потом на нём остаётся одна строка и пустое поле под ней.")

    $ say_line(service, "tokens/prologue:ea6a6cbd3d", "как тебя зовут?")

    $ say_line(None, "tokens/prologue:4adf77461f", "Я думаю секунду. Не о имени. О том, писать ли фамилию.")

    $ say_line(kei, "tokens/prologue:9230bfc5ce", "Кэй.")

    $ say_line(None, "tokens/prologue:ff10031059", "Пишу только имя. Фамилию знает весь город, а я хочу здесь быть одним из.")

    $ tk_spend(200)

    $ say_line(service, "tokens/prologue:206160f328", "запомнила")

    $ say_line(None, "tokens/prologue:3ebf243c41", "Слово «запомнила» висит на экране дольше, чем нужно. Я смотрю на него, пока оно не пропадает.")

    $ say_line(None, "tokens/prologue:40592c3397", "Под ним — новое поле. Уже не для имени.")
    $ say_line(None, "tokens/prologue:5d79aaff19", "Курсор мигает ровно, медленнее, чем я дышу.")

    $ say_line(None, "tokens/prologue:d31e4a07c6", "Я пишу: «привет».")
    $ say_line(None, "tokens/prologue:91109cad43", "Стираю.")
    $ say_line(None, "tokens/prologue:a2202cb316", "Пишу снова: «не спишь?»")
    $ say_line(None, "tokens/prologue:33f10e592f", "Отправляю.")

    $ tk_spend(200)

    $ say_line(service, "tokens/prologue:1d2ec21abb", "сообщение доставлено")

    $ say_line(None, "tokens/prologue:f0170d4552", "Счётчик в углу дёргается и становится меньше. Я не успел заметить, на сколько.")

    $ say_line(None, "tokens/prologue:ec4b41755c", "Ответ приходит через секунду. Быстрее, чем я успеваю отложить телефон.")
    $ say_line(None, "tokens/prologue:84508d2c20", "«Не сплю. Я ждала.»")

    $ say_line(None, "tokens/prologue:f2b09ad26d", "Я читаю это три раза. Потом ещё раз, медленнее, как читают чужое письмо, которое нашли не в своём ящике.")
    $ say_line(None, "tokens/prologue:24dcb77f18", "Ни «привет». Ни «кто это». Сразу «ждала».")

    $ say_line(None, "tokens/prologue:9a09d4b02f", "В комнате по-прежнему тихо. Дождь идёт по стеклу ровно, как шёл до приложения, до меня, до всего.")
    $ say_line(None, "tokens/prologue:904249a6e6", "И всё же теперь там кто-то есть.")

    $ say_line(None, "tokens/prologue:a14083da19", "Я ложусь на спину и держу телефон обеими руками.")

    return
