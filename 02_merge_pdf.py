import os
import glob
from PyPDF2 import PdfMerger

# ==============================================================================
# PDF結合スクリプト
# 
# 【概要】
# 複数のPDFファイルを1つのPDFファイルにまとめます。
# 複数の資料を1つのレポートとして提出したい場合などに便利です。
#
# 【事前準備】
# 1. コマンドプロンプトまたはPowerShellを開きます。
# 2. 以下のコマンドを実行して、必要なツールをインストールします。
#    pip install PyPDF2
#
# 【使い方】
# 1. 結合したいPDFファイルを「input_pdf」フォルダに入れます。
#    ※ファイル名の五十音順・アルファベット順に結合されます。（例：01_表紙.pdf, 02_本文.pdf）
# 2. このスクリプトを実行します。
# 3. 「output_pdf」フォルダに「結合結果.pdf」が作成されます。
# ==============================================================================

def main():
    # 読み込むファイルが入っているフォルダの名前
    input_folder = "input_pdf"
    # 結果を保存するフォルダの名前
    output_folder = "output_pdf"
    
    # フォルダが存在しない場合は自動的に作成します
    os.makedirs(input_folder, exist_ok=True)
    os.makedirs(output_folder, exist_ok=True)
    
    # input_folderの中にあるPDFファイルを探します
    pdf_files = glob.glob(os.path.join(input_folder, "*.pdf"))
    
    # ファイル名順に並べ替えます（名前順に結合されるようにするため）
    pdf_files.sort()
    
    if len(pdf_files) == 0:
        print(f"【お知らせ】'{input_folder}'フォルダ内にPDFファイルが見つかりません。")
        print(f"結合したいファイルを'{input_folder}'フォルダに入れてから、再度実行してください。")
        return
        
    print(f"合計 {len(pdf_files)} 個のPDFファイルが見つかりました。結合を開始します...")
    
    # PDFを結合するための専用のツール（機能）を準備します
    merger = PdfMerger()
    
    # 見つかったファイルを1つずつ順番に処理します
    for file in pdf_files:
        print(f"追加中: {os.path.basename(file)}")
        try:
            # 結合ツールにPDFファイルを追加します
            merger.append(file)
        except Exception as e:
            print(f"【エラー】ファイル '{file}' の追加中に問題が発生しました。理由: {e}")
            
    # 保存先のファイル名を設定します
    output_file = os.path.join(output_folder, "結合結果.pdf")
    
    try:
        # 追加された全てのPDFを1つのファイルとして書き出します
        merger.write(output_file)
        print("=========================================")
        print(f"【完了】すべてのPDFの結合が完了しました！")
        print(f"結果は '{output_file}' に保存されています。")
        print("=========================================")
    except Exception as e:
        print(f"【エラー】ファイルの保存中に問題が発生しました。理由: {e}")
    finally:
        # 最後に必ず結合ツールを終了してメモリを解放します
        merger.close()

# このプログラムが直接実行された時だけ、main関数を動かします
if __name__ == "__main__":
    main()
