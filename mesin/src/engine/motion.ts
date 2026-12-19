import {Easing, interpolate, spring} from 'remotion';

const W = 1080;
const H = 1920;

// Gerak kamera untuk seluruh adegan. Mengembalikan CSS transform + transform-origin.
export function camera(move: string, strength = 0.5, f: number, dur: number, focus?: {x: number; y: number}, snapAt?: number) {
  const p = interpolate(f, [0, Math.max(1, dur - 1)], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.inOut(Easing.cubic),
  });
  const k = Math.max(0, Math.min(1, strength));
  const origin = focus ? `${(focus.x / W) * 100}% ${(focus.y / H) * 100}%` : '50% 50%';
  let s = 1.04, x = 0, y = 0, r = 0;
  switch (move) {
    case 'push_in': s = 1.02 + 0.28 * k * p; break;
    case 'pull_back': s = 1.02 + 0.28 * k * (1 - p); break;
    case 'pan_left': s = 1.12 + 0.1 * k; x = (s - 1) * (W / 2) * (1 - 2 * p) * 0.9; break;
    case 'pan_right': s = 1.12 + 0.1 * k; x = -(s - 1) * (W / 2) * (1 - 2 * p) * 0.9; break;
    case 'pan_up': s = 1.12 + 0.1 * k; y = -(s - 1) * (H / 2) * (1 - 2 * p) * 0.9; break;
    case 'pan_down': s = 1.12 + 0.1 * k; y = (s - 1) * (H / 2) * (1 - 2 * p) * 0.9; break;
    case 'shake': {
      s = 1.08;
      const amp = (8 + 22 * k) * Math.max(0.15, 1 - f / 18);
      x = Math.sin(f * 2.1) * amp; y = Math.cos(f * 2.9) * amp * 0.7; break;
    }
    // Bingkai SELALU lurus (aturan produksi Arsip Gelap): tilt & dutch tidak memutar layar.
    case 'tilt': s = 1.08 + 0.04 * k; y = (s - 1) * (H / 2) * (1 - 2 * p) * 0.6; break; // geser naik-turun pelan
    case 'creep': { // merayap pelan, nyaris tak terasa, sedikit melayang
      const lin = f / Math.max(1, dur - 1);
      s = 1.02 + 0.14 * k * lin; x = Math.sin(f / 40) * 6; y = Math.cos(f / 55) * 5; break;
    }
    case 'dutch': { // gelisah: zoom pelan + oleng samping kecil, tanpa rotasi
      s = 1.1 + 0.08 * k * p; x = Math.sin(f / 21) * (10 + 12 * k); y = Math.sin(f / 33) * 6; break;
    }
    case 'snap_zoom': { // diam, lalu menyentak masuk di 45% adegan
      const t0 = snapAt ?? dur * 0.45;
      const q = interpolate(f, [t0, t0 + 6], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
      s = 1.02 + 0.03 * p + (0.25 + 0.2 * k) * q; break;
    }
    default: s = 1.03 + 0.03 * p; // static: tetap sedikit hidup
  }
  return {transform: `translate(${x}px, ${y}px) scale(${s}) rotate(${r}deg)`, transformOrigin: origin};
}

// Gerak berulang sebuah elemen (bukan kamera). Titik putar di tengah-bawah.
export function anim(name: string | undefined, f: number, fps: number) {
  const t = f / fps;
  switch (name) {
    case 'float': return `translateY(${Math.sin(t * Math.PI) * 14}px)`;
    case 'swing': return `rotate(${Math.sin(t * 4) * 10}deg)`;
    case 'sway': return `rotate(${Math.sin(t * 1.8) * 4}deg)`;
    case 'shake': return `translateX(${Math.sin(f * 1.7) * 7}px)`;
    case 'tremble': return `translate(${Math.sin(f * 3.1) * 3}px, ${Math.cos(f * 2.3) * 2}px)`;
    case 'bounce': return `translateY(${-Math.abs(Math.sin(t * 5)) * 34}px)`;
    case 'spin': return `rotate(${f * 4}deg)`;
    case 'pulse': return `scale(${1 + Math.sin(t * 6) * 0.05})`;
    case 'walk': return `translateY(${-Math.abs(Math.sin(t * 9)) * 12}px) rotate(${Math.sin(t * 9) * 3}deg)`;
    case 'nod': return `rotate(${Math.sin(t * 7) * 4}deg)`;
    case 'hammer': {
      // angkat pelan lalu menghantam; gambar palu dengan gagang di bawah-tengah
      const ph = (f % 22) / 22;
      const a = ph < 0.7 ? -48 * (ph / 0.7) : -48 + 62 * ((ph - 0.7) / 0.3);
      return `rotate(${a}deg)`;
    }
    default: return '';
  }
}

// Animasi masuk. f0 = frame saat elemen mulai muncul.
export function enter(name: string | undefined, f: number, f0: number, fps: number) {
  const d = f - f0;
  if (d < 0) return {opacity: 0, transform: ''};
  const sp = spring({frame: d, fps, config: {damping: 13, stiffness: 140}});
  const lin = Math.min(1, d / 10);
  switch (name) {
    case 'pop': return {opacity: 1, transform: `scale(${sp})`};
    case 'fade': return {opacity: lin, transform: ''};
    case 'slide_left': return {opacity: lin, transform: `translateX(${(1 - sp) * -500}px)`};
    case 'slide_right': return {opacity: lin, transform: `translateX(${(1 - sp) * 500}px)`};
    case 'drop': return {opacity: 1, transform: `translateY(${(1 - sp) * -900}px)`};
    case 'rise': return {opacity: lin, transform: `translateY(${(1 - sp) * 260}px)`};
    default: return {opacity: 1, transform: ''};
  }
}
