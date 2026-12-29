"""Part 1. seret_basah.wav dan bayi_jauh.wav dibuat dengan kode, dipakai di semua part. Kolom Efek: derit s08 @ngunci, bayi menangis jauh s11 @nangis, seretan basah s12 @Pelan (juga tipis waktu kuyang dekat), hit s15 @kepala s18 @bantalnya, rumble s16 @Persis."""
def seret(X, shot, a=.05, db=-10, **k): X.taruh(shot, a, 'seret_basah', db, gema=(1.2, .20, 3500), **k)
def hit(X, shot, kata, l=.1, db=-9): X.taruh(shot, max(.05, X.K.get(shot, {}).get(kata, l) - .05), 'cinematic-drum-big', db, hi=1500, gema=(1.8, .28, 2400))
def rumble(X, shot, kata, l=.1): X.taruh(shot, max(.05, X.K.get(shot, {}).get(kata, l)), 'impact-deep-soft', -9, nada=.62, gema=(2.4, .34, 800), hi=700)
def efek(X):
    t, alas = X.taruh, X.alas; ada = lambda s, k, l: X.K.get(s, {}).get(k, l); kayu = (.9, .16, 5000)
    t('s01a', .5, 'kain', -17, nada=.8); t('s01a', 1.7, 'kain', -19, nada=.9); alas('s02a', 's02b', 'ruang', -26); alas('s03a', 's03b', 'jangkrik', -29); alas('s04a', 's04c', 'ruang', -30); t('s06a', .75, 'tetes_1', -15); [t('s06a', .9 + .16 * i, f'tetes_{i % 4 + 1}', -19, nada=1.2) for i in range(5)]; alas('s07a', 's07b', 'ruang', -27)
    a = max(.05, ada('s08a', 'ngunci', 1.2) - .1); t('s08a', a, 'kunci', -11, gema=kayu); t('s08a', a + .25, 'derit_2', -14, gema=kayu); alas('s08b', 's09b', 'jangkrik', -31, hi=3000); alas('s10a', 's10b', 'jangkrik', -25); [t('s10a', .25 + .33 * i, f'batu_{i % 4 + 1}', -21, nada=1.6) for i in range(7)]; [t('s10b', .2 + .4 * i, f'batu_{i % 4 + 1}', -25, nada=1.6) for i in range(5)]
    alas('s11a', 's19b', 'jangkrik', -31, hi=3200); t('s11b', max(.05, ada('s11b', 'nangis', 1.0) - .3), 'bayi_jauh', -14, hi=2600); t('s12b', .02, 'seret_basah', -8, gema=(1.4, .22, 3000)); t('s13a', .2, 'kain', -17)
    t('s14b', .1, 'seret_basah', -19); hit(X, 's15a', 'kepala', .4); t('s15b', .3, 'seret_basah', -17); rumble(X, 's16b', 'persis'); t('s16a', .2, 'bayi_jauh', -17, hi=3000)
    [t('s17a', .12 + .30 * i, 'ketuklembut', -16, nada=.8) for i in range(4)]; t('s17b', .75, 'derit_1', -14, gema=kayu); hit(X, 's18b', 'bantalnya', .5); t('s19a', .1, 'napas', -20)
