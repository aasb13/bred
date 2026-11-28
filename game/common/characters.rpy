## Character definitions shared by every novel in the series.
## One file so the whole anthology sounds like one show: names, colours and the
## thought voice stay identical across stories.

define ren = Character(_("Рен"), who_color="#a9c8e6", image="ren")
define hinata = Character(_("Хината"), who_color="#e8a97e", image="hinata")
define kaede = Character(_("Каэдэ"), who_color="#b3b9e8", image="kaede")
define daichi = Character(_("Дайти"), who_color="#e0c078", image="daichi")
define mio = Character(_("Мио"), who_color="#d9c3a0", image="mio")

## Unnamed people: the crowd, the survivors behind the door, the thing in the dark.
define crowd = Character(_("Голос в толпе"), who_color="#8a8f96")
define stranger = Character(_("Незнакомец"), who_color="#8a8f96")
define sailor = Character(_("Матрос"), who_color="#8a8f96")
define teacher = Character(_("Учитель"), who_color="#8a8f96")
define someone = Character(_("Кто-то"), who_color="#8a8f96")

## Ren's interior voice. No name box, italic, slightly cooler than narration.
define think = Character(None, what_italic=True, what_color="#c2cedb")
