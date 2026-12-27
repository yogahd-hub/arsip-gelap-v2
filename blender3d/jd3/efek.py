"""Part 3 (kolom Efek naskah): ketukan bambu 4x @ngetuk (s09), hit s10 @papan, s14 @Danu, s17 @Lala, rumble s16 @lengannya. bambu.wav = berkas Part 1."""
def ketuk(X, shot, a, n, db=-8.5, jarak=.5, gema=(.9, .20, 3600)): [X.taruh(shot, a + i * jarak, 'bambu', db, gema=gema) for i in range(n)]
def efek(X):
    t, alas = X.taruh, X.alas; kamar = (.6, .14, 4200); ada = lambda s, k, l: X.K.get(s, {}).get(k, l); D = lambda s: X.A[s][1] if s in X.A else 0; dalam = (1.8, .28, 2400)
    alas('s01a', 's09a', 'jangkrik', -26); alas('s09b', 's13a', 'ruang', -27, nada=.8); alas('s14a', 's20c', 'ruang', -28, nada=.9)
    t('s03a', .95, 'kunci', -10, pot=(0, .5), gema=kamar); t('s03b', .15, 'derit_2', -15, nada=.75, keluar=.4, gema=kamar); t('s04a', .4, 'kain', -17, gema=kamar); t('s06b', .3, 'kain', -19, nada=1.3, gema=kamar)
    a = ada('s09a', 'mati', 1.4); t('s09a', max(.1, a - .02), 'saklar', -11, nada=.8, gema=kamar); ketuk(X, 's09b', ada('s09b', 'ngetuk', .68), 4)
    t('s10b', max(.05, ada('s10b', 'papan', 1.3) - .04), 'cinematic-drum-big', -8, hi=1400, gema=dalam); t('s14a', max(.1, ada('s14a', 'nyala', .66) - .1), 'saklar', -11, gema=kamar); t('s14a', max(.3, ada('s14a', 'danu', 1.6) - .04), 'cinematic-drum-big', -8, hi=1500, gema=dalam)
    t('s16b', max(.05, ada('s16b', 'lengannya', .4) - .1), 'impact-deep-soft', -9, nada=.7, gema=(2.0, .3, 900), hi=700); t('s17a', max(.1, ada('s17a', 'lala', 1.08) - .04), 'cinematic-drum-big', -8, hi=1500, gema=dalam); t('s19b', .8, 'kain', -17, gema=kamar)
