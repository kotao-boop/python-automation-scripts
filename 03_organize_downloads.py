import os
import shutil

# ==============================================================================
# ダウンロードフォルダ整理スクリプト
# 
# 【概要】
# ごちゃごちゃになりがちなフォルダ内のファイルを、拡張子（ファイルの種類）ごとに
# 自動でフォルダ分けして整理します。
# 例：画像は「画像」、エクセルは「Excelファイル」など。
#
# 【事前準備】
# 追加のインストールは不要です（Pythonに最初から入っている機能のみを使用します）。
#
# 【使い方】
# 1. 整理したい対象のフォルダパス（場所）を、下のコードの `target_folder` に設定します。
# 2. このスクリプトを実行します。
# ==============================================================================

def main():
    # 整理したいフォルダの場所を指定します（初期値はスクリプトと同じ場所にある 'target_dir' としています）
    # ※特定のフォルダ（例：デスクトップ）を整理したい場合はここを変更してください
    target_folder = "target_dir"
    
    # テスト用にフォルダがなければ作成します
    os.makedirs(target_folder, exist_ok=True)
    
    # どの種類のファイルを、どの名前のフォルダにまとめるかを定義する辞書（ルールブック）です
    extensions_map = {
        "画像": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
        "PDF文書": [".pdf"],
        "Excelファイル": [".xlsx", ".xls", ".csv"],
        "Wordファイル": [".docx", ".doc"],
        "PowerPoint資料": [".pptx", ".ppt"],
        "テキスト": [".txt", ".md", ".log"],
        "圧縮ファイル": [".zip", ".rar", ".7z", ".tar", ".gz"],
        "プログラム": [".py", ".html", ".css", ".js", ".json"],
    }
    
    # フォルダ内のすべてのファイルを確認します
    if not os.path.exists(target_folder):
        print(f"【エラー】指定されたフォルダ '{target_folder}' が見つかりません。")
        return

    # フォルダの中身（ファイルとフォルダの一覧）を取得します
    items = os.listdir(target_folder)
    
    # もしフォルダが空だったら、メッセージを出して終了します
    if len(items) == 0:
        print(f"【お知らせ】'{target_folder}'フォルダ内には何もありません。整理するファイルがありません。")
        return
        
    print(f"'{target_folder}' フォルダ内の整理を開始します...")
    
    moved_count = 0
    
    # フォルダ内のアイテムを1つずつ確認します
    for item in items:
        # アイテムの完全な場所（パス）を作成します
        item_path = os.path.join(target_folder, item)
        
        # もしアイテムが「フォルダ」だった場合は、整理の対象外なのでスキップします
        if os.path.isdir(item_path):
            continue
            
        # ファイル名と拡張子（最後の「.txt」などの部分）を分割します
        _, extension = os.path.splitext(item)
        # 拡張子を小文字に統一します（.JPG と .jpg を同じとみなすため）
        extension = extension.lower()
        
        # どのカテゴリに当てはまるかを探します
        target_category = "その他" # デフォルトは「その他」
        
        # ルールブック（extensions_map）を確認します
        for category, exts in extensions_map.items():
            if extension in exts:
                target_category = category
                break # 見つかったら探すのをやめます
                
        # 移動先のフォルダの場所を作成します
        destination_folder = os.path.join(target_folder, target_category)
        
        # 移動先のフォルダがまだ無い場合は作成します
        os.makedirs(destination_folder, exist_ok=True)
        
        # 移動先でのファイルの場所を作成します
        destination_path = os.path.join(destination_folder, item)
        
        try:
            # ファイルを新しいフォルダに移動（お引越し）させます
            shutil.move(item_path, destination_path)
            print(f"移動完了: {item} -> 【{target_category}】フォルダ")
            moved_count += 1
        except Exception as e:
            print(f"【エラー】ファイル '{item}' の移動中に問題が発生しました。ファイルが開いたままかもしれません。理由: {e}")
            
    print("=========================================")
    print(f"【完了】ファイルの整理が完了しました！（合計 {moved_count} 個のファイルを移動しました）")
    print("=========================================")

# このプログラムが直接実行された時だけ、main関数を動かします
if __name__ == "__main__":
    main()
