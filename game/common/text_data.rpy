## Текст новелл как данные.
##
## Каждая реплика вызывается как `$ say_line(кто, "роман/файл:ключ", "текст")`.
## Текст ищется в `text/<роман>/<файл>.json`, который грузится тем же загрузчиком,
## что и картинки: файл в кэше контента читается первым, вшитый в сборку — запасной.
## Ключ не найден или файла нет — произносится вшитый текст, поэтому игра читается
## ровно так же, как раньше, даже без сети.
##
## Смена номера контента на ходу (`cdn_switch`) сбрасывает кэш по ключу версии, и
## следующая же реплика берётся из новых данных.

init -50 python:

    import json

    text_blocks = {}

    def text_block(key):
        """
        The dictionary for "rom/car:chapter" — one chapter file, read once per
        content version.
        """

        head, _, lookup = key.partition(":")
        rom, _, chapter = head.partition("/")
        if not (rom and chapter and lookup):
            return {}

        stamp = (rom, chapter, getattr(renpy.store, "cdn_content", 0))
        cached = text_blocks.get(stamp)
        if cached is not None:
            return cached

        path = "text/%s/%s.json" % (rom, chapter)
        block = {}

        try:
            with renpy.open_file(path) as fh:
                block = json.loads(fh.read().decode("utf-8")) or {}
        except Exception:
            block = {}

        text_blocks[stamp] = block
        return block

    def text_language():
        """
        "ru" for the original, "english" when the player picked the translation.
        """

        prefs = getattr(renpy.store, "_preferences", None)
        return getattr(prefs, "language", None) or "ru"

    def say_line(character, key, fallback):
        """
        Speak one line, preferring the data over the copy compiled into the build.
        A block is either a plain sentence or a dictionary of languages.
        """

        entry = text_block(key).get(key.partition(":")[2])

        ## A translated line is a mapping of languages. `isinstance(..., dict)` is
        ## useless here: the store rebinds `dict` to its rollback-aware subclass.
        if hasattr(entry, "get"):
            line = entry.get(text_language()) or entry.get("ru") or fallback
        else:
            line = entry or fallback

        renpy.say(character, line)

    def text_missing(key):
        """
        True when the data does not carry this line, so a build can be checked
        against its JSON without opening both.
        """

        return key.partition(":")[2] not in text_block(key)
