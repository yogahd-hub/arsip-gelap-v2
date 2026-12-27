"""Efek Part 4 dari naskah: rumble s09 @cariin, ting s13 @layarnya, siulan s16 @siulannya, derit s17 @dibuka, hit s17 @berdiri, siulan s18 @masuk."""
def efek(X):
    t, alas = X.taruh, X.alas; kamar = (.6, .16, 4200); lorong = (1.3, .24, 3600); besar = (1.4, .26, 2600); D = lambda s: X.A[s][1] if s in X.A else 0
    def ada(s, k, lain): return X.K.get(s, {}).get(k, lain)
    def siul(s, a, db, lama=3.0, hi=2600, g=lorong, keluar=.6, nada=1.0): t(s, a, 'siulan', db, nada=nada, pot=(0, lama), masuk=.35, keluar=keluar, gema=g, hi=hi)
    alas('s01a', 's02b', 'ruang', -26, nada=.8); alas('s03a', 's07b', 'ruang', -28); alas('s08a', 's08b', 'ruang', -26, nada=.8); alas('s09a', 's20c', 'ruang', -27, nada=.9)
    [t('s01a', a, f'kayu_{i % 4 + 1}', -21, nada=1.15, gema=lorong) for i, a in enumerate((.4, .9, 1.4, 1.9, 2.4, 2.9)) if a < D('s01a') - .2]; t('s03a', 1.15, 'impact-deep-soft', -16, nada=1.5, gema=kamar, hi=1700); t('s04a', .12, 'kunci', -13, gema=kamar); t('s10a', 2.1, 'kayu_3', -19, nada=1.9, gema=kamar)
    t('s09b', max(.05, ada('s09b', 'cariin', 1.0) - .1), 'cinematic-drum-big', -10, nada=.75, hi=800, gema=(1.8, .28, 1800)); t('s13a', .55, 'kunci', -17, nada=2.4, pot=(0, .25), gema=kamar) if 'ting' not in getattr(X, 'S', {}) else t('s13a', .55, 'ting', -14, gema=kamar)
    siul('s16b', max(.02, ada('s16b', 'siulannya', .05) - .05), -8.5, 3.7, 2400); siul('s16b', .9, -11, 2.8, 2000, nada=.84); siul('s16b', 1.6, -11, 2.2, 3000, nada=1.12)
    t('s17a', max(.05, ada('s17a', 'dibuka', .5) + .3), 'derit_2', -11, nada=.85, gema=kamar, hi=3200); t('s17b', max(.02, ada('s17b', 'berdiri', .05) - .03), 'cinematic-drum-big', -7.5, hi=1500, gema=(1.8, .28, 2400)); siul('s18b', max(.05, ada('s18b', 'masuk', .2) - .1), -9, 3.8, 2600, kamar); t('s19b', .1, 'kunci', -17, nada=.75, gema=kamar)
