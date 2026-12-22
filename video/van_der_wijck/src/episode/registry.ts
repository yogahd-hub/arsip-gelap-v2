// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import vanderwijck from './backgrounds/vanderwijck';
import daun_pintu from './props/daun_pintu';
import kuntilanak from './props/kuntilanak';
import pilar_depan from './props/pilar_depan';
import pocong from './props/pocong';
import rombongan from './props/rombongan';
import siswa from './props/siswa';

export const backgrounds: AssetMap = {
  vanderwijck,
};

export const props: AssetMap = {
  daun_pintu,
  kuntilanak,
  pilar_depan,
  pocong,
  rombongan,
  siswa,
};

export const characters: AssetMap = {
};
