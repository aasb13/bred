## Экран тарифа: единственный выход из разговора — деньги или тишина.
##
## Возвращает "ad" (карта, оплата, потом отказ) или "silence" (приложение закрыто).

screen tk_paywall():

    modal True
    zorder 100

    add Solid("#04060aee")

    frame:
        style "tkpay_frame"

        vbox:
            spacing 16
            xalign 0.5

            text "Тёплый контур" style "tkpay_small"
            text "Близость+" style "tkpay_title"
            text "2 490 ₽ / месяц" style "tkpay_price"

            null height 6

            text "пакет 100 000 токенов — 890 ₽" style "tkpay_line"
            text "на карте 37 ₽" style "tkpay_line"

            null height 12

            button:
                action Return("ad")
                xfill True
                background Solid("#102430")
                hover_background Solid("#143244")
                padding (44, 18)
                text "Оплатить" style "tkpay_buy_text"

            button:
                action Return("silence")
                xfill True
                background None
                hover_background Solid("#0d1620")
                padding (44, 14)
                text "Закрыть приложение" style "tkpay_quit_text"


style tkpay_frame is empty:
    background Solid("#0b1016f2")
    padding (76, 56)
    xalign 0.5
    yalign 0.5
    xmaximum 920

style tkpay_small is default:
    font gui.text_font
    size 22
    color "#5f7080"
    xalign 0.5

style tkpay_title is default:
    font gui.text_font
    size 64
    color "#0099cc"
    xalign 0.5

style tkpay_price is default:
    font gui.text_font
    size 40
    color "#dfe8f0"
    xalign 0.5

style tkpay_line is default:
    font gui.text_font
    size 26
    color "#8e9aa6"
    xalign 0.5

style tkpay_buy_text is default:
    font gui.text_font
    size 32
    color "#dfe8f0"
    hover_color "#0099cc"
    xalign 0.5

style tkpay_quit_text is default:
    font gui.text_font
    size 26
    color "#6f7d89"
    hover_color "#9fb4c6"
    xalign 0.5
