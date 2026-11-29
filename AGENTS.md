# AGENTS.md — Yogetsu Akasaka 公式サイト

このファイルは、AIエージェント（Antigravity など）がこのプロジェクトで作業するときの前提と決まりごとです。作業を始める前に必ず読んでください。

## 1. プロジェクトの目的
- 禅僧・ミュージシャン **赤坂陽月（Yogetsu Akasaka）** の公式サイトを新しく作る。
- 現在の Wix サイト（yogetsuakasaka.com）を将来置き換える。
- 日本語と英語をワンクリックで切り替えられる。
- オンライン講座「**A Moment of Presence**」（Zoom で開催）の申込と販売につなげる。
- 音楽活動、ワークショップ、出演・講演の依頼を紹介する。

## 2. 絶対に守ること（オーナーの承認が必要）
以下は、**オーナーの明示的な承認なしに行ってはいけない**。
- GitHub リポジトリの作成・push・公開設定の変更
- 外部への公開（Cloudflare Pages への接続やデプロイを含む）
- DNS の変更
- 決済（KOMOJU）の接続
- フォーム送信先・メール送信サービスの接続

そのほか、次のことも守る。
- お寺・ウェディング関連の既存プロジェクトとは**完全に独立**させる。それらのファイルやリポジトリには触れない。
- **電話番号・WhatsApp はサイトに載せない。**
- **EPK（プレス資料）はサイトとは別の資料**として扱う。サイトに置かない。
- 公開前のため、`<meta name="robots" content="noindex">` は外さない（本番移行時に外す）。

## 3. 技術構成
- **Astro 5**（静的サイト）。Node 22。
- 多言語は Astro 標準の i18n 機能を使う。日本語は `/`、英語は `/en/`。
- 将来の公開先は **Cloudflare Pages**（未接続）。フォームと決済は Pages Functions で実装する予定。
- 決済は **KOMOJU**。まず「決済リンクに飛ばすだけ」で始め、必要になったら Webhook で自動化する。

コマンド:
- `npm install`
- `npm run dev`（開発サーバー）
- `npm run build`（`dist/` に出力）

## 4. ファイル構成
| パス | 内容 |
|---|---|
| `src/i18n/ui.ts` | **日英の文言はすべてここ**（ページ本文も含む） |
| `src/i18n/utils.ts` | ページのパスと、日英ページの対応づけ |
| `src/data/site.ts` | SNS、連絡先、代表動画、YouTube 動画一覧、決済リンク（空）、フォーム／メルマガ送信先（空） |
| `src/data/events.ts` | イベント。1件追加すれば Events ページとトップに反映される。日付が年しか分からないものは `YYYY` のみ |
| `src/views/*.astro` | 各ページの見た目（日英で共通） |
| `src/pages/` と `src/pages/en/` | URL を作る薄いファイル（`<View lang="ja" />` だけ） |
| `src/components/` | Header（JP/EN 切替・全画面メニュー）、Footer、Enso（ロゴ）、Icon、PageHero、Newsletter |
| `src/styles/global.css` | 色・書体・余白の決まり（デザイントークン） |
| `src/assets/photos/` | 写真（ビルド時に AVIF/WebP に自動変換） |
| `design/logo/` | ロゴの生成スクリプトと全試作案 |
| `docs/copy-review.md` | 文章の改訂履歴と、確認待ちの事項 |
| `docs/second-opinion.md` | GPT にセカンドオピニオンを頼むときのテンプレート |

ページ（日英とも）は次の7つ。
Home / About / Music / Workshops / A Moment of Presence (`/presence`) / Events / Booking

**新しい文言を追加するときは、必ず日本語と英語の両方を `ui.ts` に書く。** 片方だけだと型エラーになる。

## 5. デザインの決まり
- コンセプト：**禅の静けさ × 現代的な音楽表現**。黒・琥珀色・温かい白が基調。**スマートフォン優先**。
- 色：墨黒 `#0E0D0B`、琥珀 `#C8893A`（明るい琥珀 `#E2B46F`）、温白 `#F4EFE6`、和紙色 `#E9E1D3`
- 書体：和文は Noto Serif JP（見出し）と Noto Sans JP（本文）、欧文は Cormorant Garamond（見出し）と Inter（本文）。すべて `@fontsource` で自前配信する。
- 動きは、ゆっくりした淡いフェードだけ。端末で「視差効果を減らす」設定をしている人には動きを止める。
- 写真は実際のアーティスト写真を使う（AI 生成の画像は使わない）。

## 6. ロゴ（確定）
- **L0：皆既日食**。光の冠に包まれた月（墨の円）の縁を、金の円相が走る形。名前の「陽月」（太陽と月）を表す。
- 元データは `design/logo/mark-L0-dark.svg`。サイトでは `src/assets/logo-mark.svg` を `src/components/Enso.astro` で表示する。
- 円相は、筆をシミュレーションして描いたもの（`design/logo/enso_brush.py` の **E1**）。**E1 の形を変えないこと**（乱数の順序を変えると形が変わる）。
- ファビコン（`public/favicon.svg`）は、小さいサイズ向けにかすれを省いた簡略版。
- 日食のロゴは黒い背景で使う前提。白い背景用は未作成。

## 7. 内容に関する事実（出典：EPK 2026・現行 Wix サイト）
- 東京生まれ。2005年に路上のビートボックスで音楽活動を開始（ロンドン、シドニー、ニューヨーク）。2009年にライブルーピングに出会う。
- 2015年、曹洞宗管長を務めた故・板橋興宗禅師のもとで得度し、2年半修行。2018年に東京で音楽活動を再開。
- 「Heart Sutra Beatbox Remix」が単体900万回以上再生（YouTube 動画 ID `nvIGCMhjkvw`）。YouTube 登録者17.8万人、Instagram フォロワー2.86万人。
- SXSW 公式アーティスト（2023・2024）。SXSW 2023 では NASA の基調講演直前のステージで演奏。2024年 Colours of Ostrava 出演、2026年は TEDx、San Francisco Zen Center、Esalen Institute、韓国・弘大禅院、河回フェスティバル等に出演。
- ワークショップの正式名：**Voice of Zen / Zen in Motion / Zen Music Journey**
- 講演：**What is Zen?**（講演とガイド付き瞑想）。ライブ：**Zen Experience with Handpan**
- 依頼の窓口：bookings@yogetsuakasaka.com
- **事実を推測で書かない。** 分からない日付や数字は、空欄にするか「確認待ち」と書く。

## 8. 未完了・確認待ち
- 写真の差し替え：いまは Wix と EPK から取り込んだもの。Dropbox の元データは未取得。
- A Moment of Presence：録画あり（7日間見逃し・分かち合い前停止）・最少催行3名・参加費2,500円（予定）を反映済み。開催日程と KOMOJU 決済リンクが未確定。
- Handpan & Live Looping Training：内容未確定のため非表示（対象・形式確定後に再掲検討）。Living Zen Retreat は個別相談1枠に簡潔化済み。
- メーリングリスト（Kit）の受け皿コンポーネント（`Newsletter.astro`）は実装済み、実送信先接続は承認待ち。
- 試作 `preview` は `design/preview-archive/` へ退避済み。
- 白い背景用のロゴ、題字（手書き）：未作成
- GitHub、Cloudflare Pages、KOMOJU、フォーム送信、Kit：**すべて未接続（承認待ち）**

## 9. 作業の進め方
- 変更したら `npm run build` が通ることを確認する。
- 見た目を変えたら、スマホ幅（390px）と PC 幅（1440px）で確認する。横スクロールが出ないこと。
- 大きな判断（構成の変更、文章の大幅な書き換え、ロゴの変更）は、`docs/second-opinion.md` のテンプレートで GPT に意見を求めてから決めてもよい。最終判断はオーナーが行う。
- コミットのメッセージには、何をなぜ変えたかを書く。
