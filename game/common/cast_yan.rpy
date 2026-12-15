## Люди «Ножа» — новелла №4.
##
## Ян говорит от первого лица и на экране не появляется: у рассказчика в этой
## серии нет спрайта — Йорн в «Рационе» сделан так же. Яна видно только на CG,
## и там он взрослый человек, а не мальчик.

define yan = Character(_("Ян"), who_color="#d9c3a0")

## Реплики, в которых он уже не человек, а работа: красным и медленно.
define cut = Character(None, what_color="#c0202c", what_slow_cps=14)
define ijik = Character(_("Иржик"), who_color="#e0c078", image="ijik")
define mother = Character(_("Мать"), who_color="#a9b8c6", image="mother")
define matoush = Character(_("Матоуш"), who_color="#8a8f96", image="bandit")
define vaclav = Character(_("Вацлав"), who_color="#95906f", image="bandit2")
define taverner = Character(_("Трактирщик"), who_color="#b9a98e", image="taverner")
define hostess = Character(_("Хозяйка"), who_color="#c9b3a0", image="hostess")
define neighbour = Character(_("Соседка"), who_color="#8a8f96", image="neighbour")
define keeper = Character(_("Хозяин"), who_color="#bfae90", image="keeper")
define shopman = Character(_("Лавочник"), who_color="#b0a48c")
define guard = Character(_("Стражник"), who_color="#8f9aa4", image="guard")
define dealer = Character(_("Барышник"), who_color="#b3a07c", image="dealer")


transform yan_center:
    zoom 0.703125
    xalign 0.5
    yalign 1.0

transform yan_left:
    zoom 0.703125
    xalign 0.22
    yalign 1.0

transform yan_right:
    zoom 0.703125
    xalign 0.78
    yalign 1.0

## Двое в тесной горнице: чуть меньше, чтобы лица не сходились.
transform yan_near_left:
    zoom 0.62
    xalign 0.12
    yalign 1.0

transform yan_near_right:
    zoom 0.62
    xalign 0.88
    yalign 1.0
