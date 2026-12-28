# Reel Craft

An agent skill for making vertical reels people want to finish: idea, hook, beat sheet, music, edit, sound, safe zones, review and export. Works for any subject.

Rules carry a mark where their source matters: stated by Instagram, judged by a creator on a real edit, or craft judgement not yet tested on audience data.

## Install (Hermes Agent)
```bash
git clone https://github.com/Goodrich347/reel-craft.git ~/.hermes/skills/media/reel-craft
```
Then ask: "Use reel-craft to make a reel about ...". Other agents that read `SKILL.md` files can use the same folder.

## Scripts
Need Python 3 and ffmpeg (`pip install numpy pillow`).

| Script | Use |
|---|---|
| `scripts/beat_grid.py TRACK` | tempo, first beat and energy of each bar |
| `scripts/safe_zone_sheet.py VIDEO OUT.jpg [--ad]` | contact sheet with Instagram's interface areas in red |

<div dir="rtl">

## فارسی
اسکیلی برای ساخت ریلز جذاب با هر موضوعی: از ایده و هوک تا موسیقی، تدوین و خروجی. بعد از نصب کافی است بنویسی: «با reel-craft یک ریل درباره ی ... بساز».

</div>

## License
MIT
