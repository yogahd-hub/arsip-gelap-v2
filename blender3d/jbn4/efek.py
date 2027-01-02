"""Part 4. Bunyi dari jbn1. Kolom Efek: api s06 @kebakar, gelang kaki s09 @pernah s16 @berhenti s18 @Ratih, rumble s12 @gantiin, gamelan cepat s14 @bunyi (tipis terus sampai s20b), hit s17 @bibirnya."""
import importlib.util, os
_q = importlib.util.spec_from_file_location('ef1n', os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/jbn1/efek.py'); _m = importlib.util.module_from_spec(_q); _q.loader.exec_module(_m); langkah = _m.langkah
def efek(X):
    t, alas = X.taruh, X.alas; ada = lambda s, k, l: X.K.get(s, {}).get(k, l); D = lambda s: X.A[s][1]; dalam = (1.8, .28, 2400)
    alas('s01a', 's05c', 'angin', -29, hi=2200); alas('s06a', 's06a', 'gamelan_sedang', -20, turun=.3); alas('s07a', 's07c', 'angin', -30, hi=2200); alas('s11a', 's13b', 'angin', -30, hi=2200); t('s05a', .2, 'kain', -19)
    t('s06b', .78, 'kaca1', -17, gema=(.9, .16, 5000)); alas('s06b', 's06b', 'api_k', -15, naik=.9, turun=.3); alas('s07b', 's07b', 'api_k', -23, naik=.2, turun=.3); t('s07b', .87, 'kayu_1', -12, nada=.8, gema=(.9, .16, 5000)); alas('s09a', 's09b', 'api_k', -29, naik=.6)
    langkah(X, 's08b', .3, 2, .62, -16); langkah(X, 's09b', max(.05, ada('s09b', 'pernah', .3)), 3, .62, -11); langkah(X, 's10a', .2, 3, .62, -15); langkah(X, 's10b', .2, 3, .62, -16)
    t('s12b', max(.05, ada('s12b', 'gantiin', .1)), 'impact-deep-soft', -9, nada=.62, gema=(2.4, .34, 800), hi=700)
    b = ada('s14a', 'bunyi', 1.6); alas('s14a', 's14c', 'gamelan_cepat', -18, naik=max(.4, b * .7)); alas('s15a', 's20b', 'gamelan_cepat', -23); langkah(X, 's14c', .3, 3, .36, -14)
    langkah(X, 's16b', .5, 5, .40, -10); t('s17b', max(.05, ada('s17b', 'bibirnya', 1.3) - .05), 'cinematic-drum-big', -9, hi=1500, gema=dalam); langkah(X, 's18a', .3, 3, .6, -16); langkah(X, 's18b', .1, 4, .6, -12); alas('s20c', 's20c', 'jangkrik', -27)
