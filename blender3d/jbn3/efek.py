"""Part 3. Kolom Efek: gamelan cepat s05 @mulai sampai berhenti di s10, kayu jatuh s10, gelang kaki s07 s13 s18 (tetap terdengar tipis sesudah gamelan berhenti), hit s14 @dia, rumble s17 @Badannya."""
import importlib.util, os
_q = importlib.util.spec_from_file_location('ef1n', os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/jbn1/efek.py'); _m = importlib.util.module_from_spec(_q); _q.loader.exec_module(_m); langkah = _m.langkah
def efek(X):
    t, alas = X.taruh, X.alas; ada = lambda s, k, l: X.K.get(s, {}).get(k, l); D = lambda s: X.A[s][1]; dalam = (1.8, .28, 2400); kayu = (.9, .16, 5000)
    alas('s01a', 's04c', 'jangkrik', -31, hi=3500); t('s02a', .3, 'kain', -18); t('s02a', 1.4, 'kain', -19, nada=1.15)
    a = X.A['s10a'][1]; b = ada('s10a', 'berhenti', .9); alas('s05a', 's09b', 'gamelan_cepat', -18, naik=.5, turun=max(.35, b)); langkah(X, 's07a', .2, 4, .42); langkah(X, 's07b', .1, 6, .42, -14)
    j = b + .37; [t('s10a', j + .035 * i, f'kayu_{i % 4 + 1}', -10 - 1.2 * i, nada=.9 + .07 * i, gema=kayu) for i in range(4)] if j < D('s10a') - .1 else [t('s10b', max(.03, j - D('s10a')) + .035 * i, f'kayu_{i % 4 + 1}', -10 - 1.2 * i, nada=.9 + .07 * i, gema=kayu) for i in range(4)]
    t('s10b', 1.2, 'kayu_2', -19, nada=1.3, gema=kayu); t('s11a', 1.25, 'mendarat', -15)
    langkah(X, 's13a', .1, 4, .60, -10); langkah(X, 's13b', .1, 4, .60, -10); langkah(X, 's14a', .2, 4, .60, -14); t('s14b', max(.05, ada('s14b', 'dia', .1) - .05), 'cinematic-drum-big', -9, hi=1500, gema=dalam); langkah(X, 's15a', .2, 3, .6, -16); langkah(X, 's15b', .1, 5, .6, -14); langkah(X, 's16b', .4, 3, .6, -18)
    t('s17b', max(.05, ada('s17b', 'badannya', .1)), 'impact-deep-soft', -9, nada=.65, gema=(2.4, .34, 800), hi=700); [t('s18a', .45 + .32 * i, 'jari', -17, nada=1.0 + .06 * i) for i in range(4)]; langkah(X, 's18b', .1, 5, .6, -12); langkah(X, 's19a', .3, 2, .6, -17); langkah(X, 's19b', .3, 4, .6, -16); langkah(X, 's20c', .2, 4, .6, -16)
