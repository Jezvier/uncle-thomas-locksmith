"""
Uncle Thomas icon set (yellow rebrand, Dec 2026): solid two-colour drawings in the style of
the logo, based on hardware we actually work on in Singapore (HDB gate, push-pull digital
lock, safe dial, lever handle plate, letterbox bank, shop shutter).

48x48 viewBox. Main shape = currentColor. Class "a" = accent (--ico-a, mustard),
class "w" = the paper behind it (--ico-w, white). CSS sets the three colours.
Use: icons.svg("safe") or icons.svg("star", cls="bi", fill=True)
"""


def _dots(xs, ys, r=1.5):
    return "".join(f'<circle class="a" cx="{x}" cy="{y}" r="{r}"/>' for y in ys for x in xs)


def _slats(x, w, ys, h=1.5):
    return "".join(f'<path class="w" d="M{x} {y}h{w}v{h}h-{w}z"/>' for y in ys)


_HANDSET = "M6.6 10.8a15.1 15.1 0 0 0 6.600 6.600l2.200-2.200a1 1 0 0 1 1-.25 11.400 11.400 0 0 0 3.600.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.500a1 1 0 0 1 1 1c0 1.250.2 2.450.57 3.570a1 1 0 0 1-.25 1z"

PATHS = {
    # HDB front door behind its metal gate
    "door": '<path d="M8 3h32v42H8z"/><path class="a" d="M12 7h24v38H12z"/>'
            '<path d="M15.500 7h2v38h-2zM21 7h2v38h-2zM26.500 7h2v38h-2zM32 7h2v38h-2z"/><path d="M12 15h24v2.500H12zM12 37h24v2.500H12z"/>'
            '<path d="M27 21.500h11v11H27z"/><path class="w" d="M32.500 24a2 2 0 0 1 1 3.700l.5 2.800h-3l.5-2.800a2 2 0 0 1 1-3.700z"/>',
    # push-pull digital lock
    "keypad": '<rect x="13" y="2" width="22" height="44" rx="5"/>' + _dots((18.5, 24, 29.5), (8.5, 13.5, 18.5)) +
              '<rect class="w" x="18" y="24" width="12" height="18" rx="3"/><rect class="a" x="21" y="26.500" width="6" height="13" rx="2"/>',
    # digital lock going on, with the screwdriver
    "wrench": '<rect x="4" y="3" width="21" height="42" rx="5"/>' + _dots((9.5, 14.5, 19.5), (9.5, 14.5, 19.5)) +
              '<rect class="w" x="9" y="26" width="11" height="14" rx="3"/><rect x="12" y="28.500" width="5" height="9" rx="1.500"/>'
              '<rect class="a" x="32" y="3" width="11" height="18" rx="4"/><path d="M36 21h3v17l1.500 2v5h-6v-5l1.500-2z"/>',
    # safe with combination dial
    "safe": '<path d="M7 38h8v6H7zM33 38h8v6h-8z"/><rect x="3" y="4" width="42" height="36" rx="3"/>'
            '<path class="w" fill-rule="evenodd" d="M7.500 8.500h33v27h-33zM9 10v24h30V10z"/><circle class="a" cx="20.500" cy="22" r="8.500"/>'
            '<path d="M19.700 13.500h1.600v3.500h-1.600zM19.700 27h1.600v3.500h-1.600zM12 21.200h3.500v1.600H12zM25.500 21.200H29v1.600h-3.500z"/><circle cx="20.500" cy="22" r="3.200"/>'
            '<rect class="a" x="33" y="14.500" width="3" height="15" rx="1.500"/>',
    # car, side on, with door handle
    "car": '<path d="M2 34v-7.500c0-2 1.200-3.300 3-3.700l7.500-1.600 6-8.200c1.100-1.500 2.500-2.200 4.300-2.200H33c2 0 3.400.8 4.400 2.400l5 8.300 1.600.7c1.300.6 2 1.600 2 3V34c0 1.300-.8 2-2 2H4c-1.200 0-2-.7-2-2z"/>'
           '<path class="w" d="M17 21l4.200-5.800c.5-.7 1-1 1.900-1h3.400V21zM29 14.200h3.400c1 0 1.700.4 2.200 1.200L38 21h-9z"/>'
           '<path class="a" d="M30 25h5.500v2H30zM2 27h3.500v3H2z"/><circle class="w" cx="13" cy="36" r="7"/><circle cx="13" cy="36" r="5.300"/><circle class="a" cx="13" cy="36" r="2"/>'
           '<circle class="w" cx="36" cy="36" r="7"/><circle cx="36" cy="36" r="5.300"/><circle class="a" cx="36" cy="36" r="2"/>',
    # lever handle on its backplate
    "lock": '<rect x="24" y="2" width="16" height="44" rx="3"/><path class="a" d="M7 13h25a5 5 0 1 1 0 8H11.500A4.500 4.500 0 0 1 7 16.500z"/><circle cx="32" cy="17" r="1.800"/>'
            '<path class="w" d="M32 29a4 4 0 0 1 2 7.500l1 5.500h-6l1-5.500a4 4 0 0 1 2-7.500z"/>',
    # HDB letterbox bank, one box in yellow
    "mailbox": '<rect x="2" y="5" width="44" height="38" rx="2.500"/>'
               + "".join(f'<path class="{"a" if (x, y) == (18.5, 25) else "w"}" d="M{x} {y}h11v14h-11z"/><path d="M{x + 2} {y + 3}h7v2h-7z"/><circle cx="{x + 5.5}" cy="{y + 9.5}" r="1.400"/>'
                         for y in (9, 25) for x in (5, 18.5, 32)),
    # shopfront with the shutter down
    "building": '<path d="M3 4h42v10H3z"/><path class="a" d="M9 7.500h30v3H9z"/><path d="M6 16h36v28H6z"/>' + _slats(9, 30, (19.5, 23.5, 27.5, 31.5))
                + '<path class="a" d="M19 35h10v9H19z"/><path d="M24 36.800a1.700 1.700 0 0 1 .9 3.100l.5 2.600h-2.800l.5-2.600a1.700 1.700 0 0 1 .9-3.100z"/>',
    "key": '<path fill-rule="evenodd" d="M15 4a13 13 0 0 1 11.700 18.600L44 40v5h-7v-4h-4v-4h-4v-4l-6.500-6.300A13 13 0 1 1 15 4zm-3 6a4 4 0 1 0 .01 0z"/>',
    "clock": '<circle cx="24" cy="24" r="21"/><path class="a" d="M22 10h4v13l8 5-2 3.500-10-6.300z"/>',
    "tag": '<path fill-rule="evenodd" d="M4 4h20l20 20-20 20L4 24zm9 5a4 4 0 1 0 .01 0z"/>',
    "shield": '<path d="M24 2l18 6v15c0 11-7.500 19-18 23C13.500 42 6 34 6 23V8z"/><path class="a" d="M14 24l3-3 5 5 9.500-10 3 3L22 32z"/>',
    "idcard": '<rect x="2" y="8" width="44" height="32" rx="3"/><circle class="a" cx="15" cy="20" r="4.500"/><path class="a" d="M7 34c0-5 3.500-8 8-8s8 3 8 8z"/><path class="w" d="M28 17h13v2.500H28zM28 23h13v2.500H28zM28 29h8v2.500h-8z"/>',
    "check": '<circle cx="24" cy="24" r="21"/><path class="a" d="M12.500 25l3-3 6 6 11-12 3 3-14 15z"/>',
    "award": '<path d="M14 26l-4 20 14-7 14 7-4-20z"/><circle cx="24" cy="18" r="15"/><circle class="a" cx="24" cy="18" r="9"/>',
    # small one-colour icons for contact rows and buttons
    "mail": '<path d="M3 9h42L24 27z"/><path d="M3 14v25h42V14L24 32z"/>',
    "phone": f'<path transform="scale(2)" d="{_HANDSET}"/>',
    # chat bubble with a handset: reads as WhatsApp without copying its logo file
    "chat": f'<path fill-rule="evenodd" d="M24 3a21 21 0 0 1 0 42 21 21 0 0 1-10-2.500L3 45l2.700-10.700A21 21 0 0 1 24 3z"/><path class="k" transform="translate(11.500 11.500) scale(1.040)" d="{_HANDSET}"/>',
    "star": '<path d="M24 3l6.300 13.200 14.500 1.900-10.600 10 2.700 14.400L24 35.500l-12.900 7 2.700-14.400-10.600-10 14.500-1.900z"/>',
}


def svg(name, cls="ico-svg", fill=False):
    return f'<svg class="{cls}" viewBox="0 0 48 48" fill="currentColor" aria-hidden="true">{PATHS[name]}</svg>'
