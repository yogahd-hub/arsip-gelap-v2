"""Efek suara Satu Menit Part 2: hanya yang diminta naskah + bunyi benda yang disebut narator. Rekaman CCTV bisu. Daftar nama: lihat menit/efek.py."""
def efek(X):
    t, alas, w = X.taruh, X.alas, X.w; dalam = (.7, .22, 4500)
    alas('s01a', 's09a', 'ruang', -27); alas('s10a', 's18a', 'jangkrik', -37, hi=4500); alas('s10a', 's18a', 'ruang', -30)
    t('s05a', max(.05, w('s05a', 'kebuka') - .15), 'derit_1', -16, nada=.8, hi=3000, gema=dalam)
    [t('s05a', w('s05a', 'orang') - .4 + i * 1.05, f'kayu_{i % 4 + 1}', -19, nada=.7, gema=dalam) for i in range(4)]
    t('s08a', w('s08a', 'geter') - .12, 'phone-vibrate-hand', -14); t('s08a', w('s08a', 'geter') - .1, 'bass-rumble-short', -19)
    z = w('s09a', 'nengok'); t('s09a', z - .5, 'reverse-whoosh-medium-soft', -18, nada=.7); t('s09a', z + .35, 'cinematic-drum-big', -12)
    b = w('s10a', 'kubanting'); t('s10a', b, 'impact-deep-firm', -11, gema=dalam); t('s10b', .10, 'kunci', -17, gema=dalam)
    t('s12a', w('s12a', 'bunyi'), 'phone-vibrate-table', -20)
    t('s16b', w('s16b', 'kuncinya') - .3, 'kunci', -17, nada=.8, gema=dalam)
    t('s18a', w('s18a', 'turun') - .1, 'derit_3', -22, nada=.7, hi=2500, gema=dalam)
