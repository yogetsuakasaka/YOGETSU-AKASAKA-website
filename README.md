# Yogetsu Akasaka 公式サイト

Astro 5 で作る日英対応の静的サイトです。公開先は Cloudflare Pages を予定しています（**未公開**）。

## 開発

```bash
npm install
```

```bash
npm run dev
```

```bash
npm run build
```

`npm run dev` で開発用サーバー、`npm run build` で `dist/` に本番用のファイルを出力します。

## 構成

| パス | 内容 |
|---|---|
| `src/i18n/ui.ts` | 日英の文言（ページ本文もここにまとめて管理） |
| `src/data/site.ts` | SNSのリンク、代表動画のID、決済リンク、フォームの送信先 |
| `src/data/events.ts` | イベント（1件追加すれば Events ページとトップに反映） |
| `src/views/*.astro` | 各ページの見た目（日英で共通） |
| `src/pages/` と `src/pages/en/` | 日本語は `/`、英語は `/en/` のURLを作る薄いファイル |
| `src/assets/photos/` | 写真（ビルド時に AVIF と WebP に自動変換） |
| `design/logo/` | ロゴの方向性案（叩き台） |
| `docs/copy-review.md` | 現行Wixの文章と改訂案の比較表 |

## 公開前の状態

- `<meta name="robots" content="noindex">` を入れており、検索エンジンには登録されません（本番移行時に外します）。
- 写真は現行Wixサイトから仮に取り込んだものです。Dropbox の元データが届いたら差し替えます。
- 決済（KOMOJU）、フォームの送信、GitHub、DNS は**どれも未接続**です。
