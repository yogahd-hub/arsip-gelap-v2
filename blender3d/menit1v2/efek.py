"""Efek suara Part 1 tulis ulang: tiga dari naskah (rumble @masuk, hit @aku, derit @dibuka) + bunyi benda yang terlihat di gambar."""
def efek(X):
    t, alas, w = X.taruh, X.alas, X.w; dalam = (.6, .18, 4500); besar = (1.0, .22, 4500)
    alas('s01a', 's02b', 'ruang', -29); alas('s03a', 's11b', 'jangkrik', -37, hi=4500); alas('s03a', 's11b', 'ruang', -33); alas('s12a', 's19b', 'ruang', -28)
    t('s03b', .60, 'kunci', -20, gema=dalam); [t('s05a', a, 'phone-ring-modern', -20, hi=2600, gema=dalam, pot=(0, .8)) for a in (.05, 1.15)]
    t('s06a', .25, 'kain', -24); t('s07c', w('s07c', 'lompat') + .42, 'mendarat', -23, hi=2500); t('s08a', .15, 'derit_2', -24, gema=dalam); t('s09a', w('s09a', 'lompat') + .45, 'mendarat', -19, gema=dalam)
    t('s11a', .45, 'ketuk', -23, gema=dalam)
    m = w('s12b', 'masuk'); t('s12b', m, 'cinematic-drum-big', -13, nada=.7, hi=900)
    t('s13b', 1.05, 'kursi', -19, gema=dalam)
    for i in range(6): t('s14a', .20 + i * .33, f'kayu_{i % 4 + 1}', -21, gema=besar)
    for a in (.10, .42, .74): t('s14b', a, 'kait', -17, gema=besar)
    for i in range(4): t('s15a', .25 + i * .52, f'kayu_{i % 4 + 1}', -23, gema=besar)
    t('s15b', .90, 'bukapintu', -19, gema=dalam); t('s15b', w('s15b', 'kukunci') + .30, 'kunci', -16, gema=dalam)
    t('s17a', w('s17a', 'aku'), 'impact-deep-firm', -10, gema=dalam)
    t('s19b', .25, 'derit_1', -12, gema=(1.6, .35, 3500))
