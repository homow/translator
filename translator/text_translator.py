from argostranslate import translate

def translate_text(text):
    from_lang = next(filter(lambda x: x.code == "en", translate.get_installed_languages()))
    to_lang = next(filter(lambda x: x.code == "fa", translate.get_installed_languages()))
    return from_lang.get_translation(to_lang).translate(text)
