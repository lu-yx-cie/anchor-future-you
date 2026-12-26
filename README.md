<div align="center">

<a href="https://lu-yx-cie.github.io/anchor-future-you/"><img src="og-image.png" alt="Wander far. Come back easy. The words float over a sunset sea." width="100%"></a>

# Anchor

**Your future self, anchoring you.**

Anchor floats beside your work, notices the moment you drift,<br>and hands you the way back, with one thing already done.

### [Try the live demo →](https://lu-yx-cie.github.io/anchor-future-you/)

No install, no account. Turn your sound on.

</div>

---

## Why Anchor

Blockers treat every detour as a failure. But wandering is how good ideas happen. The hard part is coming back.

So Anchor doesn't lock you out. It knows your goal, sees when you've really drifted, and returns you with a hand instead of a scolding. The one doing it is **you, a little further along**: the person you described wanting to become.

| It knows | It notices | It returns |
|:--|:--|:--|
| **Your goal.** One sentence, in your words. | **The drift.** Tabs, typing, pointer, pings. | **The way back.** With one thing already done. |

### Three ways back

| | What you get | For example | Costs you |
|:--|:--|:--|:--|
| **Ask me** | The right question | "Which slide feels weakest right now?" | A few words |
| **Ideas** | Three small doors | "Write the conclusion first, in 3 sentences." | One pick |
| **Done for you** | The heavy lift | "I summarized your 3 unread tabs." | One click |

## See it work

<table>
<tr>
<td width="50%"><img src="docs/demo-writing.jpg" alt="Future You offers a line from the open papers after an essay sentence is rewritten three times"><br><b>It reads what you write.</b> Rewrite a line three times and it finds you something useful in the papers you left open.</td>
<td width="50%"><img src="docs/demo-engineer.jpg" alt="Future You has traced a failing test to line 13 and staged a fix"><br><b>It remembers the bug.</b> Same test, same failure, three runs. It traces the line and stages the fix for your OK.</td>
</tr>
<tr>
<td><img src="docs/demo-avatar.jpg" alt="The avatar builder, with hairstyles, attire, skin tones and outfit colours"><br><b>It looks like you.</b> 24 hairstyles, glasses, facial hair and cultural or religious attire. Or let Mother Ocean or Father Ocean guide you.</td>
<td><img src="docs/demo-review.jpg" alt="The review panel, with focused minutes and best hours"><br><b>It shows you the day.</b> Minutes focused, minutes recovered, your best hours, and how often it spoke up.</td>
</tr>
</table>

<details>
<summary><b>All 11 parts of the demo</b></summary>
<br>

1. **Sign in, three ways.** Phone, email or Google (simulated).
2. **Tell it who you are, and who you want to be.** Your dream life, in your own words.
3. **Meet future You.** Build your companion.
4. **Choose how it talks to you.** Gentle, direct or playful.
5. **Connect your tools.** 48 apps for school, work and industry (simulated).
6. **It reads what you write.** The words, the stalls and the deletes.
7. **It notices the drift.** Linger on a distraction and it brings the work to you.
8. **It guards the door.** Distracting messages wait for your break.
9. **It ends the fiddling.** Five look changes and no new words? It locks a theme.
10. **It remembers the bug.** Three failed runs, one staged fix.
11. **It shows you the day.** Your rhythm, at a glance.

Follow the glowing cursor, or take over and explore.

</details>

## A sky that keeps your time

The page opens in the sky you'd see outside your window, and drifts from day to night with you.

<table>
<tr>
<td><img src="docs/sky-day.jpg" alt="The page by day"><br><div align="center">Day</div></td>
<td><img src="docs/sky-sunset.jpg" alt="The page at sunset"><br><div align="center">Sunset</div></td>
</tr>
<tr>
<td><img src="docs/sky-dusk.jpg" alt="The page at dusk"><br><div align="center">Dusk</div></td>
<td><img src="docs/sky-night.jpg" alt="The page at night, with the Northern Dipper and the North Star"><br><div align="center">Night</div></td>
</tr>
</table>

Little things to find:

- **Swipe through "Wander far."** The letters scatter, then find their way back.
- **Flip the toggle beside the title** to trade the wind for a softer tide.
- **Mix your own sound.** Waves and harmony each have a slider.
- **Look for the North Star** at night.

## Grounded in research

In a [three-week CHI 2026 field study](https://dl.acm.org/doi/10.1145/3772318.3791404) (KAIST and UT Austin, 22 people), an AI focus assistant cut off-task time by 37% compared with simple reminders. That study tested a different assistant, not Anchor. Anchor is built to keep that gain and drop the interruptions.

## What's real here

This is an early product demo, and we'd rather be clear about it.

- **Simulated:** sign-in, codes, connected apps, documents, numbers and Future You's replies. The page never reads your real screen, tabs or files.
- **Real:** the waitlist. What you type into that form is sent to the Anchor team, and to no one else on this page.
- **On your device:** sound settings and tour progress are remembered in your own browser.

## Under the hood

One hand-written page. No framework, no packages, no build tools beyond a short Python script.

- **The sky and sea** are drawn live on canvas, and the text colours follow them.
- **The avatars** are vector drawings assembled in code, so every combination works.
- **Motion** calms down when your device asks for reduced motion.
- **Fonts** (Newsreader and Schibsted Grotesk) come from Google Fonts.

### Run it on your computer

```bash
git clone https://github.com/lu-yx-cie/anchor-future-you.git
```
```bash
cd anchor-future-you
```
```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000>.

### Change it

Edit `src/anchor.html`, then rebuild `index.html`:

```bash
python3 build.py
```

| File | What it does |
|:--|:--|
| `src/anchor.html` | The page itself. Edit this one. |
| `index.html` | The published page. Built for you, so don't edit it by hand. |
| `build.py`, `site.config` | The build script, and the site and waitlist addresses it fills in |
| `audio/` | Waves and harmony |
| `docs/` | The pictures in this README |
| `waitlist-sheet.gs` | The Google Sheets script behind the waitlist |
| [`SETUP.md`](SETUP.md) | How to publish it and connect your own waitlist |

> Making your own copy? Change both addresses in `site.config` first, or your sign-ups will go to our waitlist.

## Credits

- **Waves:** Klong Muang Beach, Thailand, at night, [recorded by Felix Blume](https://archive.org/details/aporee_47950_54511). Public domain.
- **Harmony:** ["Heavenly Drone" by Seth_Makes_Sounds](https://freesound.org/people/Seth_Makes_Sounds/sounds/859271/). CC0.

No licence has been chosen for the code and design yet, so please ask before reusing them.

---

<div align="center">

*"The person you're becoming is already waiting for you. We make it easy."*

**[Meet your future self →](https://lu-yx-cie.github.io/anchor-future-you/)**

</div>
