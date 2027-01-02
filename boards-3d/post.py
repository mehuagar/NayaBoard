import sys
sys.path.insert(0, '/home/claude/kit'); sys.dont_write_bytecode = True
from kit import *

D = '/home/claude/ladoo/out/'


def scene(k, head, size, c, c2, note=''):
    """Full-bleed board picture, headline on top, logo bottom left."""
    return (f'<img src="file://{D}{k}.png" style="position:absolute;inset:0;width:1080px;height:1350px">'
            f'<div style="position:absolute;left:84px;right:84px;top:96px;color:{c}"><h1 style="font-size:{size}px">{head}</h1></div>'
            f'<div style="position:absolute;left:90px;bottom:80px;color:{c}">{logo(c, c2, 54)}</div>')


end = pg(O, W, (
    '<h1 style="font-size:150px;margin-top:40px">Font pehle bolta hai.</h1>'
    f'<h1 style="font-size:150px;margin-top:56px;color:{I}">Aap baad mein.</h1>'
    '<p style="font-size:48px;font-weight:600;margin-top:84px;max-width:800px">Aapke board ka font kya bol raha hai? '
    'Photo DM karo, hum sach batayenge.</p>'
    + foot(W, I, 'phataphat.xyz')))

render({'sat-02-jan-post': [
    scene('bhoot', 'Laddoo milega<br>ya bhoot?', 128, I, O),
    scene('bank', 'Laddoo lena hai ya loan?', 122, I, O),
    scene('shaadi', 'Shaadi kiski hai?', 138, I, O),
    scene('app', 'Laddoo khaana hai ya download karna hai?', 110, I, O),
    scene('sahi', 'Haan.<br>Ab lagi bhook.', 138, W, O),
    end]}, '/home/claude/ig/extra')
