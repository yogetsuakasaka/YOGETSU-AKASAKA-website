export const languages = { ja: '日本語', en: 'English' } as const;
export type Lang = keyof typeof languages;

/** ページキー → パス（日本語は接頭辞なし、英語は /en/） */
export const routes = {
  home: '',
  about: 'about',
  music: 'music',
  workshops: 'workshops',
  presence: 'presence',
  events: 'events',
  booking: 'booking',
} as const;
export type RouteKey = keyof typeof routes;

export function href(lang: Lang, key: RouteKey, hash = ''): string {
  const slug = routes[key];
  const base = lang === 'ja' ? '/' : '/en/';
  return `${base}${slug}${hash}`;
}

export const navOrder: RouteKey[] = [
  'about',
  'music',
  'workshops',
  'presence',
  'events',
  'booking',
];
