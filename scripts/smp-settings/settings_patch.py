"""Prepare proposed UTF-8 SMP edits in memory. No server or filesystem writes."""
import re
import yaml

def transform(path, text):
    def once(pattern, replacement):
        nonlocal text
        text, n = re.subn(pattern, replacement, text, flags=re.M)
        if n != 1:
            raise ValueError(f"{path}: expected exactly one match, got {n}")
    text = text.replace("\r\n", "\n")
    yaml.safe_load(text)
    if path == "config/paper-world-defaults.yml":
        for key in ("fix-items-merging-through-walls", "only-merge-items-horizontally"):
            once(r"^( *" + key + r": *)false(?= *(?:#.*)?$)", r"\g<1>true")
    elif path == "plugins/osNewbie/config.yml":
        once(r"^( *disableTime: *)5s(?= *(?:#.*)?$)", r"\g<1>10s")
    elif path == "plugins/ChatEmojis/config.yml":
        if ":heart:" in text: raise ValueError("heart alias in use")
        once(r"^( *heart: *\n +emoticon: *)<3(?= *$)", r"\g<1>':heart:'")
    elif path == "plugins/LumaTrivia/config.yml":
        once(r"^( +mute-incorrect: *\n +enabled: *)true(?= *$)", r"\g<1>false")
        for tier, amount in (("easy",5),("medium",10),("hard",15)):
            if "balance" in yaml.safe_load(text)["rewards"][tier]: raise ValueError("existing balance")
            cmd = re.escape("""'give @a[name="%player%"] raw_gold """ + str(amount) + "'")
            once(r"^( +" + tier + r": *\n)( +)commands: *\n +- " + cmd + r" *$",
                 r"\1\2commands: []\n\2balance: " + str(amount))
    else:
        raise ValueError("unsupported path")
    yaml.safe_load(text)
    return text
