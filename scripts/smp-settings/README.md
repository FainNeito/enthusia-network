# SMP settings migration

Use Python 3 and PyYAML. Run `python scripts/smp-settings/test_settings_patch.py`.
Call `settings_patch.transform(relative_path, text)` on copies and review the returned YAML diff. Retain the original files for rollback.

* Paper restricts merging through walls and between elevations.
* osNewbie gives players ten seconds to confirm.
* ChatEmojis uses `:heart:` to leave `<3` to RoseChat. Verify filter permissions in game.
* Apply the trivia settings with LumaTrivia PR #2 and a working Vault economy. Keep points and replace raw gold with balance payments. Restore the previous config when rolling back the jar.
