"""Efek Ibu Pulang Part 1: langkah berat pocong (s14 @bunyi, s15 @dekat), rumble s16 @pagar, hit s19 @kami, ditambah bunyi benda yang terlihat."""
def efek(X):
    t, alas, w = X.taruh, X.alas, X.w; kamar = (.6, .16, 4200); luar = (1.0, .14, 3800); jauh = (1.3, .30, 1500)
    alas('s01b', 's01b', 'jangkrik', -20, hi=5200); alas('s02a', 's02b', 'jangkrik', -20, hi=5200); alas('s03a', 's06b', 'ruang', -28); alas('s09a', 's13b', 'ruang', -28); alas('s14a', 's19c', 'ruang', -26, nada=.8); alas('s15a', 's15b', 'angin', -21, hi=1800); alas('s16b', 's16c', 'angin', -21, hi=1800); alas('s19b', 's19b', 'angin', -21, hi=1800)
    def berat(s, a, db, g=luar, hi=1500): t(s, a, 'mendarat', db, nada=.62, gema=g, hi=hi); t(s, a, 'impact-deep-soft', db - 2, nada=.8, gema=g, hi=700)
    [t('s02a', a, f'batu_{i % 4 + 1}', -23, nada=.8, hi=2400) for i, a in enumerate((.5, 1.15, 1.8))]
    t('s06b', .55, 'kait', -25, nada=1.3, gema=kamar, hi=3000); t('s07b', .15, 'kain', -23)
    [t('s09a', .35 + i * .57, 'kait', -23, nada=1.5, gema=kamar, hi=3500) for i in range(4) if .35 + i * .57 + .3 < X.A['s09a'][1]]
    t('s12a', .4, 'kain', -21, gema=kamar); d = X.A['s14a'][1]; [berat('s14b', a, -13 - i, jauh, 900) for i, a in enumerate((max(.06, w('s14b', 'bunyi') - .05), w('s14b', 'bunyi') + 1.35)) if a + .3 < X.A['s14b'][1]]; berat('s14c', .32, -12, jauh, 900); t('s10c', .75, 'kait', -17, nada=.85, gema=kamar); t('s14b', .5, 'kain', -23, gema=kamar)
    [berat('s15a', a, -10) for a in (.62, 1.95, 3.3) if a + .15 < X.A['s15a'][1]]; [berat('s15b', a, -12) for a in (.75,)]
    t('s16a', .2, 'kain', -25, gema=kamar); t('s16b', max(.02, w('s16b', 'pagar') - .1), 'bass-rumble-medium', -11, hi=900)
    [t('s17a', a, f'kayu_{i + 1}', -18, gema=kamar) for i, a in enumerate((.22, .5, .78, 1.08))]; [t('s17b', a, 'kunci', -21, nada=1.2, gema=kamar) for a in (.55,)]
    [t('s18b', a, f'kayu_{i + 1}', -21, gema=kamar) for i, a in enumerate((.75, 1.3))]; t('s19a', .3, 'kain', -24, gema=kamar)
    berat('s19b', max(1.0, w('s19b', 'jendela') + .15), -11); t('s19b', w('s19b', 'kami') + .04, 'cinematic-drum-big', -8, hi=1400, gema=(1.6, .28, 2500))
