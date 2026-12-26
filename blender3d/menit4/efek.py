"""Efek suara Satu Menit Part 4: yang diminta naskah + tetesan air di ruang bawah tanah dan bunyi benda yang disebut narator."""
def efek(X):
    t, alas, w = X.taruh, X.alas, X.w; dalam = (.7, .22, 4500); semen = (1.8, .35, 5000)
    alas('s01a', 's05a', 'jangkrik', -37, hi=4500); alas('s01a', 's18a', 'ruang', -28)
    t('s04a', w('s04a', 'belok') - .1, 'whoosh-medium-soft', -18)
    t('s05a', w('s05a', 'gudang') + .35, 'derit_2', -15, nada=.85, hi=3200, gema=dalam)
    for i, (s, a) in enumerate((('s05a', 5.9), ('s06a', .5), ('s06a', 2.7), ('s08b', 2.3), ('s09a', 1.95), ('s10a', 3.9), ('s11b', 2.2), ('s12a', 5.0), ('s15a', 4.3))): t(s, a, f'tetes_{i % 4 + 1}', -20, gema=semen)
    t('s09a', w('s09a', 'bunyi') - .30, 'phone-vibrate-hand', -14)
    t('s11b', w('s11b', 'lagi'), 'bass-rumble-long', -15, masuk=.4, keluar=1)
    z = w('s12a', 'berdiri'); t('s12a', z - .6, 'reverse-whoosh-medium-soft', -19, nada=.7); t('s12a', z + .2, 'cinematic-drum-big', -12)
    t('s14b', w('s14b', 'turun') + .95, 'batu_1', -12, nada=.65, gema=semen)
