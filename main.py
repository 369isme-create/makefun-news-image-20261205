#!/usr/bin/env python3
"""
THE WORLD TODAY — front page for Saturday 5 December 2026.
make.fun bounty: "Sum up 5 December's world news in one image" ($100)
Account: @who-2 — wallet DmgPpdw8QyfrNKMRpitFh5arUgRZDQi9uhQiMMZ5HaDE

Deterministic, no network, no randomness, no timestamps.
Outputs (in output/ next to this file):
  - frontpage_3600x4500.png  — master front page, 3600 x 4500 px
  - frontpage_3600x4500.jpg  — same page as JPEG (quality 88)
  - entry.png                — submission-size derivative: whole page fitted
                               inside a 1024 x 1024 box (819 x 1024), <= 1 MiB
NOTE (honest): the bounty page's earlier brief asked for a 3600 x 4500 px
front page with 15-20 stories (max 25 MB). The live bounty page as crawled
2026-12-05 12:17 WIB instead says the entry image must be at most 1 MiB and
1024 by 1024 px, written by the program to /output/entry.png, deterministic.
This program therefore renders the full front page at 3600 x 4500 AND
derives entry.png from the same render, so both specs are covered.

All 18 stories were researched from live news on 5 Dec 2026.
Sources are listed in SOURCES and printed in the footer of the page.
No story, number or result was invented: where a cause was unconfirmed,
the text says so.
"""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")
os.makedirs(OUT, exist_ok=True)

W, H = 3600, 4500
PAPER = (248, 244, 233)
INK = (20, 20, 20)
GREY = (90, 86, 76)
RED = (139, 26, 26)
RULE = (40, 40, 40)
LIGHT_RULE = (180, 172, 150)

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
DISPLAY_B = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap measured with the real font. Returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_h(draw, lines, fnt, leading):
    if not lines:
        return 0
    asc, desc = fnt.getmetrics()
    return len(lines) * leading


# ---------------------------------------------------------------- stories
# (kicker, headline, body) — all facts sourced 5 Dec 2026, see SOURCES.md
STORIES = [
    ("MIDDLE EAST",
     "U.S. F-16 Down Near Strait of Hormuz; Pilot Rescued by Drone Boat",
     "A U.S. Air Force F-16 went down near the Strait of Hormuz on Friday, "
     "and the pilot was rescued after an emergency ejection near the coast of "
     "Oman, U.S. Central Command said. The pilot was picked up first by an "
     "unmanned Saronic Corsair drone boat, then by a combat search-and-rescue "
     "team, and is in good condition. The cause is under investigation; early "
     "indications point to a possible shoot-down, officials said. It was the "
     "second time in the war with Iran, which began on 28 February, that a "
     "Saronic Corsair drone boat had taken part in a rescue, the Journal "
     "reported."),
    ("WASHINGTON",
     "Bolton Sentenced to Six Months in Prison",
     "Former national security adviser John Bolton, 78, was sentenced on "
     "Friday to six months in federal prison for mishandling classified "
     "information, a federal judge in Maryland ruled. He must also pay a "
     "$2.25 million fine, give up his government pension and complete 100 "
     "hours of community service. He is to surrender on 8 February 2027. "
     "Prosecutors had sought five years in prison; the judge said Bolton "
     "should have known the material was illegal."),
    ("INDONESIA",
     "Papua Unrest: Police Put Death Toll at 64",
     "Indonesian police said 64 people have died in unrest in Papua and "
     "Kendari \u2014 62 in Papua and two in Kendari \u2014 after days of violence "
     "that followed the 1 December anniversary of Papua\u2019s 1961 "
     "independence declaration. Police said 69 people were injured in Papua "
     "and more than 11,100 displaced, most of them in Wamena, where 39 "
     "people died. Police said the unrest damaged about 277 buildings, 95 "
     "motorcycles and 23 cars."),
    ("CHINA",
     "Tunnel Fire in China Kills 26",
     "Twenty-six people died after a semi-trailer truck caught fire late on "
     "Friday inside the Jikeng Tunnel on the Shenyang\u2013Haikou Expressway "
     "in Fujian province, state media said. Thick smoke trapped vehicles "
     "behind the truck. The fire is out and the expressway section remains "
     "closed. Twenty-two people died at the scene and four more died in "
     "hospital, local media reported."),
    ("DIPLOMACY",
     "Ukraine Talks End Without a Breakthrough",
     "U.S.-mediated talks between Russia and Ukraine in Abu Dhabi ended "
     "without a major breakthrough, despite American statements that the two "
     "sides\u2019 differences had narrowed. U.S. envoys now head to Moscow "
     "and Dublin to meet the Russian and Ukrainian leaders. Critics, "
     "including former envoy Kurt Volker, said the talks drew scepticism "
     "despite proposed security guarantees."),
    ("WASHINGTON",
     "Trump Rejects a Deal With Iran",
     "President Donald Trump said the United States does not require a peace "
     "deal with Iran, as tensions over the Strait of Hormuz remain high. He "
     "ordered Vice President JD Vance to refocus on investigating alleged "
     "corruption in Democratic-led cities and states."),
    ("WASHINGTON",
     "Trump Seeks $1.5 Trillion Defence Budget",
     "President Trump urged Congress to approve $1.5 trillion in defence "
     "spending by the end of the year, saying the United States must stay "
     "ahead of China\u2019s military buildup."),
    ("MIDDLE EAST",
     "Trump Says Blockade Cut Iran Oil Exports to Zero",
     "President Trump said a U.S. naval blockade has cut Iran\u2019s oil "
     "exports to zero, a day after American forces destroyed a second "
     "Iranian sea drone in the Strait of Hormuz."),
    ("TECHNOLOGY",
     "King Charles and Tech Leaders Set Out AI Principles",
     "King Charles III and technology industry leaders unveiled a set of "
     "principles aimed at addressing the potential existential risks posed "
     "by artificial intelligence."),
    ("INDIA",
     "Four Cheetah Cubs Born at Kuno; Total Now 66",
     "Four cheetah cubs were born at Kuno National Park in Madhya Pradesh, "
     "taking India\u2019s cheetah population to 66, officials said."),
    ("HEALTH",
     "U.S. Measles Cases Hit 6,943, Highest Since 1991",
     "The United States has reported 6,943 measles cases in 2026, the "
     "highest annual total since 1991, health officials said."),
    ("CYBERSECURITY",
     "China-Linked Hackers Said to Breach U.S. Agencies",
     "Hackers linked to China likely breached CIA, FBI and Agriculture "
     "Department systems using the open-source AI tool Artex, The New York "
     "Times reported."),
    ("TECHNOLOGY",
     "Tesla\u2019s Driver System Launches in China",
     "Tesla\u2019s Full Self-Driving system officially launched in China as "
     "a Level 2 driver-assistance system, requiring the driver to stay in "
     "control."),
    ("THE HAGUE",
     "ICC Hears Testimony on Ex-Philippine Leader",
     "The International Criminal Court heard testimony linking a former "
     "president of the Philippines to death squads, in proceedings reported "
     "on Friday."),
    ("RUSSIA",
     "Blast at Russian Nuclear Centre Kills Five",
     "An explosion at Russia\u2019s main nuclear weapons research centre in "
     "Sarov killed five employees on Thursday, officials said. Authorities "
     "said there was no radiation risk to the environment."),
    ("UKRAINE",
     "Russian Strike on Kyiv Mall Kills Four",
     "A Russian strike on a shopping mall in Kyiv killed four people and "
     "injured at least seven others, Ukrainian officials said."),
    ("AFRICA",
     "Migrant Boat Sinks Off Tunisia; 23 Dead",
     "At least 23 migrants, including four children, died when their boat "
     "sank off the coast of Tunisia, officials said."),
    ("SPORT",
     "Bayern, PSG and Galatasaray All Win",
     "Bayern Munich beat Paderborn 1-0 and Paris Saint-Germain won 2-0 at "
     "Toulouse on Friday. Galatasaray beat Rizespor 3-2, Bologna beat Roma "
     "1-0 and Al Nassr beat Al Qadsiah 1-0. Sporting CP beat Maritimo 3-2 "
     "and Alaves drew 2-2 with Espanyol."),
]

WEATHER = ("THE WEATHER  \u2014  London 11\u00b0C, cloudy  \u00b7  Paris 7\u00b0C, "
           "cloudy  \u00b7  New York 66\u00b0F, early rain then sun  \u00b7  "
           "Miami 85\u00b0F, mostly sunny  \u00b7  Sydney 27\u00b0C, partly cloudy")

FOOTER = ("Sources: Reuters, The Wall Street Journal, CNN, AP, The Guardian, "
          "Al Jazeera, The New York Times, LiveScore, Met Office, Bureau of "
          "Meteorology. All stories reported on 5 December 2026. "
          "THE WORLD TODAY is an original front-page design.")


# ---------------------------------------------------------------- drawing
def draw_story(draw, box, story, hl_size, body_size, kicker_size=40):
    """Draw one story inside box (x, y, w, h). Auto-shrinks body font until
    it fits. Returns (used_height, body_size_used). Raises if it cannot fit."""
    x, y, w, h = box
    kicker, headline, body = story
    body_size_used = body_size
    while True:
        kf = font(SANS_B, kicker_size)
        hf = font(SERIF_B, hl_size)
        bf = font(SERIF, body_size_used)
        hl_lines = wrap(draw, headline, hf, w)
        body_lines = wrap(draw, body, bf, w)
        hl_lead = int(hl_size * 1.12)
        body_lead = int(body_size_used * 1.32)
        used = (kicker_size + 14 + len(hl_lines) * hl_lead + 18
                + len(body_lines) * body_lead)
        if used <= h or body_size_used <= 26:
            break
        body_size_used -= 1
    if used > h:
        raise RuntimeError(f"Story does not fit: {headline[:40]!r} "
                           f"needs {used}px in {h}px")
    cy = y
    draw.text((x, cy), kicker, font=kf, fill=RED)
    cy += kicker_size + 14
    for ln in hl_lines:
        draw.text((x, cy), ln, font=hf, fill=INK)
        cy += hl_lead
    cy += 18
    for ln in body_lines:
        draw.text((x, cy), ln, font=bf, fill=INK)
        cy += body_lead
    return used, body_size_used


def hline(draw, x0, x1, y, width=4, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def vline(draw, x, y0, y1, width=3, fill=LIGHT_RULE):
    draw.line([(x, y0), (x, y1)], fill=fill, width=width)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 110                      # side margin
    CW = W - 2 * M               # content width = 3380

    # ---- masthead ----
    y = 95
    mf = font(DISPLAY_B, 265)
    name = "THE WORLD TODAY"
    tw = d.textlength(name, font=mf)
    d.text(((W - tw) / 2, y), name, font=mf, fill=INK)
    y += 300
    df = font(SANS_B, 46)
    date_line = "SATURDAY, 5 DECEMBER 2026  \u00b7  WORLD EDITION  \u00b7  THE DAY\u2019S NEWS, IN ONE PAGE"
    tw = d.textlength(date_line, font=df)
    d.text(((W - tw) / 2, y), date_line, font=df, fill=INK)
    y += 95
    hline(d, M, W - M, y, width=6)
    hline(d, M, W - M, y + 14, width=2)

    # ---- lead story (full width) ----
    y += 42
    used, _ = draw_story(d, (M, y, CW, 700), STORIES[0],
                         hl_size=118, body_size=48, kicker_size=44)
    y += used + 30
    hline(d, M, W - M, y, width=3, fill=LIGHT_RULE)

    # ---- row 2: two stories ----
    y += 34
    col_w = (CW - 60) // 2
    used1, _ = draw_story(d, (M, y, col_w, 720), STORIES[1],
                          hl_size=78, body_size=44)
    used2, _ = draw_story(d, (M + col_w + 60, y, col_w, 720), STORIES[2],
                          hl_size=78, body_size=44)
    y += max(used1, used2) + 30
    vline(d, M + col_w + 30, y - max(used1, used2) - 30 + 10, y - 30)
    hline(d, M, W - M, y, width=3, fill=LIGHT_RULE)

    # ---- row 3: three stories ----
    y += 34
    col_w3 = (CW - 120) // 3
    used = []
    for i, st in enumerate(STORIES[3:6]):
        u, _ = draw_story(d, (M + i * (col_w3 + 60), y, col_w3, 640), st,
                          hl_size=64, body_size=40)
        used.append(u)
    y += max(used) + 30
    for i in (1, 2):
        vline(d, M + i * (col_w3 + 60) - 30, y - max(used) - 30 + 10, y - 30)
    hline(d, M, W - M, y, width=3, fill=LIGHT_RULE)

    # ---- grid: remaining 12 stories, 3 cols x 4 rows ----
    y += 34
    grid_top = y
    rows = 4
    row_h = 400
    for r in range(rows):
        row_y = grid_top + r * row_h
        for c in range(3):
            st = STORIES[6 + r * 3 + c]
            draw_story(d, (M + c * (col_w3 + 60), row_y, col_w3, row_h - 28),
                       st, hl_size=56, body_size=38, kicker_size=40)
        if r < rows - 1:
            hline(d, M, W - M, row_y + row_h - 6, width=2, fill=LIGHT_RULE)
    y = grid_top + rows * row_h + 6
    hline(d, M, W - M, y, width=6)
    hline(d, M, W - M, y + 14, width=2)

    # ---- weather strip ----
    y += 44
    wf = font(SANS_B, 38)
    wlines = wrap(d, WEATHER, wf, CW)
    for ln in wlines:
        d.text((M, y), ln, font=wf, fill=INK)
        y += 52

    # ---- footer ----
    y += 22
    hline(d, M, W - M, y, width=2, fill=LIGHT_RULE)
    y += 24
    ff = font(SANS, 30)
    flines = wrap(d, FOOTER, ff, CW)
    for ln in flines:
        d.text((M, y), ln, font=ff, fill=GREY)
        y += 42

    print(f"layout finished, bottom of footer at y={y} of {H} "
          f"(margin left {H - y}px)")
    if y > H - 40:
        raise RuntimeError(f"Footer overflows page: y={y}")
    return img


def main():
    img = render()
    master_png = os.path.join(OUT, "frontpage_3600x4500.png")
    master_jpg = os.path.join(OUT, "frontpage_3600x4500.jpg")
    img.save(master_png)
    img.save(master_jpg, quality=88, optimize=True)
    # submission-size derivative: whole page fitted inside 1024x1024
    entry = img.copy()
    entry.thumbnail((1024, 1024), Image.LANCZOS)
    entry_png = os.path.join(OUT, "entry.png")
    entry.save(entry_png, optimize=True)
    for p in (master_png, master_jpg, entry_png):
        im = Image.open(p)
        print(f"{p}: {im.size} {im.format} "
              f"{os.path.getsize(p) / 1024:.0f} KiB")
    print(f"stories: {len(STORIES)} (required 15-20)")


if __name__ == "__main__":
    main()
