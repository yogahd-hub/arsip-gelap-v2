"""Efek suara Satu Menit Part 5: yang diminta naskah + bunyi benda yang disebut narator. Penutup (grendel dan TAMAT) hening."""
def efek(X):
    t, alas, w = X.taruh, X.alas, X.w; dalam = (.7, .22, 4500); semen = (1.8, .35, 5000)
    alas('s01a', 's10a', 'ruang', -27); alas('s11a', 's18a', 'jangkrik', -37, hi=4500); alas('s11a', 's18a', 'ruang', -30)
    t('s01a', w('s01a', 'kupencet') + .50, 'saklar', -14, gema=dalam); t('s02a', w('s02a', 'mati') - .05, 'digital-power-down', -20, nada=.7)
    for i, (s, a) in enumerate((('s03a', 5.0), ('s04a', 3.3), ('s05a', 4.9), ('s06a', 3.4), ('s07a', 1.6), ('s09a', 2.6), ('s10a', 5.3))): t(s, a, f'tetes_{i % 4 + 1}', -21, gema=semen)
    t('s05a', w('s05a', 'satu') + .28, 'batu_1', -13, nada=.65, gema=semen); t('s05a', w('s05a', 'lagi') + .15, 'batu_2', -13, nada=.65, gema=semen)
    n = w('s07b', 'nyala') - .05; t('s07b', n, 'phone-ring-modern', -13, hi=2600, gema=semen); t('s08a', .25, 'phone-ring-modern', -17, hi=2200, gema=semen)
    z = w('s08a', 'tangannya'); t('s08a', z - .6, 'reverse-whoosh-medium-soft', -19, nada=.7); t('s08a', z + .10, 'cinematic-drum-big', -12)
    b = w('s11a', 'banting'); t('s11a', b, 'impact-deep-firm', -11, gema=dalam); t('s11b', w('s11b', 'kugeser') + .30, 'mechanical-latch-heavy', -14, gema=dalam)
    t('s14b', w('s14b', 'nyala'), 'notification-message-in-soft', -17)
