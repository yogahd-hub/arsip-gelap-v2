"""Efek Ibu Pulang Part 5, dari naskah: derit s04 @kudorong + hit @berdiri, rumble s07 @matanya, hit s08 @dipegangnya, tiga ketukan di jeda s09, derit s13 @lemarinya + hit @kebuka, langkah berat s14-s15, angin s16 @lepas, rumble s17 @menjerit, hit s21 @Ibu. s22-s23 hening total: tanpa efek dan tanpa suasana."""
KT = (.18, .72, 1.26)      # sama dengan scenes.KT
def efek(X):
    t, alas = X.taruh, X.alas; kamar = (.6, .16, 4200); besar = (1.2, .24, 3200); luar = (1.0, .14, 3800); D = lambda s: X.A[s][1] if s in X.A else 0
    def ada(s, k, lain): return X.K.get(s, {}).get(k, lain)
    alas('s01a', 's12b', 'ruang', -28, nada=.8); alas('s13a', 's15b', 'angin', -23, hi=1600); alas('s16a', 's17b', 'ruang', -26, nada=.8); alas('s19a', 's19b', 'ruang', -28); alas('s20a', 's20b', 'angin', -20, hi=2600); alas('s21a', 's21b', 'angin', -22, hi=1700)
    def berat(s, a, db, g=kamar, hi=1800):
        if 0 <= a < D(s) - .10: t(s, a, 'mendarat', db, nada=.62, gema=g, hi=hi); t(s, a, 'impact-deep-soft', db - 2, nada=.8, gema=g, hi=700)
    def hit(s, a, db): t(s, max(.02, a), 'cinematic-drum-big', db, hi=1500, gema=(1.4, .26, 2400))
    t('s03a', 1.6, 'kain', -23, gema=kamar); [t('s03b', q, f'kayu_{i % 4 + 1}', -20, gema=kamar) for i, q in enumerate((.3, .95, 1.6, 2.25)) if q < D('s03b') - .15]
    k = max(.15, ada('s04a', 'kudorong', .7) - .1); t('s04a', k, 'derit_2', -11, nada=.62, gema=besar, hi=2800); hit('s04b', max(.35, ada('s04b', 'berdiri', .9) - .10), -9)
    t('s07b', max(.02, ada('s07b', 'matanya', .1) - .05), 'bass-rumble-medium', -10, hi=1000); a = max(.45, ada('s08a', 'dipegangnya', .7) - .05); hit('s08a', a, -8.5); t('s08a', a, 'kain', -18, gema=kamar)
    t('s09a', .60, 'impact-deep-soft', -13, nada=1.2, gema=kamar, hi=1500)
    for q in KT: t('s09b', q, 'pintu1', -7.2, gema=(.9, .24, 4200)); t('s09b', q, 'impact-deep-soft', -11.5, nada=1.1, gema=(.9, .24, 900), hi=700)
    t('s13a', max(.10, ada('s13a', 'lemarinya', .5) - .1), 'derit_2', -10.5, nada=.58, gema=besar, hi=2800); t('s13a', max(.6, D('s13a') - .75), 'derit_3', -14, nada=.7, gema=besar, hi=2600); a = max(.30, ada('s13b', 'kebuka', .9) - .12); hit('s13b', a, -7.5); t('s13b', a + .05, 'derit_1', -15, nada=.75, gema=besar, hi=2800); t('s13b', a + .22, 'impact-deep-firm', -11, nada=.85, gema=besar, hi=2000)
    berat('s14a', max(.70, ada('s14a', 'masuk', .5) + .20), -9); d0 = D('s15b'); [berat('s15b', q, -9.5) for q in (max(.55, .30 * d0), max(1.35, .66 * d0))]
    t('s16a', max(.05, ada('s16a', 'lepas', .6) - .1), 'reverse-whoosh-medium-soft', -15, nada=.7, gema=besar, hi=2200); t('s16a', .2, 'kain', -19, gema=kamar); [t('s16b', q, 'kain', -19, nada=.9 + .05 * (i % 3), gema=kamar) for i, q in enumerate((.1, .6, 1.1, 1.6, 2.1, 2.6)) if q < D('s16b') - .3]
    t('s17a', max(.02, ada('s17a', 'menjerit', .4) - .08), 'bass-rumble-medium', -9, hi=1100); a = max(.7, ada('s18a', 'jatuh', 1.9) - .25); t('s18a', a + .15, 'kain', -15, nada=.8, gema=kamar)
    t('s20a', .55, 'mendarat', -19, nada=1.1, gema=luar, hi=2600); t('s20a', 1.3, 'mendarat', -19, nada=1.0, gema=luar, hi=2600) if D('s20a') > 1.5 else None; t('s21a', .75, 'kain', -20, gema=kamar); hit('s21b', ada('s21b', 'ibu', .1) - .05, -8.5)
