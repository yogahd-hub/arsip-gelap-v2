import React from 'react';
import type {AssetProps} from '../../engine/types';

// "Aku" — siswa SMA study tour, dilihat orang ketiga. Kemeja putih, celana abu-abu, sepatu hitam bertali putih, tas ransel biru, rambut hitam pendek.
// Proporsi orang dewasa muda (kepala ±1/7 tinggi badan), anatomi lengkap: paha, betis, kaki, lengan atas/bawah, tangan.
// pose (semua BERGERAK):
//  jalan      (520x1400) samping menghadap kanan, siklus jalan (kaki & tangan berayun, badan naik-turun)
//  lari       (620x1400) samping, langkah lebar, badan condong, lengan menekuk
//  belakang   (520x1400) dari belakang berjalan menjauh (mengecil pelan), ransel terlihat
//  jongkok    (900x1400) samping, satu lutut di lantai, mengikat tali sepatu kaki depan; di akhir kepala mendongak kaget
//  toleh      (520x1400) berdiri memegang ponsel menyala, kepala menoleh kiri-kanan
//  mundur     (620x1400) kaget: badan condong ke belakang, satu kaki mundur, tangan terangkat, bergeser mundur
//  bahu       (1080x1920) dari balik bahu (over the shoulder): belakang kepala & bahu kiri bawah bingkai, napas, kepala sedikit menoleh
// warna: gunakan prop elemen "variant" via pose suffix tidak perlu; rombongan memakai komponen Siswa langsung.
const INK = '#0a0806', KULIT = '#c08a5a', KULIT_D = '#9a6a42', BAJU = '#ecebe6', BAJU_D = '#c8c6be', CELANA = '#6a6e78', CELANA_D = '#4e525a', SEPATU = '#141416', RAMBUT = '#141210', TAS = '#2a4a7a', TAS_D = '#1c3456';
const clamp = (v: number) => Math.max(0, Math.min(1, v));
const ease = (v: number) => { const t = clamp(v); return t * t * (3 - 2 * t); };
const rad = (d: number) => (d * Math.PI) / 180;
type Pt = [number, number];
const go = (p: Pt, len: number, ang: number): Pt => [p[0] + Math.sin(rad(ang)) * len, p[1] + Math.cos(rad(ang)) * len];

const Limb = ({pts, w, c, o = INK}: {pts: Pt[]; w: number; c: string; o?: string}) => {
  const d = pts.map((p, i) => `${i ? 'L' : 'M'}${p[0]} ${p[1]}`).join(' ');
  return <g><path d={d} stroke={o} strokeWidth={w + 8} strokeLinecap="round" strokeLinejoin="round" fill="none" /><path d={d} stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" fill="none" /></g>;
};
const Sepatu = ({a, dir = 1, tilt = 0}: {a: Pt; dir?: number; tilt?: number}) => (
  <g transform={`translate(${a[0]} ${a[1]}) rotate(${tilt}) scale(${dir} 1)`}>
    <path d="M-28 -18 Q-34 18 -22 26 H86 Q100 22 96 6 Q80 -14 40 -22 Z" fill={SEPATU} stroke={INK} strokeWidth="5" />
    <path d="M-24 22 H92" stroke="#e8e4dc" strokeWidth="8" />
    {[0, 1, 2].map((i) => <path key={i} d={`M${8 + i * 14} -16 l10 10`} stroke="#e8e4dc" strokeWidth="5" />)}
  </g>
);
const Kepala = ({c, look = 1, down = 0, back = false}: {c: Pt; look?: number; down?: number; back?: boolean}) => (
  <g transform={`translate(${c[0]} ${c[1]}) rotate(${down}) scale(${look} 1)`}>
    <rect x="-20" y="50" width="40" height="44" fill={KULIT} stroke={INK} strokeWidth="5" />
    <ellipse cx="0" cy="0" rx="66" ry="78" fill={KULIT} stroke={INK} strokeWidth="6" />
    {back ? <path d="M-68 10 Q-70 -82 0 -84 Q70 -82 68 10 Q60 40 40 50 Q0 30 -40 50 Q-60 40 -68 10 Z" fill={RAMBUT} />
      : <>
        <path d="M-68 6 Q-70 -84 4 -84 Q66 -80 70 -20 Q40 -50 -10 -40 Q-30 -10 -40 20 Z" fill={RAMBUT} />
        <ellipse cx="-14" cy="6" rx="14" ry="20" fill={KULIT_D} stroke={INK} strokeWidth="4" />
        <circle cx="34" cy="-4" r="7" fill={INK} />
        <path d="M30 -24 l20 -4" stroke={INK} strokeWidth="5" />
        <path d="M60 8 q12 10 2 20" stroke={INK} strokeWidth="5" fill="none" />
        <path d="M30 44 q14 4 22 -4" stroke={INK} strokeWidth="5" fill="none" />
      </>}
  </g>
);
const Badan = ({s, h, lean = 0, tas = true}: {s: Pt; h: Pt; lean?: number; tas?: boolean}) => {
  const mid: Pt = [(s[0] + h[0]) / 2, (s[1] + h[1]) / 2]; const ang = Math.atan2(h[0] - s[0], h[1] - s[1]) * -180 / Math.PI;
  return <g>
    {tas && <g transform={`translate(${mid[0] - 70} ${mid[1] - 40}) rotate(${ang + lean})`}><rect x="-60" y="-140" width="110" height="240" rx="36" fill={TAS} stroke={INK} strokeWidth="6" /><rect x="-50" y="20" width="90" height="60" rx="16" fill={TAS_D} /></g>}
    <g transform={`translate(${mid[0]} ${mid[1]}) rotate(${ang})`}>
      <path d="M-62 -210 Q-74 -60 -64 200 H66 Q76 -60 62 -210 Q0 -232 -62 -210 Z" fill={BAJU} stroke={INK} strokeWidth="6" />
      <path d="M18 -200 V180" stroke={BAJU_D} strokeWidth="5" />
      <rect x="-66" y="180" width="132" height="34" fill={CELANA} stroke={INK} strokeWidth="5" />
      {tas && <path d="M-40 -210 Q-50 -40 -30 60" stroke={TAS_D} strokeWidth="16" fill="none" />}
    </g>
  </g>;
};

const Siswa: React.FC<AssetProps> = ({frame: f, durationInFrames: D, pose}) => {
  const T = f / Math.max(1, D); const m = pose ?? 'jalan';

  if (m === 'jalan' || m === 'lari' || m === 'toleh' || m === 'mundur') {
    const lari = m === 'lari'; const ph = f / (lari ? 3.2 : 5.5);
    const amp = lari ? 42 : m === 'jalan' ? 24 : 0; const bob = (lari ? 14 : 8) * Math.abs(Math.cos(ph)) * (amp ? 1 : 0);
    const lean = lari ? 14 : m === 'mundur' ? -10 * ease(T * 3) : 0;
    const back = m === 'mundur' ? -90 * ease(T * 1.5) : 0;
    const H: Pt = [260 + back, 780 + bob]; const S = go(H, 410, 180 - lean);
    const leg = (a: number, bend: number) => { const k = go(H, 330, a); const an = go(k, 320, a - bend); return [H, k, an] as Pt[]; };
    let L1: Pt[], L2: Pt[];
    if (m === 'mundur') { const st = ease(T * 3); L1 = leg(-24 * st, 6); L2 = leg(8, 4); }
    else if (m === 'toleh') { L1 = leg(4, 2); L2 = leg(-4, 2); }
    else { L1 = leg(amp * Math.sin(ph), (lari ? 60 : 22) * Math.max(0, Math.sin(ph + 1.2)) + 4); L2 = leg(-amp * Math.sin(ph), (lari ? 60 : 22) * Math.max(0, Math.sin(ph + 1.2 + Math.PI)) + 4); }
    const arm = (c: number, d: number) => { const e = go(S, 220, c); const w = go(e, 200, c + d); return [S, e, w] as Pt[]; };
    let A1: Pt[], A2: Pt[];
    if (lari) { A1 = arm(-40 * Math.sin(ph), 80); A2 = arm(40 * Math.sin(ph), 80); }
    else if (m === 'toleh') { A1 = arm(10, 110); A2 = arm(25, 100); }
    else if (m === 'mundur') { const u = ease(T * 3); A1 = arm(20 + 40 * u, 30 + 40 * u); A2 = arm(30 + 40 * u, 40 + 30 * u); }
    else { A1 = arm(-20 * Math.sin(ph), 18); A2 = arm(20 * Math.sin(ph), 18); }
    const look = m === 'toleh' ? (Math.sin(f / 22) > 0 ? 1 : -1) : 1;
    const headC: Pt = go(S, 140, 180 - lean - (m === 'mundur' ? 6 : 0));
    const W = lari || m === 'mundur' ? 620 : 520;
    return (
      <svg width={W} height={1400} viewBox={`0 0 ${W} 1400`}>
        <g transform={`translate(${lari ? 50 : m === 'mundur' ? 150 : 0} ${-bob * 0.2})`}>
          <ellipse cx={H[0] + 20} cy="1372" rx="150" ry="18" fill="#000" opacity="0.35" />
          <Limb pts={A2} w={52} c={BAJU_D} />
          <Limb pts={L2} w={70} c={CELANA_D} /><Sepatu a={L2[2]} tilt={0} />
          <Badan s={S} h={H} lean={lean} />
          <Limb pts={L1} w={72} c={CELANA} /><Sepatu a={L1[2]} />
          <Kepala c={headC} look={look} down={lean * 0.5} />
          <Limb pts={A1} w={54} c={BAJU} />
          <circle cx={A1[2][0]} cy={A1[2][1]} r="26" fill={KULIT} stroke={INK} strokeWidth="5" />
          {m === 'toleh' && <g transform={`translate(${A1[2][0] - 10} ${A1[2][1] - 40})`}><rect x="-26" y="-44" width="52" height="92" rx="8" fill="#0a0a0c" stroke="#3a3e48" strokeWidth="4" /><rect x="-20" y="-38" width="40" height="80" rx="4" fill="#9ac8f0" opacity={0.6 + 0.3 * Math.sin(f / 3)} /><ellipse cx="40" cy="-140" rx="140" ry="120" fill="#9ac8f0" opacity="0.1" /></g>}
        </g>
      </svg>
    );
  }

  if (m === 'belakang') {
    const ph = f / 5.5; const s = 1 - ease(T) * 0.28; const lift = (i: number) => Math.max(0, Math.sin(ph + i * Math.PI)) * 40;
    return (
      <svg width={520} height={1400} viewBox="0 0 520 1400">
        <g transform={`translate(260 1380) scale(${s}) translate(-260 -1380) translate(${Math.sin(ph) * 6} ${-Math.abs(Math.cos(ph)) * 8})`}>
          <ellipse cx="260" cy="1372" rx="140" ry="16" fill="#000" opacity="0.35" />
          {[0, 1].map((i) => { const x = 215 + i * 90; const y = 1330 - lift(i); return <g key={i}><Limb pts={[[x, 800], [x + (i ? 4 : -4), 1060 - lift(i) * 0.5], [x, y]]} w={78} c={i ? CELANA_D : CELANA} /><g transform={`translate(${x - 40} ${y + 10})`}><path d="M0 0 H80 V30 Q40 44 0 30 Z" fill={SEPATU} stroke={INK} strokeWidth="5" /><path d="M2 28 H78" stroke="#e8e4dc" strokeWidth="6" /></g></g>; })}
          {[0, 1].map((i) => <Limb key={'a' + i} pts={[[150 + i * 220, 430], [134 + i * 252, 640 + Math.sin(ph + i * Math.PI) * 20], [140 + i * 240, 820 + Math.sin(ph + i * Math.PI) * 30]]} w={52} c={BAJU} />)}
          <path d="M150 400 Q130 600 160 840 H360 Q390 600 370 400 Q260 370 150 400 Z" fill={BAJU} stroke={INK} strokeWidth="6" />
          <rect x="150" y="820" width="220" height="40" fill={CELANA} stroke={INK} strokeWidth="5" />
          <rect x="175" y="440" width="170" height="300" rx="50" fill={TAS} stroke={INK} strokeWidth="6" />
          <rect x="195" y="610" width="130" height="90" rx="20" fill={TAS_D} />
          <path d="M190 410 Q180 520 200 600 M330 410 Q340 520 320 600" stroke={TAS_D} strokeWidth="14" fill="none" />
          <Kepala c={[260, 300]} back />
          {[-1, 1].map((sd) => <ellipse key={sd} cx={260 + sd * 66} cy="300" rx="14" ry="22" fill={KULIT_D} stroke={INK} strokeWidth="4" />)}
        </g>
      </svg>
    );
  }

  if (m === 'jongkok') {
    const tug = Math.sin(f / 4) * 10; const up = ease((T - 0.7) / 0.2);
    const H: Pt = [400, 1010]; const S: Pt = [600 - up * 60, 720 - up * 60];
    return (
      <svg width={900} height={1400} viewBox="0 0 900 1400">
        <ellipse cx="460" cy="1378" rx="360" ry="20" fill="#000" opacity="0.35" />
        <Limb pts={[H, [340, 1330], [120, 1340]]} w={72} c={CELANA_D} />
        <g transform="translate(100 1340) rotate(60)"><path d="M-20 -20 Q-26 16 -16 24 H70 Q82 20 78 6 Q64 -12 30 -20 Z" fill={SEPATU} stroke={INK} strokeWidth="5" /></g>
        <Limb pts={[[S[0] - 20, S[1] + 20], [650, 1000], [770 + tug, 1270]]} w={50} c={BAJU_D} />
        <circle cx={770 + tug} cy="1275" r="24" fill={KULIT} stroke={INK} strokeWidth="5" />
        <Badan s={S} h={H} />
        <Limb pts={[H, [690, 960], [700, 1290]]} w={74} c={CELANA} />
        <Sepatu a={[690, 1335]} />
        <g transform={`translate(745 1306) rotate(${tug * 1.5})`}><path d="M0 0 q-40 -50 -10 -70 q20 30 10 70 M0 0 q40 -50 10 -70 q-20 30 -10 70" stroke="#f0ece4" strokeWidth="6" fill="none" /></g>
        <Kepala c={[700 - up * 70, 640 - up * 110]} down={60 - up * 70} />
        <Limb pts={[S, [640, 980], [735 - tug, 1260]]} w={52} c={BAJU} />
        <circle cx={735 - tug} cy="1268" r="26" fill={KULIT} stroke={INK} strokeWidth="5" />
      </svg>
    );
  }

  // bahu: over the shoulder, kiri bawah bingkai
  const br = Math.sin(f / 14) * 6; const turn = Math.sin(f / 40) * 12;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920">
      <g transform={`translate(0 ${br})`}>
        <path d="M-80 1940 Q-60 1560 140 1500 Q300 1460 480 1520 Q640 1580 660 1940 Z" fill={BAJU} stroke={INK} strokeWidth="10" />
        <path d="M120 1520 Q100 1700 140 1940" stroke={TAS_D} strokeWidth="44" fill="none" />
        <rect x="230" y="1360" width="120" height="160" fill={KULIT} stroke={INK} strokeWidth="8" />
        <g transform={`translate(${290 + turn} 1180)`}>
          <ellipse cx="0" cy="0" rx="230" ry="260" fill={RAMBUT} stroke="#3a3a3e" strokeWidth="8" />
          <ellipse cx={200 + turn * 1.5} cy="40" rx="40" ry="66" fill={KULIT_D} stroke={INK} strokeWidth="8" />
          <path d="M-200 -60 Q0 -300 200 -60" stroke="#2a2826" strokeWidth="10" fill="none" />
        </g>
      </g>
    </svg>
  );
};
export default Siswa;
