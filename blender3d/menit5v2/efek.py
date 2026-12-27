"""Efek suara Part 5: bel @nyala, stinger @langkah, hit @kubanting, ting @nyala dari naskah + bunyi benda yang terlihat."""
def efek(X):
    t, alas, w = X.taruh, X.alas, X.w; dalam = (.6, .18, 4500); besar = (1.0, .22, 4500); semen = (1.8, .30, 3200)
    alas('s01a', 's11b', 'ruang', -26, nada=.8); alas('s12a', 's15c', 'ruang', -28); alas('s16a', 's16b', 'ruang', -26, nada=.8); alas('s17a', 's19b', 'ruang', -28)
    t('s01a', w('s01a', 'kumatiin') + .52, 'saklar', -13, gema=semen)
    m = max(.45, w('s04c', 'mati')); t('s04a', max(.5, w('s04a', 'mati')), 'digital-power-down', -20, nada=1.5, gema=semen); t('s04c', m, 'saklar', -15, nada=.7, gema=semen)
    [t('s07a', a, f'batu_{i % 4 + 1}', -17, nada=.85, gema=semen) for i, a in enumerate((.45, 1.45, 2.45))]; t('s07b', .4, 'kain', -23, gema=semen)
    t('s08b', .3, 'kain', -22, gema=semen); n = max(.12, w('s09b', 'nyala') - .05)
    [t('s09b', n + a, 'phone-ring-modern', -14, hi=2600, gema=semen, pot=(0, .85)) for a in (0, 1.3) if n + a + .3 < X.A['s09b'][1]]; [t('s10a', a, 'phone-ring-modern', -17, hi=2200, gema=semen, pot=(0, .85)) for a in (0, 1.3)]
    t('s10a', w('s10a', 'langkah'), 'cinematic-drum-big', -11, hi=1300, gema=semen)
    [t('s11b', a, f'batu_{i % 4 + 1}', -18, gema=semen) for i, a in enumerate((.35, .75, 1.15, 1.55, 1.95, 2.35))]
    t('s12a', max(.75, w('s12a', 'kubanting')) - .02, 'impact-deep-firm', -10, gema=besar); t('s12b', max(.35, w('s12b', 'kugerendel') + .30) + .12, 'kait', -13, nada=.8, gema=dalam)
    t('s15a', max(.4, w('s15a', 'nyala') - .02), 'notification-message-in-soft', -15, gema=dalam)
    t('s16b', .5, 'derit_2', -20, hi=2500, gema=semen); [t('s17a', a, f'kayu_{i + 1}', -21, gema=besar) for i, a in enumerate((.4, 1.1))]
    t('s18a', .35, 'kain', -25); d = X.A['s19b'][1]; j = max(1.2, d - 1.55); t('s19b', .25, 'kait', -26, nada=1.7, gema=dalam); t('s19b', j + .43, 'kunci', -13, nada=1.5, gema=besar)
