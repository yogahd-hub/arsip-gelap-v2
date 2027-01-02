"""Efek suara Part 2 tulis ulang: derit @kebuka, stinger @nengok, hit @kubanting, detak @Lari dari naskah + bunyi benda yang terlihat."""
def efek(X):
    t, alas, w = X.taruh, X.alas, X.w; dalam = (.6, .18, 4500); besar = (1.0, .22, 4500)
    alas('s01a', 's19b', 'ruang', -28)
    t('s03c', .25, 'kayu_1', -19, gema=besar); t('s03c', 1.05, 'kayu_3', -19, gema=besar)
    t('s04a', .75, 'kursi', -18, gema=dalam); t('s05a', w('s05a', 'gambarnya'), 'digital-power-down', -24, nada=1.4)
    t('s07a', w('s07a', 'kebuka') - .30, 'derit_1', -12, gema=(1.2, .3, 3500)); [t('s07b', a, f'kayu_{i + 1}', -19, nada=.85, gema=dalam) for i, a in enumerate((.35, 1.15))]; t('s07c', .15, 'kunci', -17, gema=dalam)
    t('s08a', .3, 'kain', -23); t('s08b', .25, 'kain', -22)
    g = w('s09a', 'geter'); [t('s09a', g + a, 'phone-ring-modern', -21, hi=700, nada=.6, pot=(0, .55), gema=dalam) for a in (-.05, .75) if g + a + .3 < X.A['s09a'][1]]; t('s09c', .30, 'notification-message-in-soft', -20)
    t('s11b', .02, 'reverse-whoosh-medium-soft', -19, nada=.7); t('s11b', .55, 'cinematic-drum-big', -13, hi=1200)
    b = w('s12a', 'kubanting'); t('s12a', max(.3, b - .02), 'impact-deep-firm', -10, gema=besar); t('s12b', w('s12b', 'kukunci') + .25, 'kunci', -16, gema=dalam)
    [t('s14a', a, 'phone-ring-modern', -20, hi=2600, gema=dalam, pot=(0, .8)) for a in (.05, 1.15)]
    t('s16a', 1.68, 'saklar', -24, nada=1.5); t('s17a', .5, 'derit_2', -22, hi=2500, gema=dalam)
