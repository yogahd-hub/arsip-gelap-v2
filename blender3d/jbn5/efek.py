"""Part 5 (tamat). Kolom Efek: gamelan cepat s01-s15 (berhenti tepat waktu gong), derit s03 @kucongkel s10 @keluar, hit s05 @hilang, gelang kaki s06 @Gelang s21 @Kakinya, gong s15 @Satu (sekali di seluruh seri), gamelan pelan s20 @nari s22 @tangannya."""
import importlib.util, os
_q = importlib.util.spec_from_file_location('ef1n', os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/jbn1/efek.py'); _m = importlib.util.module_from_spec(_q); _q.loader.exec_module(_m); langkah = _m.langkah
def efek(X):
    t, alas = X.taruh, X.alas; ada = lambda s, k, l: X.K.get(s, {}).get(k, l); dalam = (1.8, .28, 2400); kayu = (.9, .16, 5000)
    alas('s01a', 's03b', 'gamelan_cepat', -19); alas('s04a', 's10b', 'gamelan_cepat', -23); alas('s11a', 's15a', 'gamelan_cepat', -26, turun=.12)
    t('s03a', max(.05, ada('s03a', 'kucongkel', .6) - .05), 'derit_2', -10, gema=kayu); t('s03b', .2, 'kain', -16, nada=.8); [t(s, a, 'derit_1', -19, nada=.6, gema=kayu) for s, a in (('s04a', .3), ('s04b', .4), ('s04b', 1.7))]
    langkah(X, 's05a', .2, 3, .6, -17); t('s05b', max(.05, ada('s05b', 'hilang', 1.4) - .05), 'cinematic-drum-big', -9, hi=1500, gema=dalam); langkah(X, 's06a', .2, 6, .34, -14); langkah(X, 's06b', max(.05, ada('s06b', 'gelang', .1)), 9, .32, -8); langkah(X, 's07a', .2, 3, .7, -18)
    t('s08a', .5, 'kait', -15); t('s10a', max(.05, ada('s10a', 'keluar', .8) - .15), 'derit_3', -10, gema=(.9, .18, 4200)); langkah(X, 's13a', .3, 2, .8, -17)
    t('s15b', .14, 'gong', -6, gema=(3.0, .30, 3000)); j = .55; [t('s16a', j + .035 * i, f'kayu_{i % 4 + 1}', -13 - 1.2 * i, nada=.9 + .07 * i, gema=kayu) for i in range(4)]; t('s16b', .75, 'mendarat', -13); t('s16b', .85, 'mendarat', -15, nada=1.15); t('s16c', .10, 'gelang_1', -13, gema=(1.2, .22, 9000)); t('s16c', .62, 'gelang_2', -19, gema=(1.2, .22, 9000))
    alas('s18a', 's18b', 'angin', -27, hi=3000); alas('s19a', 's20a', 'ruang', -27); a = ada('s20b', 'nari', 1.8); t('s20b', max(.05, a - .1), 'gamelan_pelan', -17, hi=2600); langkah(X, 's21b', max(.05, ada('s21b', 'kakinya', .1)), 3, .72, -12); alas('s22a', 's22a', 'ruang', -27)
    b = ada('s22b', 'tangannya', .6); alas('s22b', 's22c', 'gamelan_pelan', -19, naik=max(.4, b), hi=3200)
