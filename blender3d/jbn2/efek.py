"""Part 2. Bunyi gamelan dan gelang kaki dari jbn1. Kolom Efek: gamelan sedang s01 s11 (tipis terus s01-s12), gelang kaki s04 s06 s08 s13, hit s05 @Bedaknya, rumble s16 @Nyari."""
import importlib.util, os
_q = importlib.util.spec_from_file_location('ef1n', os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/jbn1/efek.py'); _m = importlib.util.module_from_spec(_q); _q.loader.exec_module(_m); langkah = _m.langkah
def efek(X):
    t, alas = X.taruh, X.alas; ada = lambda s, k, l: X.K.get(s, {}).get(k, l); D = lambda s: X.A[s][1]; dalam = (1.8, .28, 2400)
    alas('s01a', 's03b', 'gamelan_sedang', -18); alas('s04a', 's12b', 'gamelan_sedang', -21); alas('s13a', 's13a', 'gamelan_pelan', -26, turun=2.0); alas('s14a', 's15c', 'jangkrik', -33, hi=3000); alas('s16a', 's16b', 'angin', -25, hi=2200); alas('s18a', 's19c', 'angin', -25, hi=3000); alas('s20c', 's20c', 'jangkrik', -27)
    langkah(X, 's04b', .1, 4); t('s05a', max(.05, ada('s05a', 'bedaknya', 1.6) - .05), 'cinematic-drum-big', -9, hi=1500, gema=dalam); langkah(X, 's05b', .6, 4, db=-16); langkah(X, 's06a', .3, 8, .46); langkah(X, 's08a', .1, 5, .40); langkah(X, 's08b', .2, 3, db=-13); langkah(X, 's09a', .3, 2, .8, -16); langkah(X, 's09b', .3, 4, .85, -16)
    [langkah(X, 's13a', .2 + i * .46, 1, db=-12 - 1.6 * i) for i in range(7)]; t('s14b', 1.25, 'mendarat', -14); t('s16b', max(.05, ada('s16b', 'nyari', .1)), 'impact-deep-soft', -9, nada=.62, gema=(2.4, .34, 800), hi=700)
