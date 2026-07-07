import os
import glob
import pandas as pd

# ==============================================================================
# Excel結合スクリプト
# 
# 【概要】
# 同じフォルダ内にある複数のExcelファイルを読み込み、1つのExcelファイルに結合します。
# 毎月の売上データや、複数人から集めたアンケート結果などを1つにまとめる際に便利です。
#
# 【事前準備】
# 1. コマンドプロンプトまたはPowerShellを開きます。
# 2. 以下のコマンドを実行して、必要なツールをインストールします。
#    pip install pandas openpyxl
#
# 【使い方】
# 1. 結合したいExcelファイル（.xlsx）を「input_excel」フォルダに入れます。
# 2. このスクリプトを実行します。
# 3. 「output_excel」フォルダに「結合結果.xlsx」が作成されます。
# ==============================================================================

def main():
    # 読み込むファイルが入っているフォルダの名前
    input_folder = "input_excel"
    # 結果を保存するフォルダの名前
    output_folder = "output_excel"
    
    # フォルダが存在しない場合は自動的に作成します
    os.makedirs(input_folder, exist_ok=True)
    os.makedirs(output_folder, exist_ok=True)
    
    # input_folderの中にあるExcelファイルを探します
    excel_files = glob.glob(os.path.join(input_folder, "*.xlsx"))
    
    if len(excel_files) == 0:
        print(f"【お知らせ】'{input_folder}'フォルダ内にExcelファイルが見つかりません。")
        print(f"結合したいファイルを'{input_folder}'フォルダに入れてから、再度実行してください。")
        return
        
    print(f"合計 {len(excel_files)} 個のExcelファイルが見つかりました。結合を開始します...")
    
    # 全てのデータを一時的に保存するための空のリスト（箱）を用意します
    all_data = []
    
    # 見つかったファイルを1つずつ順番に処理します
    for file in excel_files:
        print(f"読み込み中: {os.path.basename(file)}")
        try:
            # Excelファイルを読み込みます
            df = pd.read_excel(file)
            # どのファイルから来たデータか分かるように、ファイル名の列を追加します
            df['元のファイル名'] = os.path.basename(file)
            # 読み込んだデータをリスト（箱）に追加します
            all_data.append(df)
        except Exception as e:
            print(f"【エラー】ファイル '{file}' の読み込み中に問題が発生しました。理由: {e}")
            
    # もし無事にデータを読み込めていたら、1つに合体させます
    if len(all_data) > 0:
        # リストに集めた全データを縦に連結します
        merged_data = pd.concat(all_data, ignore_index=True)
        
        # 保存先のファイル名を設定します
        output_file = os.path.join(output_folder, "結合結果.xlsx")
        
        try:
            # 合体したデータを新しいExcelファイルとして保存します
            merged_data.to_excel(output_file, index=False)
            print("=========================================")
            print(f"【完了】すべてのデータの結合が完了しました！")
            print(f"結果は '{output_file}' に保存されています。")
            print("=========================================")
        except Exception as e:
            print(f"【エラー】ファイルの保存中に問題が発生しました。ファイルが開いたままになっていないか確認してください。理由: {e}")

# このプログラムが直接実行された時だけ、main関数を動かします
if __name__ == "__main__":
    main()
