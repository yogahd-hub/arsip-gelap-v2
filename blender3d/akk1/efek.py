"""Part 1. Bunyi khas dibuat dengan kode dan dipakai di semua part: seretan.wav (telapak menapak dua kali, lalu kain terseret), seretan_cepat.wav, neon_mati.wav, neon_nyala.wav, roda.wav.
Kolom Efek: lampu padam s10 @mati, seretan s11 @nyeret s12 @Terus, hit s16 @Ke s19 @ya, lampu nyala s17 @nyala."""
GM = (1.5, .24, 3200)
def hit(X, shot, kata, l=.1, db=-9): X.taruh(shot, max(.05, X.K.get(shot, {}).get(kata, l) - .05), 'cinematic-drum-big', db, hi=1500, gema=(1.8, .28, 2400))
def rumble(X, shot, kata, l=.1): X.taruh(shot, max(.05, X.K.get(shot, {}).get(kata, l)), 'impact-deep-soft', -9, nada=.62, gema=(2.4, .34, 800), hi=700)
def seretan(X, shot, a=.0, db=-10, T=1.25, sampai=99, **k):
    """Satu bunyi tiap putaran merayap (T sama dengan T di merayap())."""
    i = 0
    while a + i * T < min(sampai, X.A[shot][1] - .25): X.taruh(shot, a + i * T, 'seretan', db, gema=GM, **k); i += 1
def padam(X, shot, t, db=-11): X.taruh(shot, max(.02, t), 'neon_mati', db, gema=(1.2, .22, 4000))
def nyala(X, shot, t, db=-10): X.taruh(shot, max(.02, t), 'neon_nyala', db, gema=(1.0, .18, 5000))
def efek(X):
    t, alas = X.taruh, X.alas; ada = lambda s, k, l: X.K.get(s, {}).get(k, l)
    alas('s01a', 's04b', 'ruang', -29); t('s01a', .3, 'neon_nyala', -20); t('s01b', .9, 'kain', -19); [t('s03a', .5 + .3 * i, 'kait', -25, nada=1.6) for i in range(1)]; t('s04b', .4, 'kain', -22); alas('s06a', 's09c', 'ruang', -30); t('s09b', .3, 'kain', -22)
    m = ada('s10a', 'mati', 1.46); [padam(X, 's10a', m - .34 + .24 * i, -12 + i * .8) for i in range(4)]; t('s10b', .25, 'kain', -14); t('s10b', .7, 'kursi', -21)
    alas('s11a', 's17a', 'angin', -33, hi=900); t('s11a', ada('s11a', 'nyeret', 1.96), 'seretan', -12, gema=(2.0, .40, 2200)); seretan(X, 's11b', .05, -10, sampai=ada('s11b', 'berhenti', .98)); seretan(X, 's11c', .05, -9, 1.1)
    seretan(X, 's12a', ada('s12a', 'terus', 2.25) - .1, -10); seretan(X, 's12b', .05, -8.5, 1.05); seretan(X, 's13a', .05, -9.5, 1.1); t('s14a', .62, 'ketuklembut', -21, nada=1.5); t('s14b', .5, 'ketuklembut', -19, nada=1.2); t('s14b', 1.75, 'ketuklembut', -17); t('s14b', 2.45, 'kain', -23); t('s15a', .3, 'napas', -21)
    seretan(X, 's16a', .0, -11, 1.0); hit(X, 's16b', 'ke'); nyala(X, 's17b', ada('s17b', 'nyala', .9)); alas('s18a', 's19b', 'ruang', -30); t('s18b', .8, 'kursi', -18); [t('s19a', .12 + .42 * i, 'ketuklembut', -17) for i in range(4)]; t('s19b', .30, 'cinematic-drum-big', -9, hi=1500, gema=(1.8, .28, 2400))
