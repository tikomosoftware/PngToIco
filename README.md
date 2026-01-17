# PNG to ICO Converter

PNG画像ファイルをWindows用のICOファイルに変換するシンプルなPythonツールです。

## 特徴

- 🖼️ PNG画像をマルチサイズのICOファイルに変換
- 📐 複数のアイコンサイズを自動生成（256x256, 128x128, 64x64, 48x48, 32x32, 16x16）
- ✨ LANCZOS補間による高品質なリサイズ
- 🖱️ ドラッグ＆ドロップによる簡単操作（バッチファイル使用時）
- 🔄 RGBA形式への自動変換（透過サポート）

## 動作環境

- **Python**: 3.9以上
- **OS**: Windows（バッチファイル使用時）、その他のOSでもPythonスクリプトは動作可能

## 依存パッケージ

- [Pillow](https://pillow.readthedocs.io/) (PIL) - Python画像処理ライブラリ

## 依存パッケージのインストール

```bash
pip install Pillow
```

## 使用方法

### コマンドラインから実行

```bash
python png_to_ico.py <入力画像のパス>
```

**例:**
```bash
python png_to_ico.py icon.png
```

### ドラッグ＆ドロップで実行（Windows）

1. `run_converter.bat` にPNGファイルをドラッグ＆ドロップ
2. ICOファイルが自動的に生成されます

## 出力

- 入力ファイルと同じディレクトリに、同じ名前で拡張子が `.ico` のファイルが作成されます
- 例: `icon.png` → `icon.ico`

## 生成されるアイコンサイズ

| サイズ | 用途 |
|--------|------|
| 256x256 | Windows Vista以降の大きなアイコン |
| 128x128 | 高解像度ディスプレイ |
| 64x64 | エクスプローラーの中アイコン |
| 48x48 | デスクトップアイコン |
| 32x32 | タスクバー、ウィンドウタイトル |
| 16x16 | 小さなアイコン、メニュー |

## ファイル構成

```
PngToIcoApp/
├── png_to_ico.py      # メインのPythonスクリプト
├── run_converter.bat  # ドラッグ＆ドロップ用バッチファイル
└── README.md          # このファイル
```

## ライセンス

MIT License

---

💡 **ヒント**: 最良の結果を得るには、256x256ピクセル以上の正方形のPNG画像を使用することをお勧めします。
