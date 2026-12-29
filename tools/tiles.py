"""The brand tiles, the same on every design page. up = path to the top folder."""
def tiles(up=''):
    t = lambda m, c, img, name, on: f'<button class="{c} tap" data-mode="{m}" aria-pressed="{on}"><img src="{up}assets/{img}" alt="{name}"><span class="say"><svg class="on" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.500"/></svg><span class="on">{m.title()}</span><span class="off">Switch to {m}</span></span></button>'
    return '<div class="brands" role="group" aria-label="Light or dark">' + t('light', 'b-light', 'kinsppl-logo.png', 'Kinsppl', 'true') + t('dark', 'b-dark', 'bluejesus-logo-dark.png', 'Bluejesus', 'false') + '</div>'
