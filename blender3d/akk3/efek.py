"""Part 3. Kolom Efek: lampu padam s05 @mati s06 @lagi, seretan cepat s07 @nyeret s10 @Dia, roda s09 @meluncur, hit s12 @megang, benda jatuh s13 @jatuh, rumble s15 @berlutut, lampu nyala s18 @nyala. Ketukan lutut s16 = ketuklembut rendah."""
import importlib.util as _u; _s = _u.spec_from_file_location('efek_akk1', __file__.rsplit('/', 2)[0] + '/akk1/efek.py'); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); hit, rumble, seretan, padam, nyala, GM = _m.hit, _m.rumble, _m.seretan, _m.padam, _m.nyala, _m.GM
LR = (1.8, .30, 3200)
def langkah(X, shot, a, jeda, db=-18, nada=.9):
    i = 0
    while a + i * jeda < X.A[shot][1] - .1: X.taruh(shot, a + i * jeda, 'ketuklembut', db, nada=nada, gema=LR); i += 1
def efek(X):
    t, alas = X.taruh, X.alas; ada = lambda s, k, l: X.K.get(s, {}).get(k, l)
    alas('s01a', 's04b', 'ruang', -30); t('s01a', .1, 'roda', -23); langkah(X, 's01a', .2, .55); langkah(X, 's02a', .1, .42, -15); langkah(X, 's02b', .1, .45); langkah(X, 's03a', .1, .5); langkah(X, 's03b', .1, .5)
    padam(X, 's05b', ada('s05b', 'mati', .95)); [padam(X, 's06a', a, d) for a, d in ((.30, -14), (1.35, -12.5), (ada('s06a', 'lagi', 2.45) - .05, -11), (ada('s06a', 'lagi', 2.45) + .55, -10))]; langkah(X, 's07a', .05, .34, -15); a = ada('s07b', 'nyeret', .82) - .15; t('s07b', a, 'seretan_cepat', -9, gema=GM)
    langkah(X, 's08a', .1, .36, -19); langkah(X, 's08b', .1, .36, -19); t('s09a', max(.1, ada('s09a', 'lompat', .41)), 'kayu_1', -14, nada=.8); t('s09a', .85, 'roda', -15); t('s09b', .1, 'roda', -13); t('s09b', max(.3, ada('s09b', 'meluncur', 2.27) - .5), 'roda', -11, nada=1.2); padam(X, 's10a', ada('s10a', 'mati', 1.15)); t('s10b', .05, 'seretan_cepat', -8, nada=1.05, gema=GM)
    alas('s10b', 's17a', 'angin', -32, hi=900); langkah(X, 's11b', .1, .3, -22); hit(X, 's12b', 'megang', .07); a = max(.05, ada('s13a', 'jatuh', .74)); t('s13a', a, 'mendarat', -9, gema=LR); t('s13a', a + .22, 'mendarat', -12, nada=.8, gema=LR); t('s13a', a + .30, 'kayu_2', -14, nada=1.5, gema=LR); t('s13a', a + .6, 'roda', -22, nada=1.6)
    t('s14b', ada('s14b', 'bayangannya', 1.32), 'seretan', -17, nada=.7, gema=(2.2, .45, 1800)); rumble(X, 's15b', 'berlutut'); [t('s16a', a, 'ketuklembut', -12, nada=.6, gema=LR) for a in (.55,)]; [t('s16b', a, 'ketuklembut', -12, nada=.6, gema=LR) for a in (.35, 1.3, 2.2)]; t('s17a', .2, 'napas', -17, nada=1.2); t('s17a', 1.9, 'napas', -19, nada=1.2)
    nyala(X, 's18a', ada('s18a', 'nyala', .57)); alas('s18a', 's19c', 'ruang', -29); [t('s18b', a, 'neon_nyala', -20, gema=LR) for a in (.3, 1.2)]
