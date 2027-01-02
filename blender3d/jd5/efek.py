"""Part 5 (kolom Efek naskah): ketukan bambu 5x s07 @ketukannya; hit s11 @satu; rumble s15 @Badannya; hit s17 @nutup; ketukan 1x s22 @dua."""
import sys, os
def ketuk(X, shot, a, n, db=-8.5, jarak=.5, gema=(1.2, .20, 3400)): [X.taruh(shot, a + i * jarak, 'bambu', db, gema=gema) for i in range(n)]
def efek(X):
    t, alas = X.taruh, X.alas; luar = (.3, .06, 5200); dalam = (1.8, .28, 2400); ada = lambda s, k, l: X.K.get(s, {}).get(k, l); D = lambda s: X.A[s][1] if s in X.A else 0
    alas('s01a', 's04b', 'angin', -22, hi=2400); alas('s05a', 's06b', 'jangkrik', -28); alas('s07a', 's08a', 'angin', -24, hi=2000); alas('s09a', 's11a', 'jangkrik', -26); alas('s12a', 's14b', 'angin', -25, hi=2200); alas('s15a', 's16b', 'ruang', -26, nada=.7); alas('s17b', 's17b', 'jangkrik', -26); alas('s18a', 's18b', 'kampung', -26) if 'kampung' in getattr(X, 'ada', ()) else None
    ketuk(X, 's07b', max(.25, ada('s07b', 'ketukannya', .7)), 5, jarak=.44)
    t('s11a', ada('s11a', 'satu', .5), 'cinematic-drum-big', -8, hi=1500, gema=dalam)
    t('s15b', max(.05, ada('s15b', 'badannya', .1)), 'impact-deep-soft', -8, nada=.62, gema=(2.4, .34, 800), hi=700); t('s15b', .5, 'kain', -15, nada=.5, hi=2200, gema=luar)
    t('s17a', max(.05, ada('s17a', 'nutup', .9) - .1), 'cinematic-drum-big', -8, hi=1500, gema=dalam); t('s17a', max(.1, ada('s17a', 'nutup', .9) - .2), 'kain', -13, nada=.7, hi=4200, gema=luar)
    t('s20b', max(.6, ada('s20b', 'akhirnya', 1.6)), 'kain', -17); ketuk(X, 's22a', ada('s22a', 'dua', 1.4) + .35, 1, -8) if D('s22a') > ada('s22a', 'dua', 1.4) + .4 else ketuk(X, 's22b', .15, 1, -8)
