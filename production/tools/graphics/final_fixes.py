# Final-check fixes (9 Dec 2026): labels sized to their text, footage-accurate
# date tags, credits that stay inside their half of a split, a title that fits
# the frame, an opaque caption panel over documents, and a clean end screen.
import sys; sys.path.insert(0, '/tmp/claude-0/s/442011283251/scratchpad/gfx')
from gfx import *

def _width(fig, ax, t):
    fig.canvas.draw()
    return t.get_window_extent(fig.canvas.get_renderer()).width

def credit(ax, text):
    T(ax, 80, 40, text, size=22, font=MONO, color='#D8D2C4', halo=True)

def tag(code, text, color, side='left', credit_text=None, max_right=None):
    """Top label: a box that fits its text. side='right' pins the box's right edge at 1843."""
    fig, ax = canvas(True)
    t = T(ax, 0, 973, text, size=36, font=HEAD, weight='bold', color=color)
    w = _width(fig, ax, t) + 60
    x0 = 80 if side == 'left' else 1843 - w
    if max_right is not None:
        assert x0 + w <= max_right, (code, x0 + w)
    t.set_x(x0 + 30)
    ax.add_patch(FancyBboxPatch((x0, 950), w, 72, boxstyle='round,pad=0,rounding_size=8',
                                fc='#000000', ec=color, lw=3, alpha=0.7))
    if credit_text:
        credit(ax, credit_text)
    save(fig, code, True)

FULL_CREDIT = 'Photo: Carol M. Highsmith, Library of Congress (no known restrictions)'
HALF_CREDIT = 'Photo: Carol M. Highsmith, Library of Congress'

# full-frame film labels
tag('LABEL_film_1973_san_diego', 'U.S. MARINE CORPS FILM · 1973 · SAN DIEGO', SD)
tag('LABEL_film_mid_1960s', 'U.S. MARINE CORPS FILM · MID-1960s', PAPER)
tag('B001_tag_film_early_1960s_parris_island', 'U.S. MARINE CORPS FILM · EARLY 1960s · PARRIS ISLAND', PI)
# full-frame stills (label + credit)
tag('LABEL_parris_island_today', 'PARRIS ISLAND · TODAY', PAPER, credit_text=FULL_CREDIT)
tag('LABEL_lowcountry_marsh_today', 'LOWCOUNTRY MARSH NEAR PARRIS ISLAND · TODAY', PAPER, credit_text=FULL_CREDIT)
tag('LABEL_us_capitol_today', 'U.S. CAPITOL · TODAY', PAPER, credit_text=FULL_CREDIT)
# split screens: each label and credit stays inside its own half (centre line at 960)
tag('LABEL_split_right_1973', '1973 FILM · SAN DIEGO', SD, side='right')
tag('LABEL_split_left_early_1960s', 'EARLY 1960s FILM · PARRIS ISLAND', PI, max_right=930)
tag('LABEL_split_left_1965', '1965 FILM · PARRIS ISLAND', PI, max_right=930)
tag('LABEL_split_left_marsh_today', 'MARSH NEAR PARRIS ISLAND · TODAY', PAPER, max_right=930, credit_text=HALF_CREDIT)

# B010: the big title must fit inside the frame
fig, ax = canvas(True)
size = 190
while True:
    t = T(ax, W / 2, 330, '“HOLLYWOOD MARINES”', size=size, font=HEAD, weight='heavy', ha='center', halo=True)
    if _width(fig, ax, t) <= 1600: break
    t.remove(); size -= 6
T(ax, W / 2, 240, 'what Parris Island Marines call the men from San Diego', size=46, weight='bold', ha='center', halo=True)
save(fig, 'B010_overlay_hollywood_marines', True)
print('B010 title size', size)

# lower thirds: near-opaque panel so document text underneath never shows through
def lower(code, title, sub=None, alpha=0.86):
    fig, ax = canvas(True)
    ax.add_patch(Rectangle((0, 110), W, 170 if sub else 120, color='#0E0F10', alpha=alpha, lw=0))
    ax.add_patch(Rectangle((120, 135), 8, 120 if sub else 70, color=GOLD, lw=0))
    T(ax, 160, 215 if sub else 155, title, size=56, font=HEAD, weight='bold')
    if sub: T(ax, 160, 150, sub, size=34, color='#D8D2C4')
    save(fig, code, True)
lower('B112_lower_third_van_horn', 'Pvt. P. Van Horn, of San Jose', 'fired the last round at Camp Matthews · 21 Aug 1964, 2:15 p.m.')
lower('B031_lower_third_closed_session', 'House Armed Services Committee', 'closed session · February 1966 · the Commandant testifies', alpha=0.62)

# B167 end screen: clean overlay for a darkened film background; nothing baked in
# where YouTube's end-screen elements will sit
fig, ax = canvas(True)
T(ax, W / 2, 930, 'From the record. If that was your era, help us get it right.', size=40, ha='center', color='#D8D2C4', halo=True)
save(fig, 'B167_end_overlay', True)
print('done')
