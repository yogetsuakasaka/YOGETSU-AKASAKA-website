/**
 * 出演・ワークショップの予定と実績。
 * 1件追加するだけで Events ページとトップに反映される。日付は YYYY-MM-DD。
 */
export type EventItem = {
  /** YYYY-MM-DD。月日が不明な実績は YYYY のみでよい */
  date: string;
  endDate?: string;
  category: 'festival' | 'workshop' | 'retreat' | 'talk' | 'online' | 'live';
  title: { ja: string; en: string };
  place: { ja: string; en: string };
  url?: string;
};

export const events: EventItem[] = [
  {
    date: '2026-06-06',
    endDate: '2026-06-07',
    category: 'festival',
    title: { ja: '河回（ハフェ）フェスティバル', en: 'Hahoe Festival' },
    place: { ja: '韓国・安東', en: 'Andong, South Korea' },
  },
  {
    date: '2026-05-24',
    category: 'live',
    title: { ja: '弘大禅院（Just Be）ライブ公演', en: 'Live Performance at Hongdae Seonwon (Just Be)' },
    place: { ja: '韓国・ソウル', en: 'Seoul, South Korea' },
  },
  {
    date: '2026-05-03',
    category: 'workshop',
    title: {
      ja: 'A Living Zen Ceremony（Dambi Kim と共に）',
      en: 'A Living Zen Ceremony with Dambi Kim',
    },
    place: { ja: 'サンフランシスコ禅センター', en: 'San Francisco Zen Center' },
  },
  {
    date: '2026',
    category: 'live',
    title: { ja: 'TEDx オープニング・パフォーマンス', en: 'TEDx Opening Performance' },
    place: { ja: '日本・東京', en: 'Tokyo, Japan' },
  },
  {
    date: '2026',
    category: 'live',
    title: { ja: 'エサレン研究所 出演', en: 'Esalen Institute Appearance' },
    place: { ja: '米国・ビッグサー', en: 'Big Sur, California' },
  },
  {
    date: '2026',
    category: 'festival',
    title: { ja: 'Spirit Rock: Sacred Sounds', en: 'Spirit Rock: Sacred Sounds' },
    place: { ja: '米国・カリフォルニア', en: 'California, USA' },
  },
  {
    date: '2026',
    category: 'festival',
    title: { ja: 'Envision Festival', en: 'Envision Festival' },
    place: { ja: 'コスタリカ・ウビタ', en: 'Uvita, Costa Rica' },
  },
  {
    date: '2026',
    category: 'festival',
    title: { ja: 'LA Freedom Festival', en: 'LA Freedom Festival' },
    place: { ja: '米国・ロサンゼルス', en: 'Los Angeles, USA' },
  },
  {
    date: '2025',
    category: 'festival',
    title: { ja: 'Wonderfruit', en: 'Wonderfruit' },
    place: { ja: 'タイ・パタヤ', en: 'Pattaya, Thailand' },
  },
  {
    date: '2025-04-27',
    category: 'retreat',
    title: { ja: 'エサレン研究所 リトリート', en: 'Retreat at Esalen Institute' },
    place: { ja: '米国・ビッグサー', en: 'Big Sur, California' },
  },
  {
    date: '2024-07-17',
    endDate: '2024-07-18',
    category: 'festival',
    title: { ja: 'Colours of Ostrava（Cacao Stage / Fresh Stage）', en: 'Colours of Ostrava (Cacao Stage & Fresh Stage)' },
    place: { ja: 'チェコ・オストラヴァ', en: 'Ostrava, Czech Republic' },
  },
  {
    date: '2023',
    endDate: '2024',
    category: 'festival',
    title: {
      ja: 'SXSW 公式アーティスト／SXSW 2023 NASA 基調講演直前演奏',
      en: 'SXSW Official Artist / Prelude performance before NASA’s keynote (SXSW 2023)',
    },
    place: { ja: '米国・オースティン', en: 'Austin, Texas' },
  },
];

export const categoryLabel = {
  festival: { ja: 'フェスティバル', en: 'Festival' },
  workshop: { ja: 'ワークショップ', en: 'Workshop' },
  retreat: { ja: 'リトリート', en: 'Retreat' },
  talk: { ja: '講演', en: 'Talk' },
  online: { ja: 'オンライン', en: 'Online' },
  live: { ja: 'ライブ', en: 'Live' },
} as const;

/** 今日を基準に「今後」と「過去」に分ける（ビルド時に判定） */
export function splitEvents(today = new Date()) {
  const key = today.toISOString().slice(0, 10);
  const sorted = [...events].sort((a, b) => a.date.localeCompare(b.date));
  // 年のみの日付は年末扱いで比較
  const end = (e: EventItem) => {
    const d = e.endDate ?? e.date;
    return d.length === 4 ? `${d}-12-31` : d;
  };
  const upcoming = sorted.filter((e) => end(e) >= key && e.date.length > 4);
  const past = sorted.filter((e) => !upcoming.includes(e)).sort((a, b) => b.date.localeCompare(a.date));
  return { upcoming, past };
}

export function formatDate(e: EventItem, lang: 'ja' | 'en') {
  const one = (d: string) => {
    if (d.length === 4) return d;
    const dt = new Date(`${d}T00:00:00Z`);
    return lang === 'ja'
      ? `${dt.getUTCFullYear()}年${dt.getUTCMonth() + 1}月${dt.getUTCDate()}日`
      : dt.toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric', timeZone: 'UTC' });
  };
  if (!e.endDate) return one(e.date);
  if (e.date.length === 4) return `${e.date}–${e.endDate}`;
  return `${one(e.date)} – ${one(e.endDate)}`;
}
