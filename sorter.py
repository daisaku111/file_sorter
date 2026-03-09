import os
import shutil

def main():
    print("=== 自動ファイル仕分けツールを起動します ===")
    
    # 今いるフォルダの中身を1つずつチェックする
    for filename in os.listdir('.'):
        # フォルダ自身や、このプログラム自体(sorter.py)は無視する
        if os.path.isdir(filename) or filename == 'sorter.py':
            continue

        # ファイル名と拡張子（.txtなど）に分ける
        name, ext = os.path.splitext(filename)
        
        # 拡張子がないファイルは無視
        if not ext:
            continue

        # 拡張子の「.」を外してフォルダ名にする（例：.txt → txt）
        folder_name = ext[1:]

        # フォルダがなければ新しく作る
        if not os.path.exists(folder_name):
            os.makedirs(folder_name)

        # ファイルをそのフォルダの中に移動（お片付け）する
        shutil.move(filename, os.path.join(folder_name, filename))
        print(f"✨ [{filename}] を [{folder_name}] フォルダに移動しました！")

    print("=== 仕分けがすべて完了しました！ ===")

if __name__ == "__main__":
    main()