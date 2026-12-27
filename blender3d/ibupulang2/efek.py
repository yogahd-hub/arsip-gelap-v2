"""Efek Ibu Pulang Part 2: langkah berat pocong (s10 @bunyi, s11 @naik, s14 @pindah), tiga ketukan di jeda s12 dan s16, rumble s15 @tepat, hit s17 @nempel, detik layar pilihan s19."""
KT = (.18, .72, 1.26)      # sama dengan scenes.KT
def efek(X):
    t, alas, w = X.taruh, X.alas, X.w; kamar = (.6, .16, 4200); luar = (1.0, .14, 3800); jauh = (1.3, .30, 1500); D = lambda s: X.A[s][1]
    alas('s02b', 's02b', 'jangkrik', -20, hi=5200); alas('s03a', 's09b', 'ruang', -28); alas('s10a', 's19b', 'ruang', -26, nada=.8); [alas(s, s, 'angin', -21, hi=1800) for s in ('s10b', 's11a', 's14a', 's17a')]
    def berat(s, a, db, g=luar, hi=1500):
        if 0 <= a < D(s) - .12: t(s, a, 'mendarat', db, nada=.62, gema=g, hi=hi); t(s, a, 'impact-deep-soft', db - 2, nada=.8, gema=g, hi=700)
    t('s03a', .15, 'kain', -24); t('s03a', 1.1, 'kain', -25); [t('s05a', a, f'kayu_{i % 4 + 1}', -20, gema=kamar) for i, a in enumerate((.35, .8, 1.25, 1.7)) if a < D('s05a') - .1]; [t('s05b', a, 'kait', -17, nada=.9, gema=kamar) for a in (.65, 1.86) if a < D('s05b') - .2]
    t('s06b', .45, 'kain', -21); t('s08c', .3, 'kain', -23); t('s09b', .25, 'kain', -20, gema=kamar)
    b = w('s10a', 'bunyi'); [berat('s10a', b + a, -14, jauh, 900) for a in (-.04, 1.0, 2.0)]; [berat('s10b', a, -11) for a in (.55, 1.50, 2.45, 3.4)]
    [berat('s11a', a, -9.5, kamar, 2200) for a in (.60, 1.75, 2.9)]; g = w('s11b', 'gelas'); [berat('s11b', a, -13, jauh, 900) for a in (max(.12, g - .05), g + 1.10, g + 2.2)]; [t('s11b', max(.12, g - .05) + a, 'foley-glass-touch', -20, nada=1.1, gema=kamar) for a in (.05, 1.18)]
    def ketuk(s, m0, db, kaca=False):
        for k in KT:
            if kaca: t(s, m0 + k, 'kaca1', db, nada=.72, gema=(.7, .20, 6500)); t(s, m0 + k, 'ketuklembut', db - 1, nada=1.35, gema=(.7, .20, 5200))
            else: t(s, m0 + k, 'pintu1', db, gema=(.9, .24, 4200)); t(s, m0 + k, 'impact-deep-soft', db - 5, nada=1.1, gema=(.9, .24, 900), hi=700)
    ketuk('s12b', 0, -7.5); ketuk('s16a', w('s16a', 'diketuk') + X.lama('s16a', 'diketuk'), -7.5, True)
    p = w('s14a', 'pindah') if 'pindah' in X.K['s14a'] else 1.8; [berat('s14a', a, -11) for a in (1.05, 1.80, 2.55, 3.3)]; [berat('s14b', a, -14, jauh, 900) for a in (.45, 1.25, 2.05)]; berat('s15a', .32, -11, kamar, 1300)
    t('s15a', max(.02, w('s15a', 'tepat') - .1), 'bass-rumble-medium', -11, hi=900); t('s15b', .5, 'kain', -22, gema=kamar); t('s16c', .4, 'kain', -20, gema=kamar)
    t('s17a', max(.14, w('s17a', 'nempel') - .02), 'cinematic-drum-big', -8, hi=1500, gema=(1.4, .26, 2600)); t('s18b', .35, 'kain', -23, gema=kamar); t('s19b', .7, 'kait', -21, nada=1.1, gema=kamar)
