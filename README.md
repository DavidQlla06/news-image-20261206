# news-image-20261206 — The Daily World

Entry for the [make.fun news-image-20261206](https://make.fun/bounty/news-image-20261206) competition: one image summing up the world's news of Sunday 6 December 2026.

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/DavidQlla06/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/DavidQlla06/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image summing up the world's news of **Sunday 6 December 2026**,
drawn as a newspaper front page (1024x1024 PNG).

## Stories in the image

1. **Fort Hood — Firing squad (lead).** Former Army Maj. Nidal Hasan, who
   killed 13 people in the 2009 Fort Hood shooting, was executed by a
   14-soldier firing squad on Saturday afternoon and pronounced dead at
   1:17 p.m. local time — the US military's first execution since 1961.
   President Trump called it "an act of justice". (USA Today, CNN —
   Saturday 5 Dec 1:17 p.m. CT, i.e. Sunday 6 Dec 03:17 WITA.)
2. **Pakistan — Siege ends at Reko Diq.** Gunmen stormed Barrick's
   copper-gold mine in Balochistan, taking about 30 workers hostage. The
   siege ended Saturday night: eight hostages executed (one Australian,
   two South Africans, five Pakistanis) and all seven gunmen killed; more
   than 1,000 staff brought to safety. (CNN, AP — operation ended
   Saturday night, 5 Dec, i.e. early Sunday 6 Dec WITA.)
3. **Bitcoin — Quantum plunge.** Bitcoin crashed below $41,000 on Saturday,
   its lowest since January 2024, as fears that AI and quantum computing
   could one day break its encryption sparked panic selling; over 530,000
   traders liquidated in a day. It later steadied near $43,300.
   (Cryptonews, TradingView — low $40,833 at 13:09 UTC Sat 5 Dec, i.e.
   Sunday 6 Dec 00:09 in Sydney.)
4. **Beirut — Protests without end.** Hezbollah chief Naim Qassem vowed
   open-ended protests as supporters blocked Beirut's roads for a fifth
   day over a court case on the group's explosives; riot police were
   wounded by a grenade and 80+ security personnel have been hurt since
   Tuesday. (Reuters — Saturday 5 Dec, speech reported into Sunday 6 Dec
   WITA.)
5. **Chess — Game 10 today.** World champion Gukesh, trailing challenger
   Sindarov 3.5–5.5 with five games left, has White in Geneva at 3 p.m.
   today and must win; he has yet to win a game in the match.
   (Chess.com/FIDE — scheduled Sunday 6 December, written as scheduled,
   not as played.)

All five stories were verified against live reporting on 6 December 2026.
Deliberately excluded (wrong date for this edition): the Trump–Xi–Putin
trilateral summit (Thursday 4 Dec, Shenzhen), Mike Waltz named press
secretary (Friday night 4 Dec US), the Fujian tunnel fire (Friday evening
5 Dec China time — 5 Dec in every timezone), and the Bolton sentencing /
US jobs report (Friday 4 Dec, used in the 5 Dec edition).

## How it works

- `generate.py` draws `entry.png` with Pillow (local build step only).
- `main.py` is copy-only: it copies the finished `entry.png` to
  `/output/entry.png`. It never regenerates the image, uses no network,
  and two runs produce byte-identical output.

## License

MIT — see LICENSE.
