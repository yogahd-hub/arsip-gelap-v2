"""Efek suara Satu Menit Part 3: yang diminta naskah + bunyi benda yang disebut narator. Rekaman CCTV bisu kecuali gemuruh dan kejutan."""
def efek(X):
    t, alas, w = X.taruh, X.alas, X.w; dalam = (.7, .22, 4500)
    alas('s01a', 's18a', 'jangkrik', -37, hi=4500); alas('s01a', 's18a', 'ruang', -29)
    k = w('s03a', 'terkunci'); [t('s03a', max(0, k + a), 'kait', -17, nada=.85, gema=dalam) for a in (-.75, -.05, .62)]
    t('s04a', w('s04a', 'kebuka') - .2, 'derit_1', -15, nada=.8, hi=3000, gema=dalam)
    [t('s04a', w('s04a', 'sepatunya') + i * 1.05, f'kayu_{i % 4 + 1}', -16, nada=.68, gema=dalam) for i in range(4)]
    t('s07a', w('s07a', 'lurus'), 'bass-rumble-long', -15, masuk=.4, keluar=1)
    t('s09a', w('s09a', 'geter') - .12, 'phone-vibrate-hand', -14)
    z = w('s11a', 'nunggu'); t('s11a', z - .6, 'reverse-whoosh-medium-soft', -19, nada=.7); t('s11a', z + .25, 'cinematic-drum-big', -12)
    z = w('s14a', 'cctv'); t('s14a', z, 'impact-deep-firm', -11, gema=dalam); t('s14a', z, 'bass-sub-drop-medium', -16)
    [t('s18a', .55 + i * 1.1, f'kayu_{i % 4 + 1}', -17, nada=.68, gema=dalam) for i in range(5)]
