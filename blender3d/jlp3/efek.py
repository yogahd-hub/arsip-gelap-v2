"""Efek Part 3 dari naskah: siulan s03 @Siulannya, s10 @siulan, s12 @dalam, s18 @Semuanya; hit s14 @masuk; gedoran s16 @Kugedor; derit s17 @kebuka."""
def efek(X):
    t, alas = X.taruh, X.alas; kamar = (.6, .16, 4200); lorong = (1.3, .24, 3600); besar = (1.4, .26, 2600); D = lambda s: X.A[s][1] if s in X.A else 0
    def ada(s, k, lain): return X.K.get(s, {}).get(k, lain)
    def siul(s, a, db, lama=3.0, hi=2600, g=lorong, keluar=.6): t(s, a, 'siulan', db, pot=(0, lama), masuk=.35, keluar=keluar, gema=g, hi=hi)
    alas('s01a', 's03b', 'ruang', -26, nada=.8); alas('s04a', 's08b', 'ruang', -28); alas('s09a', 's19a', 'ruang', -26, nada=.8); alas('s19b', 's19b', 'angin', -22, hi=2000); alas('s20b', 's20b', 'angin', -22, hi=2000)
    t('s01a', .4, 'derit_1', -18, nada=.85, gema=lorong, hi=2800); [t('s03a', a, f'kayu_{i % 4 + 1}', -20, nada=1.2, gema=lorong) for i, a in enumerate((.3, .75, 1.2, 1.65, 2.1)) if a < D('s03a') - .1]; siul('s03b', .02, -14, 2.6, 1500, besar); t('s04a', max(.5, ada('s04a', 'ngunci', 2.0)), 'kunci', -14, gema=kamar)
    t('s06a', .6, 'kain', -20, nada=1.4, gema=kamar); siul('s10a', max(.05, ada('s10a', 'siulan', 1.1) - .05), -11, 3.8, 2600, kamar); siul('s12a', max(.05, ada('s12a', 'dalam', 1.0) - .1), -8.5, 3.0, 3200, kamar)
    t('s13b', .5, 'kain', -19, gema=kamar); t('s14a', max(.05, ada('s14a', 'masuk', .6) - .05), 'cinematic-drum-big', -8, hi=1500, gema=(1.8, .28, 2400)); [t('s16b', .08 + .27 * i, 'impact-deep-soft', -11, nada=1.6 + .1 * (i % 2), gema=lorong, hi=2600) for i in range(7) if .08 + .27 * i < D('s16b') - .15]
    t('s17a', max(.05, ada('s17a', 'kebuka', .6) - .15), 'derit_2', -11, nada=.9, gema=lorong, hi=3200); [t('s18a', a, 'derit_1', -17, nada=n, gema=lorong, hi=3000) for a, n in ((.2, .9), (.58, 1.05), (.96, .8))]; siul('s18c', .02, -8.5, 3.6, 3000); t('s19a', max(.1, ada('s19a', 'nyala', 2.4) - .12), 'kayu_1', -20, nada=1.8, gema=lorong)
