// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import jendela_terakhir from './backgrounds/jendela_terakhir';
import lorong_puing from './backgrounds/lorong_puing';
import lorong_samping from './backgrounds/lorong_samping';
import pagar_pintu from './backgrounds/pagar_pintu';
import pilar_arsip from './backgrounds/pilar_arsip';
import rumah_darmo from './backgrounds/rumah_darmo';
import bayangan_jendela from './props/bayangan_jendela';

export const backgrounds: AssetMap = {
  jendela_terakhir,
  lorong_puing,
  lorong_samping,
  pagar_pintu,
  pilar_arsip,
  rumah_darmo,
};

export const props: AssetMap = {
  bayangan_jendela,
};

export const characters: AssetMap = {
};
