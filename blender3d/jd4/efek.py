"""Part 4 (kolom Efek naskah): ketukan bambu 3x s04 @ketukan, 2x s12 @ketukan, 1x s17 @ketukan; rumble s09 @Wewe; derit s14 @kebuka; hit s14 @masuk. bambu.wav = berkas Part 1."""
def ketuk(X, shot, a, n, db=-8.5, jarak=.5, gema=(1.2, .20, 3400)): [X.taruh(shot, a + i * jarak, 'bambu', db, gema=gema) for i in range(n)]
def efek(X):
    t, alas = X.taruh, X.alas; rumah = (.4, .12, 3800); luar = (.3, .06, 5200); ada = lambda s, k, l: X.K.get(s, {}).get(k, l); D = lambda s: X.A[s][1] if s in X.A else 0; dalam = (1.8, .28, 2400)
    alas('s01a', 's04a', 'angin', -22, hi=2600); alas('s05a', 's07b', 'jangkrik', -28); alas('s08a', 's08b', 'ruang', -30); alas('s10a', 's11b', 'jangkrik', -28); alas('s12b', 's18b', 'ruang', -27, nada=.8); alas('s19a', 's19a', 'jangkrik', -24); alas('s20b', 's20b', 'angin', -21, hi=2200)
    [t('s01a', a, f'kayu_{i % 4 + 1}', -20, nada=.7, gema=luar, hi=900) for i, a in enumerate((.35, .8, 1.25, 1.7, 2.15, 2.6, 3.05, 3.5)) if a < D('s01a') - .1]
    ketuk(X, 's04a', ada('s04a', 'ketukan', .89), 3); t('s05a', .12, 'derit_1', -14, nada=.9, pot=(0, 1.0), keluar=.3, gema=rumah); t('s09a', max(.05, ada('s09a', 'wewe', 1.4) - .1), 'impact-deep-soft', -9, nada=.7, gema=(2.0, .3, 900), hi=700)
    ketuk(X, 's12b', ada('s12b', 'ketukan', .05), 2, gema=(.5, .16, 3000)); t('s13a', .12, 'jari', -14, nada=1.5, gema=rumah); t('s14a', max(.05, ada('s14a', 'kebuka', .8) - .55), 'derit_3', -9, nada=.72, keluar=.4, gema=rumah); t('s14a', max(.3, ada('s14a', 'masuk', 2.0) - .06), 'cinematic-drum-big', -8, hi=1500, gema=dalam)
    t('s15b', .15, 'kain', -14, nada=.6, gema=rumah, hi=2600); ketuk(X, 's17a', ada('s17a', 'ketukan', .46), 1, -8); t('s20c', max(.2, D('s20c') * .4), 'kain', -17, gema=rumah)
