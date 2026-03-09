import os
import shutil

def main():
    print("=== 自動ファイル仕分けツール（安全コピー版）を起動します ===")
    
    # 新しくまとめる親フォルダの名前
    base_folder = "整理済み"
    
    # 「整理済み」フォルダがなければ作る
    if not os.path.exists(base_folder):
        os.makedirs(base_folder)

    # 今いるフォルダの中身を1つずつチェックする
    for filename in os.listdir('.'):
        # フォルダ自身、プログラム自体、または「整理済み」フォルダは無視する
        if os.path.isdir(filename) or filename == 'sorter.py' or filename == base_folder:
            continue

        name, ext = os.path.splitext(filename)
        
        if not ext:
            continue

        # 整理済みフォルダの中に、拡張子のフォルダを作る（例：整理済み/txt）
        folder_name = os.path.join(base_folder, ext[1:])

        if not os.path.exists(folder_name):
            os.makedirs(folder_name)

        # ★ここが進化ポイント！
        # move（移動）ではなく、copy2（コピー：作成日時などのデータもそのまま保持）を使う
        target_path = os.path.join(folder_name, filename)
        shutil.copy2(filename, target_path)
        
        print(f"✨ [{filename}] を [{base_folder}/{ext[1:]}] にコピーしました！")

    print("=== 仕分けがすべて完了しました！元のファイルはそのまま残っています ===")

if __name__ == "__main__":
    main()