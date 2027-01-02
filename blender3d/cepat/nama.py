"""Nama yang mudah dicari di tab Releases, dari "title" di episode.json: 'Ibu Pulang — Part 5' -> judul, nama berkas, tag."""
import re


def nama(e, ID, no):
    t = re.sub(r'\s*[—–]\s*', ' - ', e.get('title') or ID.replace('_', ' ').title()).strip()
    if e.get('tamat') and 'tamat' not in t.lower(): t += ' (TAMAT)'
    b = re.sub(r'[^A-Za-z0-9]+', '-', t).strip('-')
    return f'{t} · render {no}', b + '.mp4', f'video-{int(no):04d}-{b.lower()}'   # GitHub mengurutkan rilis di hari yang sama menurut nama tag (Z ke A): nomor render di depan = yang terbaru paling atas
