"""Efek suara Part 4 tulis ulang: hit @kubanting, derit @kubuka, rumble @lagi, stinger @tudungnya, detak @Matiin dari naskah + bunyi benda yang terlihat."""
def efek(X):
    t, alas, w = X.taruh, X.alas, X.w; dalam = (.6, .18, 4500); besar = (1.0, .22, 4500); semen = (1.8, .30, 3200)
    alas('s01a', 's06b', 'ruang', -28); alas('s07a', 's19b', 'ruang', -26, nada=.8)
    [t('s02a', a, f'kayu_{i + 1}', -19, nada=.85, gema=besar) for i, a in enumerate((.4, 1.5))]; [t('s03a', a, f'kayu_{i + 1}', -23, gema=besar) for i, a in enumerate((.5, 1.3, 2.1))]
    t('s04a', .6, 'kayu_3', -20, nada=.85, gema=besar); t('s04b', .95, 'kait', -19, gema=dalam)
    t('s05a', max(.55, w('s05a', 'kubanting')) - .02, 'impact-deep-firm', -10, gema=besar); t('s05b', .55, 'kunci', -16, gema=dalam)
    t('s06a', .95, 'kain', -23); t('s06b', .70, 'kait', -15, nada=.8, gema=dalam)
    t('s07a', max(.3, w('s07a', 'kubuka') - .1), 'derit_1', -12, gema=(1.6, .35, 3500)); [t('s07b', a, f'batu_{i + 1}', -21, gema=semen) for i, a in enumerate((.35, 1.05, 1.75))]
    t('s08a', .95, 'kain', -19, gema=semen); g = w('s11b', 'bunyi') - 1.0; [t('s11b', max(.15, g) + a, 'phone-ring-modern', -19, hi=2800, gema=semen, pot=(0, .8)) for a in (0, 1.1) if max(.15, g) + a + .3 < X.A['s11b'][1]]
    t('s13b', w('s13b', 'lagi'), 'bass-rumble-medium', -12, hi=700); t('s13b', 1.1, 'batu_4', -18, nada=.8, gema=semen)
    t('s14a', .4, 'kain', -23, gema=semen); t('s15a', .35, 'kain', -19, gema=semen); t('s15a', w('s15a', 'tudungnya'), 'cinematic-drum-big', -12, hi=1300, gema=semen)
    t('s17b', 1.35, 'impact-deep-soft', -15, gema=semen); t('s19a', .95, 'saklar', -25, nada=1.2, gema=dalam)
