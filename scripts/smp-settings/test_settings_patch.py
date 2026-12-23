from settings_patch import *
p = "plugins/"
for file, raw, result in [
 ("config/paper-world-defaults.yml","fix-items-merging-through-walls: false\nonly-merge-items-horizontally: false", "only-merge-items-horizontally: true"),
 (p+"osNewbie/config.yml","disableTimer:\n  disableTime: 5s # old","10s"),
 (p+"ChatEmojis/config.yml","heart:\n  emoticon: <3\n  emoji: '&c❤'",":heart:"),
]:
    out = transform(file, raw)
    assert result in out
    try: transform(file,out)
    except ValueError: pass
    else: raise AssertionError("expected refusal on repeated edit")
cfg="game:\n  mute-incorrect:\n    enabled: true\nrewards:\n"
for i, tier in enumerate(("easy","medium","hard"),1):
    cfg += f"""  {tier}:
    commands:
      - 'give @a[name="%player%"] raw_gold {i*5}'
    points: {i}
"""
out=yaml.safe_load(transform(p+"LumaTrivia/config.yml",cfg))
assert not out["game"]["mute-incorrect"]["enabled"]
for i,tier in enumerate(("easy","medium","hard"),1):
    assert out["rewards"][tier]==dict(balance=i*5,commands=[],points=i)
print("Four synthetic configuration transformations verified")
