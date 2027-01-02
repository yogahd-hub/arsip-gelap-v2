"""Efek Part 2 dari naskah: siulan s11 @siulan, s12 @kenceng, s16 @angin, s18 @menjauh; rumble s14 @Tumitnya; derit s15 @gerak."""
def efek(X):
    t, alas = X.taruh, X.alas; kamar = (.6, .16, 4200); lorong = (1.3, .24, 3600); besar = (1.4, .26, 2600); D = lambda s: X.A[s][1] if s in X.A else 0
    def ada(s, k, lain): return X.K.get(s, {}).get(k, lain)
    def siul(s, a, db, lama=3.0, hi=2600, g=lorong, keluar=.6): t(s, a, 'siulan', db, pot=(0, lama), masuk=.35, keluar=keluar, gema=g, hi=hi)
    alas('s01a', 's02b', 'ruang', -26, nada=.8); alas('s03a', 's09b', 'ruang', -28); alas('s10a', 's19a', 'ruang', -26, nada=.8); alas('s19b', 's19b', 'angin', -22, hi=2000)
    t('s01a', .35, 'derit_1', -18, nada=.9, gema=kamar, hi=2800); t('s01a', 1.3, 'pintu', -15, gema=kamar, hi=2200) if 'pintu' in getattr(X, 'S', {}) else t('s01a', 1.3, 'impact-deep-soft', -17, nada=1.5, gema=kamar, hi=1600)
    [t('s06b', a, f'kayu_{i % 4 + 1}', -22, gema=lorong) for i, a in enumerate((.35, .85, 1.35))]; t('s09b', .8, 'kain', -20, gema=kamar); t('s10a', .2, 'kunci', -14, gema=kamar); t('s10a', .8, 'kunci', -14, nada=1.08, gema=kamar); t('s10b', 1.15, 'kayu_2', -15, nada=.8, gema=kamar)
    siul('s11a', max(.05, ada('s11a', 'siulan', 1.4) - .05), -14, 4.2, 1500); siul('s12a', max(.05, ada('s12a', 'kenceng', 1.0) - .5), -9.5, 2.5, 2600, keluar=.25)
    t('s14a', .05, 'cinematic-drum-big', -9, nada=.8, hi=900, gema=(1.8, .28, 1800)); t('s15a', max(.05, ada('s15a', 'gerak', .6) - .08), 'derit_2', -11, nada=1.15, gema=kamar, hi=3200); t('s15b', .60, 'impact-deep-soft', -12, nada=1.25, gema=kamar, hi=1700)
    siul('s16a', max(.05, ada('s16a', 'angin', 1.5) - .1), -10, 3.8, 3000, kamar); siul('s18a', .05, -14, 2.6, 1500, besar, 1.6); t('s18a', max(.3, ada('s18a', 'nyala', 2.1) - .12), 'getar', -17, gema=kamar) if 'getar' in getattr(X, 'S', {}) else None
