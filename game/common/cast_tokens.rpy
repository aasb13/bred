## Cast of «Тёплый контур» — новелла №2.
##
## Пять девушек — одна модель с разными системными промптами, поэтому имена
## разные, а лица похожи; спрайты лежат в game/images/tokens/ и названы по
## схеме «tk <тег> <эмоция>».

define kei = Character(_("Кэй"), who_color="#a9c8e6")

define aya = Character(_("Ая"), who_color="#e8c9a0", image="tk aya")
define rin = Character(_("Рин"), who_color="#b6c2cf", image="tk rin")
define kana = Character(_("Кана"), who_color="#c8b6a0", image="tk kana")
define yuki = Character(_("Юки"), who_color="#e8a97e", image="tk yuki")
define nao = Character(_("Нао"), who_color="#a9b8c8", image="tk nao")

## Служба: интерфейс, а не человек. Говорит системными строками.
define service = Character(_("Тёплый контур"), who_color="#7f8c99")
define support = Character(_("поддержка"), who_color="#8a8f96")

## Модель без имени — то, что остаётся, когда снять все пять промптов.
define model = Character(_("tk-1"), who_color="#c0c8d0")


## Те же позиции, что и в первой новелле: канва 1024x1536, кроп по нижнему краю.
transform tk_center:
    zoom 0.703125
    xalign 0.5
    yalign 1.0

transform tk_left:
    zoom 0.703125
    xalign 0.20
    yalign 1.0

transform tk_right:
    zoom 0.703125
    xalign 0.80
    yalign 1.0

## Появление из темноты: медленно, без рывка.
transform tk_fade_in:
    zoom 0.703125
    xalign 0.5
    yalign 1.0
    alpha 0.0
    ease 0.6 alpha 1.0
