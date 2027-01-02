"""Part 4. Kolom Efek: lampu padam s01 @mati, ketukan lutut s05 @Lutut, hit s09 @lantai s14 @mukanya, benda jatuh s12 @jatuh, rumble s13 @Dia, kaca pecah s16 @pecah."""
import importlib.util as _u; _s = _u.spec_from_file_location('efek_akk3', __file__.rsplit('/', 2)[0] + '/akk3/efek.py'); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); hit, rumble, seretan, padam, nyala, GM, langkah, LR = _m.hit, _m.rumble, _m.seretan, _m.padam, _m.nyala, _m.GM, _m.langkah, _m.LR
def lutut(X, shot, A, db=-13): [X.taruh(shot, a, 'ketuklembut', db, nada=.6, gema=LR) for a in A if a < X.A[shot][1] - .15]
def efek(X):
    t, alas = X.taruh, X.alas; ada = lambda s, k, l: X.K.get(s, {}).get(k, l)
    alas('s01a', 's01b', 'ruang', -29); t('s01a', .05, 'seretan', -15, nada=.9); t('s01a', 1.1, 'seretan', -16, nada=.9); padam(X, 's01b', ada('s01b', 'mati', .9), -9); alas('s02a', 's18b', 'angin', -33, hi=900)
    t('s04a', .15, 'kursi', -20); t('s04a', .6, 'kain', -20); lutut(X, 's05b', (.15, 1.1, 2.05, 3.0), -10); t('s06a', .5, 'kain', -16); t('s06b', .2, 'kain', -19); [lutut(X, s, (a,), -14) for s, a in (('s07a', .5), ('s07b', .5), ('s07c', .5), ('s07d', .5))]
    hit(X, 's09b', 'lantai', 1.5); t('s09a', 1.25, 'ketuklembut', -17); t('s11b', .1, 'seretan_cepat', -11, gema=GM); t('s11b', 1.1, 'seretan_cepat', -10, gema=GM); a = ada('s12a', 'jatuh', .5); t('s12a', a, 'mendarat', -9, gema=LR); t('s12a', a + .25, 'mendarat', -13, nada=.8, gema=LR); t('s12b', .6, 'kain', -19)
    rumble(X, 's13a', 'dia'); t('s13b', .5, 'ketuklembut', -18, nada=.8); hit(X, 's14c', 'mukanya', .5); t('s15a', .1, 'napas', -24)
    a = ada('s16b', 'pecah', .5); t('s16b', max(.02, a - .05), 'kaca_pecah', -9, gema=(1.2, .2, 5000)); [t('s17a', x, 'ketuklembut', -19, nada=.9) for x in (.3, 1.2)]; [t('s17b', x, 'ketuklembut', -21, nada=.9) for x in (.3, 1.2)]; t('s18a', .2, 'kain', -22); alas('s19a', 's19c', 'angin', -31, hi=900)
