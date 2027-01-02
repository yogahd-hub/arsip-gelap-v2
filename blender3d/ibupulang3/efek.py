"""Efek Ibu Pulang Part 3: langkah berat s14 @bunyinya dan s18 @lompat, derit + hantaman pintu s15-s16, rumble s12 dan s19, hit s10 dan s16, dari naskah + bunyi benda yang terlihat."""
DR_ = (0, .62, 1.28, 1.95, 2.6, 3.2)      # sama dengan scenes.DR_
def efek(X):
    t, alas, w = X.taruh, X.alas, X.w; kamar = (.6, .16, 4200); luar = (1.0, .14, 3800); besar = (1.2, .24, 3200); D = lambda s: X.A[s][1] if s in X.A else 0
    def ada(s, k, lain): return X.K.get(s, {}).get(k, lain)
    alas('s02b', 's02b', 'angin', -21, hi=1800); alas('s03a', 's05b', 'ruang', -28); alas('s06b', 's12b', 'angin', -20, hi=2600); alas('s13a', 's15c', 'ruang', -26, nada=.8); alas('s14a', 's14b', 'angin', -21, hi=1800); alas('s16a', 's20b', 'angin', -21, hi=1700)
    def berat(s, a, db, g=luar, hi=1500):
        if 0 <= a < D(s) - .12: t(s, a, 'mendarat', db, nada=.62, gema=g, hi=hi); t(s, a, 'impact-deep-soft', db - 2, nada=.8, gema=g, hi=700)
    def dorong(s, t0, db):
        for k in DR_:
            if t0 + k < D(s) - .15: t(s, t0 + k, 'impact-deep-firm', db, nada=.85, gema=besar, hi=1700); t(s, t0 + k + .03, 'pintu1', db - 5, nada=.7, gema=besar)
    [t('s01a', a, f'kayu_{i % 4 + 1}', -19, gema=kamar) for i, a in enumerate((.25, .65, 1.05, 1.4)) if a < D('s01a') - .1]; t('s02a', .3, 'kain', -22); [t('s03a', a, f'kayu_{i + 1}', -21, gema=kamar) for i, a in enumerate((.3, .8))]; t('s04a', .4, 'kain', -23, gema=kamar)
    t('s06a', .15, 'derit_1', -19, hi=3000, gema=kamar); t('s07b', .5, 'kain', -25); t('s09a', 1.2, 'kain', -26, nada=1.4)
    t('s10a', max(.02, ada('s10a', 'ditarik', .4) - .04), 'cinematic-drum-big', -8.5, hi=1500, gema=(1.2, .24, 2400)); t('s10a', ada('s10a', 'ditarik', .4), 'kain', -17)
    t('s12c', max(.02, ada('s12c', 'lehernya', .1) - .05), 'bass-rumble-medium', -10, hi=900); t('s13a', .3, 'derit_2', -24, hi=2500, gema=kamar); t('s13b', .6, 'kait', -23, nada=.6, gema=kamar)
    b = ada('s14a', 'bunyinya', 1.0); [berat('s14a', a, -9.5, kamar, 2200) for a in (.60, 1.75)]
    p = max(.15, ada('s15a', 'didorong', .5) - .05); t('s15a', max(.02, p - .1), 'derit_3', -12, nada=.75, gema=besar, hi=3200); dorong('s15a', p, -9)
    a = max(.55, ada('s15b', 'lepas', .9)); t('s15b', .10, 'derit_2', -14, nada=.7, gema=besar, hi=3000); t('s15b', .05, 'impact-deep-firm', -11, nada=.85, gema=besar, hi=1700); t('s15b', a, 'impact-deep-firm', -8, gema=besar, hi=2600); t('s15b', a, 'kait', -11, nada=.7, gema=besar); t('s15b', a + .52, 'kait', -14, nada=.9, gema=besar)
    a = max(.75, ada('s15c', 'kedua', 1.0) + .10); t('s15c', .10, 'derit_1', -13, nada=.65, gema=besar, hi=3000); [t('s15c', q, 'impact-deep-firm', -10, nada=.85, gema=besar, hi=1700) for q in (.05, max(.35, a - .30))]; t('s15c', a, 'impact-deep-firm', -7.5, gema=besar, hi=2800); t('s15c', a, 'kait', -11, nada=.65, gema=besar)
    a = max(.22, ada('s16a', 'jebol', .6) - .06); t('s16a', a, 'cinematic-drum-big', -7, hi=2000, gema=(1.8, .28, 2600)); t('s16a', a + .10, 'impact-deep-firm', -7.5, nada=.8, gema=besar, hi=2600); t('s16a', a + .55, 'derit_3', -17, nada=.8, gema=besar)
    [berat('s18a', a, -10, kamar, 1800) for a in (.24 * D('s18a'), .52 * D('s18a'), .80 * D('s18a'))]; t('s18a', .30 * D('s18a') + .45, 'kait', -10, nada=.45, gema=besar); t('s18a', .30 * D('s18a') + .68, 'kait', -15, nada=.5, gema=besar); berat('s18b', max(.55, ada('s18b', 'lompat', .4) + .25), -9, kamar, 1800)
    t('s19a', max(.02, ada('s19a', 'menjerit', .5) - .05), 'bass-rumble-medium', -9, hi=1100); t('s19b', max(.03, ada('s19b', 'mati', .1)), 'digital-power-down', -13, nada=.72, gema=kamar); t('s19b', max(.85, ada('s19b', 'nyala', 1.4) - .10), 'saklar', -15, gema=kamar)
