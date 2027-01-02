"""Part 5. Kolom Efek: roda s01, langkah timpang s03, langkah cepat s05, pintu besi s06 @kubanting, hit s11 @dingin, genset nyala s13 @nyala, langkah sandal s21. genset.wav, sandal.wav, pintu_besi.wav dibuat dengan kode (bunyi.py)."""
import importlib.util as _u; _s = _u.spec_from_file_location('efek_akk3', __file__.rsplit('/', 2)[0] + '/akk3/efek.py'); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); hit, rumble, seretan, padam, nyala, GM, langkah, LR = _m.hit, _m.rumble, _m.seretan, _m.padam, _m.nyala, _m.GM, _m.langkah, _m.LR
def timpang(X, shot, a, db=-14, T=1.25):
    while a < X.A[shot][1] - .2: X.taruh(shot, a, 'seretan', db - 2, nada=1.15, gema=LR); a + .72 < X.A[shot][1] - .15 and X.taruh(shot, a + .72, 'ketuklembut', db, nada=.8, gema=LR); a += T
def efek(X):
    t, alas = X.taruh, X.alas; ada = lambda s, k, l: X.K.get(s, {}).get(k, l)
    alas('s01a', 's05b', 'angin', -33, hi=900); [t(s, .1, 'roda', db) for s, db in (('s01a', -18), ('s01b', -14), ('s02b', -21), ('s04a', -16), ('s04b', -16), ('s05a', -17))]; timpang(X, 's02c', .5, -18); timpang(X, 's03a', .15, -14); timpang(X, 's03b', .1, -11); langkah(X, 's03c', .15, .55, -14, .8)
    langkah(X, 's05a', .2, .42, -14, .8); langkah(X, 's05b', .05, .27, -10, .8); t('s06a', .1, 'roda', -15); a = ada('s06b', 'kubanting', .5) + .12; t('s06b', a, 'pintu_besi', -12, gema=(1.6, .28, 2600)); t('s06b', ada('s06b', 'kuganjal', 1.2), 'roda', -15)
    alas('s07a', 's12a', 'angin', -35, hi=600); t('s07c', .1, 'kain', -20); t('s10b', 1.15, 'sandal', -19, nada=.9); hit(X, 's11b', 'dingin', 1.5); t('s12a', .1, 'napas', -24)
    a = ada('s13a', 'kutarik', .9); t('s13a', a, 'kunci', -12, nada=.7); t('s13b', .0, 'genset', -18); [t('s13b', .10 + .17 * i, 'neon_nyala', -19 - i * .8, gema=LR) for i in range(6)]; alas('s14a', 's15b', 'ruang', -27)
    alas('s16a', 's20a', 'ruang', -30); langkah(X, 's16b', .1, .33, -18); langkah(X, 's16c', .1, .33, -17); langkah(X, 's17a', .3, .95, -20); t('s17b', .4, 'kain', -23); alas('s21a', 's21b', 'burung', -30); a = .2
    while a < X.A['s21b'][1] - .15: t('s21b', a, 'sandal', -20); a += .62
