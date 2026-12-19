import React from 'react';
import type {Word} from './types';

// Subtitle per 1–3 kata: kapital, putih tebal, garis hitam, kata yang sedang diucapkan kuning.
// Posisi bawah, 300 px dari tepi bawah (setara MarginV=300).
export const Subtitle: React.FC<{words: Word[]; t: number; horror?: boolean}> = ({words, t, horror}) => {
  if (!words.length) return null;
  const chunks: Word[][] = [];
  let cur: Word[] = [];
  for (const w of words) {
    cur.push(w);
    const end = /[.,!?;:]$/.test(w.w);
    if (cur.length === 3 || end || cur.join(' ').length > 16) { chunks.push(cur); cur = []; }
  }
  if (cur.length) {
    if (cur.length === 1 && chunks.length && chunks[chunks.length - 1].length < 3) chunks[chunks.length - 1].push(...cur);
    else chunks.push(cur);
  }
  const i = chunks.findIndex((c, k) => t >= c[0].s - 0.05 && t < (chunks[k + 1]?.[0].s ?? c[c.length - 1].e + 0.4) - 0.05);
  if (i < 0) return null;
  return (
    <div style={{position: 'absolute', left: 60, right: 60, bottom: 300, display: 'flex', justifyContent: 'center', flexWrap: 'wrap',
      gap: '0 22px', fontFamily: 'Poppins', fontWeight: 800, fontSize: 82, lineHeight: 1.12, textAlign: 'center', textTransform: 'uppercase'}}>
      {chunks[i].map((w, k) => {
        const on = t >= w.s && t < w.e + 0.08;
        return (
          <span key={k} style={{color: on ? (horror ? '#ff3a3a' : '#ffe14d') : horror ? '#f1ede6' : '#ffffff', WebkitTextStroke: '13px #111', paintOrder: 'stroke fill',
            textShadow: '0 8px 0 rgba(0,0,0,0.35)', transform: on ? (horror ? `scale(1.06) translate(${Math.sin(t * 60) * 2}px, ${Math.cos(t * 47) * 2}px)` : 'scale(1.06)') : 'none', display: 'inline-block'}}>
            {w.w.replace(/[.,;:]$/, '')}
          </span>
        );
      })}
    </div>
  );
};
