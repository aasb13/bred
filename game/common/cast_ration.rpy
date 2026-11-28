## Экипаж «Соли» — новелла №3.
##
## Спрайты в game/images/ration/, имена «rt <тег> <эмоция>». Йорн — первый голос,
## его на экране нет: он смотрит, поэтому видит только остальных троих.

define jorn = Character(_("Йорн"), who_color="#a9c8e6")

define saya = Character(_("Сайя"), who_color="#e8b98e", image="rt saya")
define pel = Character(_("Пел"), who_color="#e0c078", image="rt pel")
define tess = Character(_("Тэсс"), who_color="#9fb4c6", image="rt tess")

## Голос из рации: без портрета, глуше обычного.
define radio_voice = Character(_("рация"), who_color="#7f8c99", what_color="#c2cedb")

## Служебный голос Реликвантов. В финале он говорит с ними.
define reclaimer = Character(_("служба"), who_color="#8a8f96")


transform rt_center:
    zoom 0.703125
    xalign 0.5
    yalign 1.0

transform rt_left:
    zoom 0.703125
    xalign 0.20
    yalign 1.0

transform rt_right:
    zoom 0.703125
    xalign 0.80
    yalign 1.0

## Мягкое появление — для тех, кто входит в тесное помещение.
transform rt_fade_in:
    zoom 0.703125
    xalign 0.5
    yalign 1.0
    alpha 0.0
    ease 0.5 alpha 1.0
