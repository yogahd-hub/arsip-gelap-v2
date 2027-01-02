"""Efek Ibu Pulang Part 4, dari naskah: rumble s08 @Mukanya, derit s11 @kuganjal, langkah berat s12, tiga ketukan di jeda s13, hit s15 @jatuh dan s16 @Dimas. s16-s19 hampir hening: hanya hit itu dan suasana ruang yang sangat pelan."""
KT = (.18, .72, 1.26)      # sama dengan scenes.KT
def efek(X):
    t, alas = X.taruh, X.alas; kamar = (.6, .16, 4200); besar = (1.2, .24, 3200); luar = (1.0, .14, 3800); D = lambda s: X.A[s][1] if s in X.A else 0
    def ada(s, k, lain): return X.K.get(s, {}).get(k, lain)
    alas('s01a', 's05b', 'angin', -23, hi=1600); alas('s06a', 's06b', 'ruang', -28); alas('s07a', 's08c', 'angin', -20, hi=2600); alas('s09a', 's10b', 'ruang', -28); alas('s11a', 's12b', 'angin', -21, hi=1700); alas('s13a', 's20b', 'ruang', -28, nada=.8)
    def berat(s, a, db, g=kamar, hi=1800):
        if 0 <= a < D(s) - .12: t(s, a, 'mendarat', db, nada=.62, gema=g, hi=hi); t(s, a, 'impact-deep-soft', db - 2, nada=.8, gema=g, hi=700)
    [t('s01a', a, 'kain', -20) for a in (.15, .8, 1.4)]; t('s02b', .3, 'derit_1', -19, nada=.8, gema=besar, hi=2800); a = .95; t('s04c', a, 'impact-deep-soft', -11, nada=1.1, gema=kamar, hi=1300); t('s04c', .3, 'kain', -17, gema=kamar); t('s05b', .2, 'kain', -21, gema=kamar)
    a = min(D('s06a') - .9, 2.3); t('s06a', a + .22, 'impact-deep-soft', -16, nada=1.5, gema=kamar, hi=1600); t('s06a', a + .20, 'kain', -19, gema=kamar); t('s07b', .3, 'kain', -23, gema=luar)
    t('s08b', max(.02, ada('s08b', 'mukanya', .1) - .05), 'bass-rumble-medium', -9.5, hi=1000); [t('s08c', q, 'mendarat', -19, nada=1.2 + .05 * (i % 2), gema=luar, hi=3200) for i, q in enumerate((.15, .55, .95, 1.35, 1.75, 2.15)) if q < D('s08c') - .1]
    [t('s09a', q, f'kayu_{i % 4 + 1}', -22, gema=kamar) for i, q in enumerate((1.3, 1.75, 2.2))]; t('s10a', .4, 'kain', -20, gema=kamar)
    k = max(.05, ada('s11b', 'kuganjal', 1.6)); t('s11b', .15, 'derit_3', -18, nada=.7, gema=kamar, hi=2600); t('s11b', k, 'derit_2', -11, nada=.62, gema=besar, hi=2800); t('s11b', D('s11b') - .5, 'impact-deep-soft', -14, nada=1.2, gema=kamar, hi=1400); t('s11a', .4, 'derit_1', -20, nada=.75, gema=besar, hi=2600)
    b = max(.55, min(1.4, ada('s12a', 'bunyinya', 1.0))); [berat('s12a', q, -9) for q in (b, b + 1.25, b + 2.5)]; [berat('s12b', q * D('s12b'), -11) for q in (.22, .52, .82)]; berat('s13a', max(.55, ada('s13a', 'berhenti', .5)), -10)
    for q in KT: t('s13b', q, 'pintu1', -7.2, gema=(.9, .24, 4200)); t('s13b', q, 'impact-deep-soft', -11.5, nada=1.1, gema=(.9, .24, 900), hi=700)
    t('s15a', max(.1, ada('s15a', 'kegeser', .8) - .3), 'kain', -19, gema=kamar); a = max(.22, ada('s15b', 'jatuh', .5)); t('s15b', a, 'pintu1', -10, nada=.8, gema=besar, hi=2600); t('s15b', a, 'cinematic-drum-big', -9.5, hi=1300, gema=(1.2, .24, 2400)); t('s15b', max(a + .45, ada('s15b', 'kebuka', 1.6) - .35), 'kain', -21, gema=kamar)
    t('s16b', max(.02, ada('s16b', 'dimas', .1) - .04), 'cinematic-drum-big', -7.5, hi=1500, gema=(1.8, .28, 2400))
