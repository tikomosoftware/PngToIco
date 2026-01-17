"""
PNG to ICO 変換スクリプト

このスクリプトは、PNG画像ファイルをWindows用のICOファイルに変換します。
複数のサイズ（256x256, 128x128, 64x64, 48x48, 32x32, 16x16）を含む
マルチサイズのICOファイルを生成し、高品質なアイコンを作成します。

使用方法:
    python png_to_ico.py <入力画像のパス>

例:
    python png_to_ico.py icon.png

出力:
    入力ファイルと同じディレクトリに、同じ名前で拡張子が.icoのファイルが作成されます。
    例: icon.png → icon.ico
"""

import sys
import os
from PIL import Image

def create_ico(input_path):
    if not os.path.exists(input_path):
        print(f"エラー: ファイルが見つかりません - {input_path}")
        return

    try:
        img = Image.open(input_path)
        
        # RGBAであることを確認
        if img.mode != 'RGBA':
            img = img.convert('RGBA')

        # Windowsアイコンの対象サイズ
        icon_sizes = [(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)]
        
        images = []
        for size in icon_sizes:
            # 高品質な縮小のためにLANCZOSを使用
            resized_img = img.resize(size, resample=Image.Resampling.LANCZOS)
            images.append(resized_img)

        # 出力ファイル名
        base_name = os.path.splitext(input_path)[0]
        output_path = f"{base_name}.ico"

        # ICOを保存
        # append_imagesは残りの画像を受け取る
        # 最初の画像が保存され、他の画像が追加される
        images[0].save(
            output_path, 
            format='ICO', 
            sizes=[img.size for img in images],
            append_images=images[1:]
        )
        
        print(f"ICOファイルを作成しました: {output_path}")
        print(f"含まれるサイズ: {icon_sizes}")

    except Exception as e:
        print(f"エラーが発生しました: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("使用法: python png_to_ico.py <入力画像のパス>")
        # テスト/デモ目的で、引数が指定されていない場合はデフォルトファイルを探すことができる
        # ただし、標準的な使用方法は引数を指定する
    else:
        input_file = sys.argv[1]
        create_ico(input_file)
