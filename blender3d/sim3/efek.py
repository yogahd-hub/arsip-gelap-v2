"""Part 3. Kolom Efek: bayi menangis jauh s04 @nangis, hit s06 @Dia, derit s08 @kubuka, hit s13 @Nggak, seretan basah s17 @basah."""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/sim1')
import importlib.util as _u; _s = _u.spec_from_file_location('efek_sim1', __file__.rsplit('/', 2)[0] + '/sim1/efek.py'); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); hit, seret = _m.hit, _m.seret
def efek(X):
    t, alas = X.taruh, X.alas; ada = lambda s, k, l: X.K.get(s, {}).get(k, l); kayu = (.9, .16, 5000); cr = lambda k, *S: next((s for s in S if k in X.K.get(s, {})), S[0])
    t('s01a', .5, 'kait', -13, gema=kayu); alas('s02a', 's02b', 'ruang', -29); t('s03a', .5, 'kain', -14); alas('s03b', 's03b', 'jangkrik', -24)
    s = cr('nangis', 's04b', 's04a'); t(s, max(.05, ada(s, 'nangis', .4) - .2), 'bayi_jauh', -13, hi=2600); alas('s04a', 's04b', 'ruang', -30); [t('s05a', .1 + .31 * i, 'ketuklembut', -18, nada=.8) for i in range(5)]
    hit(X, 's06b', 'dia', .1); t('s06b', .9, 'napas', -17, nada=.62, hi=1500); alas('s07a', 's07b', 'ruang', -30)
    a = max(.05, ada('s08a', 'kubuka', .7)); t('s08a', a, 'kunci', -11, gema=kayu); t('s08a', a + .35, 'derit_2', -13, gema=kayu); t('s08b', .1, 'derit_1', -16, gema=kayu); alas('s09a', 's12b', 'jangkrik', -32, hi=3000); t('s11a', .3, 'kain', -19)
    hit(X, 's13a', 'nggak', .1); t('s14a', .05, 'mendarat', -14); alas('s16a', 's16c', 'jangkrik', -26); t('s15b', .4, 'kunci', -15, gema=kayu)
    s = cr('basah', 's17a', 's17b'); t(s, max(.05, ada(s, 'basah', 1.0) - .1), 'seret_basah', -8, gema=(1.4, .22, 3000)); t('s17c', .2, 'seret_basah', -15, gema=(1.4, .22, 2600)); t('s18a', .1, 'seret_basah', -19); alas('s19a', 's19c', 'ruang', -29)
