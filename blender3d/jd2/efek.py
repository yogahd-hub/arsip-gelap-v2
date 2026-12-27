"""Part 2 (kolom Efek naskah): rumble s14 @duduk, hit s15 @Lima-limanya, hit s18 @tangan. Tidak ada ketukan bambu di part ini."""
def efek(X):
    t, alas = X.taruh, X.alas; kamar = (.6, .14, 4200); luar = (.3, .06, 5200); ada = lambda s, k, l: X.K.get(s, {}).get(k, l); D = lambda s: X.A[s][1] if s in X.A else 0; dalam = (1.8, .28, 2400)
    alas('s01a', 's03b', 'angin', -22, hi=2600); alas('s04a', 's08b', 'ruang', -30); alas('s09a', 's10b', 'angin', -21, hi=3400); alas('s11b', 's16a', 'angin', -24, hi=2600); alas('s17a', 's17b', 'angin', -19, hi=3200); alas('s18a', 's18b', 'angin', -23, hi=2000); alas('s19a', 's20a', 'angin', -20, hi=3000); alas('s20c', 's20c', 'angin', -21, hi=2200)
    [t('s01a', a, f'kayu_{i % 4 + 1}', -19, nada=.7, gema=luar, hi=900) for i, a in enumerate((.35, .78, 1.2, 1.62, 2.05, 2.48)) if a < D('s01a') - .1]
    t('s03b', min(1.6, D('s03b') * .42), 'kain', -17, nada=1.2, gema=luar); t('s08b', .74, 'impact-deep-soft', -15, nada=1.9, gema=kamar, hi=2600); t('s09b', .55, 'kain', -17, gema=luar); t('s11b', min(1.32, D('s11b') - .25), 'pintu1', -9, gema=kamar)
    t('s14b', max(.05, ada('s14b', 'duduk', 1.0) - .1), 'impact-deep-soft', -9, nada=.7, gema=(2.0, .3, 900), hi=700); t('s15b', .02, 'cinematic-drum-big', -8, hi=1500, gema=dalam); t('s18b', .02, 'cinematic-drum-big', -8.5, hi=1400, gema=dalam)
