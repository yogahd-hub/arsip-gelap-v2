// Dibuat otomatis oleh scripts/registry.py — id aset = nama file.
import type {AssetMap} from '../engine/types';
import gurita from './backgrounds/gurita';
import kuntilanak from './props/kuntilanak';
import pagar_balkon from './props/pagar_balkon';
import pocong from './props/pocong';

export const backgrounds: AssetMap = {
  gurita,
};

export const props: AssetMap = {
  kuntilanak,
  pagar_balkon,
  pocong,
};

export const characters: AssetMap = {
};
