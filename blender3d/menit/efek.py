"""Efek suara Satu Menit Part 1: sedikit saja, dan rekaman CCTV selalu bisu. wav earshot: jangkrik night/crickets, angin wind/open, ruang room_tone/quiet, jam clock/ticktock, bukapintu door/opening, derit_n door/creak, kunci lock/key, kait lock/latch, kayu_n step/floorboard, mendarat land/soft, saklar switch/industrial, ketuk tap/fingertip; sisanya id sfx-kit."""
def efek(X):
    t, alas, w = X.taruh, X.alas, X.w; dalam = (.7, .22, 4500)
    alas('s01a', 's01a', 'ruang', -30); alas('s02a', 's05a', 'jangkrik', -36, hi=5000); alas('s06a', 's11b', 'ruang', -30); alas('s12a', 's19b', 'ruang', -27); alas('s13a', 's13b', 'angin', -36, hi=1500)
    t('s02a', .02, 'bukapintu', -20); [t('s02a', .45 + i * .55, f'kayu_{i % 4 + 1}', -25) for i in range(3)]
    [t('s07a', a, 'click-tap-soft', -26, nada=.7) for a in (.70, 1.54)]
    t('s09a', max(.5, w('s09a', 'lompat') + .45), 'mendarat', -24)
    t('s10a', w('s10a', 'mati'), 'saklar', -24)
    t('s11b', .35, 'derit_2', -29, nada=.8, hi=2500, gema=dalam)
    t('s12a', w('s12a', 'masuk'), 'bass-rumble-long', -15, masuk=.5, keluar=1.2)
    k = w('s14b', 'dinding'); [t('s14b', a, 'jam', -18, pot=(0, 1.0)) for a in (k + .1, k + 1.1, k + 2.1)]
    z = w('s16a', 'klek'); t('s16a', z, 'kait', -11, gema=dalam); t('s16a', z, 'impact-deep-firm', -14); t('s16a', w('s16a', 'muter'), 'kunci', -17, gema=dalam)
    t('s19a', .02, 'bass-sub-drop-medium', -17); t('s19b', .02, 'bass-rumble-medium', -19, masuk=.5, keluar=1)
