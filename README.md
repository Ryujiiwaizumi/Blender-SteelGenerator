# SteelGenerator for Blender · 0.9.0 beta

**[インストール用ZIPをダウンロード / Download ZIP](https://github.com/Ryujiiwaizumi/Blender-SteelGenerator/raw/refs/heads/main/Blender-SteelGenerator-v0.9.0-beta.zip)**

SHA-256: `b618fec2c79b5e7fd769dae5f49f9b51a9cf2e2b897680dbb75d3e7220af0172`

Godot版と同じ12種類・344断面を使用する独立したBlenderアドオン。Blender 4.3.2のバックグラウンド実行で全断面の閉合と面の向き、6仕上げでの生成を確認。5.2と画面操作は未検証。

1. 編集 → プリファレンス → アドオン → 右上メニューからディスクからインストールを選び、このZIPを選択して有効化します。
2. オブジェクトモードで3Dビューにマウスを置き、Nキー → Steel を開きます。
3. 種類、断面、長さ、仕上げ、本数、間隔を指定します。鋼板では幅も指定します。
4. 「鋼材を生成」で3Dカーソルから+Y方向へ伸びる鋼材を作り、+X方向に等間隔で配置します。同時生成した部材はメッシュを共有します。変更は元に戻して再生成してください。
5. マテリアルプレビューで確認します。6種類の基本仕上げを搭載。Godot版の経年表現は含みません。

寸法・質量は可視化用の参考値です。設計・積算・発注・安全確認には使用しないでください。MITは自作コードのみ。データの扱いはNOTICE.md参照。

## Quick start
Install the ZIP from disk, enable SteelGenerator and open the Steel tab in the 3D View sidebar in Object Mode. Choose a profile and dimensions in mm. Members extend along +Y from the 3D cursor and repeat along +X. Visualization only. Reference data excluded from MIT.
