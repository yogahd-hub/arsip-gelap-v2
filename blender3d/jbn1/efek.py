"""Part 1. gamelan_*.wav dan gelang_*.wav buatan sendiri (nada slendro, pola karangan), dipakai di semua part. Kolom Efek naskah: gamelan pelan s01 s11 s12, sedang s13 s14; gelang kaki s15 s17 s21; hit s16 s20; derit s18."""
def langkah(X, shot, a, n, jarak=.62, db=-12):
    """Satu gemerincing gelang kaki per langkah."""
    [X.taruh(shot, a + i * jarak, 'gelang_%d' % (i % 3 + 1), db - (i % 2) * 1.5, gema=(1.2, .22, 9000)) for i in range(n)]
def efek(X):
    t, alas = X.taruh, X.alas; ada = lambda s, k, l: X.K.get(s, {}).get(k, l); D = lambda s: X.A[s][1]; dalam = (1.8, .28, 2400)
    alas('s01a', 's01b', 'gamelan_pelan', -19, turun=1.2); alas('s02a', 's02b', 'jangkrik', -30); alas('s03a', 's05c', 'jangkrik', -25); alas('s04a', 's04b', 'angin', -27, hi=2400); alas('s06a', 's06b', 'jangkrik', -31, hi=3500); alas('s08a', 's10b', 'jangkrik', -32, hi=3500)
    alas('s11a', 's12b', 'gamelan_pelan', -26, naik=1.6, hi=2600); alas('s13a', 's18b', 'gamelan_sedang', -20); alas('s19a', 's21c', 'gamelan_sedang', -22)
    t('s05a', .15, 'derit_1', -17); t('s06b', 1.15, 'kain', -18, nada=.8); [t('s09b', a, 'kain', -23, nada=1.3) for a in (.15,)]
    langkah(X, 's15a', max(.1, ada('s15a', 'gelang', .8)), 2); langkah(X, 's15b', .1, 4, db=-14); t('s16b', max(.05, ada('s16b', 'dua', 1.0) - .05), 'cinematic-drum-big', -9, hi=1500, gema=dalam)
    langkah(X, 's17b', max(.1, ada('s17b', 'selendang', 1.8)), 3); t('s18a', max(.05, ada('s18a', 'kesenggol', .4) - .05), 'derit_2', -10, gema=(.9, .18, 4200))
    t('s20b', max(.05, ada('s20b', 'megang', 1.9) - .05), 'cinematic-drum-big', -9, hi=1500, gema=dalam); langkah(X, 's21b', max(.2, ada('s21b', 'sekarang', .1) + .4), 2); langkah(X, 's21c', .05, 3)
