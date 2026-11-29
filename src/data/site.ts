/**
 * サイト共通の設定。
 * 決済・フォーム送信先などの外部接続は、承認後にここへ設定する。
 */
export const site = {
  nameEn: 'Yogetsu Akasaka',
  nameJa: '赤坂 陽月',
  /** EPK 2026 記載の依頼窓口 */
  email: 'bookings@yogetsuakasaka.com',
  social: {
    instagram: 'https://www.instagram.com/yochanting',
    youtube: 'https://www.youtube.com/@yogetsuakasaka',
    spotify: 'https://open.spotify.com/artist/5x5CCr6qXbarmVN3K6o32h',
    x: 'https://x.com/yochanting',
    facebook: 'https://www.facebook.com/yochanting',
    linkedin: 'https://www.linkedin.com/in/yogetsu-akasaka-454697308/',
  },
  /** トップの「Performance Video」で再生する YouTube 動画 ID（未設定ならチャンネルへリンク） */
  featuredVideoId: 'nvIGCMhjkvw',
  /** KOMOJU の決済リンク（未接続の間は空 → 「受付準備中」表示） */
  presenceCheckoutUrl: '',
  /** Booking フォームの送信先（未接続の間は空 → メール案内を表示） */
  bookingEndpoint: '',
  /** メーリングリスト（Kit）フォーム送信先（未接続の間は空 → 準備中案内を表示） */
  newsletterEndpoint: '',
};

/** Music ページに並べる YouTube 動画（EPK 2026 掲載分。タイトルは YouTube 公式情報） */
export const videos = [
  { id: 'nvIGCMhjkvw', tag: { ja: '最多再生', en: 'Most Viewed' }, title: 'Heart Sutra Beatbox Remix ─ 般若心経ビートボックス Remix' },
  { id: 'OSpVV3vTM1M', tag: { ja: 'フェスティバル', en: 'Festival' }, title: 'Music For Inner Journey ─ Colours of Ostrava 2024' },
  { id: 'dlLY5jhJ2qI', tag: { ja: '瞑想', en: 'Meditation' }, title: 'Sound Meditation ─ 432Hz Handpan & Buddhist Mantra Chanting' },
  { id: 'ILxH0FWHdKY', tag: { ja: 'ドキュメンタリー', en: 'Documentary' }, title: 'MONK 3.0 ─ A Documentary of Beatbox Monk' },
];

/** 主な出演・掲載実績（ロゴではなく文字で表示） */
export const featuredOn = [
  'SXSW',
  'TEDx',
  'NHK WORLD-JAPAN',
  'VICE',
  'AFP',
  'Time Out Tokyo',
  'Wonderfruit',
  'Shambala',
  'BaliSpirit Festival',
  'Colours of Ostrava',
  'Envision Festival',
  'Esalen Institute',
  'Spirit Rock',
  'San Francisco Zen Center',
  'Mindvalley',
  'Biohacker Summit',
];
