# あいとわ marriage concierge — 男性向け婚活リール

Instagram Reels向け縦型動画「女性はここ見てます — 結婚相手として見られる男性のポイント5選」の制作プロジェクトです。

## 完成動画

- `outputs/aitowa_mens_marriage_reel.mp4`
- 1080 × 1920（9:16）
- 29秒 / 30fps
- H.264 + AAC
- 日本語ナレーション・BGM付き

## プロジェクト構成

```text
src/                 Remotion + React実装
public/              人物素材
outputs/             完成MP4
render_video.py      Pillow + FFmpegによる動画レンダラー
make_audio.py        日本語ナレーション・BGM生成と音声合成
PROJECT.md           企画・ブランド・制作仕様
AGENTS.md            AIエージェント向け作業ルール
```

## セットアップ

### JavaScript / Remotion

```bash
pnpm install
pnpm run render
```

### 実際の完成版を再生成（macOS）

macOSの日本語音声 `Kyoko` と、`imageio-ffmpeg` を使用します。

```bash
python3 -m pip install imageio-ffmpeg Pillow
python3 render_video.py
python3 make_audio.py
```

完成ファイルは `outputs/aitowa_mens_marriage_reel.mp4` に生成されます。

## 別端末・AIから利用する方法

1. GitHubからcloneまたはZIPダウンロード
2. `README.md` と `PROJECT.md` で全体仕様を確認
3. AIコーディングツールにはリポジトリ全体を開かせる
4. AIエージェントは `AGENTS.md` のルールに従って編集
5. 変更後はMP4を再生成し、代表フレームと音声を確認してからpush

## 注意

- 人物素材はこの動画用に生成された合成人物です。実在人物の写真ではありません。
- Gmail、GitHub認証情報、APIキーなどの秘密情報はリポジトリに保存しないでください。
- 公開リポジトリにする場合、ソース・素材・完成動画は誰でも閲覧可能になります。

