"""Part 1: ketukan bambu 5x mulai @ngetuk-ngetuk (s16, tiap 0,5 detik), hit s19 @tangan, rumble s20 @masih. bambu.wav = berkas yang sama untuk semua part."""
def ketuk(X, shot, a, n, db=-9.5, jarak=.5, gema=(1.6, .20, 3000)): [X.taruh(shot, a + i * jarak, 'bambu', db, gema=gema) for i in range(n)]
def efek(X):
    t, alas = X.taruh, X.alas; kamar = (.6, .14, 4200); luar = (.3, .06, 5200); ada = lambda s, k, l: X.K.get(s, {}).get(k, l); D = lambda s: X.A[s][1] if s in X.A else 0
    alas('s03a', 's03b', 'angin', -17, hi=3600); alas('s12a', 's14a', 'angin', -18, hi=3400); alas('s01a', 's02a', 'ruang', -30); alas('s04a', 's11a', 'ruang', -30); alas('s16a', 's18a', 'jangkrik', -27); alas('s18b', 's21b', 'angin', -24, hi=2400)
    t('s04a', 1.15, 'kain', -17, gema=kamar); t('s08a', min(1.6, D('s08a') - .3), 'kayu_2', -20, nada=1.5, gema=kamar); [t('s09b', a, 'jari', -21, nada=1.3) for a in (.05,)]
    ketuk(X, 's16a', ada('s16a', 'ngetukngetuk', 2.2), 5)
    t('s18a', .32, 'kain', -14, nada=1.1, gema=kamar); a = max(.05, ada('s19a', 'tangan', 1.7) - .04); t('s19a', a, 'cinematic-drum-big', -8.5, hi=1500, gema=(1.8, .28, 2400)); t('s20a', max(.05, ada('s20a', 'masih', 1.0) - .1), 'impact-deep-soft', -9, nada=.7, gema=(2.0, .3, 900), hi=700)
