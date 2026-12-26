"""Efek suara Part 3 tulis ulang: derit @kebuka, rumble @jongkok, hit @nonton, detak @Cari dari naskah + bunyi benda yang terlihat."""
def efek(X):
    t, alas, w = X.taruh, X.alas, X.w; dalam = (.6, .18, 4500); besar = (1.0, .22, 4500)
    alas('s01a', 's19b', 'ruang', -28)
    [t('s01a', a, 'kait', -16, gema=dalam) for a in (.12, .62, 1.15)]
    t('s02a', .75, 'impact-deep-soft', -22, hi=900, gema=dalam)
    t('s04a', w('s04a', 'kebuka') - .30, 'derit_1', -12, gema=(1.2, .3, 3500)); [t('s04c', a, f'kayu_{i % 3 + 1}', -17, nada=.85, gema=besar) for i, a in enumerate((.45, 1.40, 2.30))]
    t('s04b', .5, 'kayu_2', -19, nada=.85, gema=besar); t('s05a', .35, 'kain', -23); [t('s07a', a, 'kain', -24) for a in (.2, 1.4)]; t('s07a', 2.2, 'kayu_2', -23, gema=dalam)
    t('s08b', w('s08b', 'jongkok'), 'bass-rumble-medium', -12, hi=700); [t('s09b', a, f'kayu_{i + 1}', -18, nada=.85, gema=besar) for i, a in enumerate((.35, 1.15))]
    t('s13a', w('s13a', 'nonton'), 'impact-deep-firm', -11, gema=besar)
    g = w('s14a', 'gambar'); t('s14a', max(.05, g - .1), 'digital-power-down', -22, nada=1.6)
    t('s16a', .35, 'foley-paper-slide', -22, gema=dalam); t('s18a', .5, 'kain', -23); [t('s18a', a, f'kayu_{i + 1}', -17, nada=.85, gema=besar) for i, a in enumerate((1.3, 2.2))]
