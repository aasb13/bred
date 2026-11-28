## Проверка версии при запуске.
##
## Хост отдаёт `updates.json` с текущей версией и ссылкой на сборку для каждой
## платформы (game/common/cdn.rpy). Если версия на хосте новее этой сборки,
## поверх главного меню появляется карточка: что вышло, какая у тебя версия и
## кнопка «обновить». На десктопе она открывает браузер на файле своей
## платформы, на Android — ссылку на APK, а веб-сборка просто перезагружает
## страницу, потому что браузер и так читает свежие файлы с того же хоста.

screen update_notice():

    zorder 90

    $ release = cdn_update_release()

    if release and release.get("version") != update_dismissed:

        frame:
            background "#0b1016e6"
            padding (28, 22)
            xalign 0.985
            yalign 0.03

            vbox:
                spacing 12
                xmaximum 520

                text _("доступна версия [release[version]]"):
                    size 22
                    color "#e9dcbe"
                    substitute False

                text _("у вас [config.version] · обновление скачивается с того же хоста"):
                    size 16
                    color "#7d8e9c"
                    substitute False

                null height 4

                hbox:
                    spacing 22

                    textbutton _("обновить"):
                        action Function(cdn_update_open)
                        text_size 20
                        text_idle_color "#0099cc"
                        text_hover_color "#ffffff"

                    textbutton _("позже"):
                        action Function(cdn_update_dismiss)
                        text_size 20
                        text_idle_color "#5d7080"
                        text_hover_color "#93a4b2"
