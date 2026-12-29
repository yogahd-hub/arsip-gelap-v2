"""Part 2. Kolom Efek: derit s11 @jinjit, hit s13 @merah s14 @nyambar, ketukan tembok s17 @ngetuk. Suara buatan sendiri dari sim1/."""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/sim1')
import importlib.util as _u; _s = _u.spec_from_file_location('efek_sim1', __file__.rsplit('/', 2)[0] + '/sim1/efek.py'); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); hit, seret = _m.hit, _m.seret
def efek(X):
    t, alas = X.taruh, X.alas; ada = lambda s, k, l: X.K.get(s, {}).get(k, l); kayu = (.9, .16, 5000)
    t('s01a', .05, 'cinematic-drum-big', -15, hi=1100, gema=(1.8, .28, 2000)); alas('s01a', 's02b', 'jangkrik', -31, hi=3200); t('s01b', .5, 'ketuklembut', -18, nada=.8); alas('s03a', 's03b', 'ruang', -28); alas('s06a', 's06b', 'ruang', -28)
    [t('s06a', .3 + .8 * i, 'kain', -20, nada=1.1) for i in range(3)]; alas('s07a', 's10b', 'ruang', -29); alas('s11a', 's15b', 'jangkrik', -32, hi=3000)
    a = max(.05, ada('s11a', 'jinjit', .6) - .1); t('s11a', a, 'derit_1', -12, gema=kayu); t('s11b', .7, 'derit_3', -17, gema=kayu); t('s12b', .4, 'kain', -17); t('s13a', .1, 'kain', -18)
    hit(X, 's13b', 'merah', .5) if 'merah' in X.K.get('s13b', {}) else hit(X, 's13a', 'merah', .5); b = 's14a'; hit(X, b, 'nyambar', .8); t(b, max(.05, ada(b, 'nyambar', .8) - .05), 'kain', -10); alas('s16a', 's19c', 'jangkrik', -30, hi=3200); t('s16a', .5, 'kait', -15)
    a = ada('s17a', 'ngetuk', .64); [t('s17a', a + .22 * i, 'ketuklembut', -9, nada=.9, gema=kayu) for i in range(3)]
