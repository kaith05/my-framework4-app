import os
from datetime import datetime
from core.board import SudokuBoard
from core.solver import SudokuSolver

def main():
    # テスト用の数独問題（0が空欄）
    problem = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ]

    board = SudokuBoard(problem)
    solver = SudokuSolver()

    log_content = []
    log_content.append(f"=== Sudoku Execution: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ===")
    log_content.append("[初期盤面]")
    log_content.append(board.print_board())
    log_content.append("\n... AIが思考中 ...\n")

    # アルゴリズムを実行して解く
    if solver.solve(board):
        log_content.append("[解答完了！]")
        log_content.append(board.print_board())
    else:
        log_content.append("[エラー] この問題は解けませんでした。")
        
    log_content.append("\n" + "="*40 + "\n")

    # 結果をテキストファイルに追記
    result_str = "\n".join(log_content)
    with open('cron_test.txt', 'a', encoding='utf-8') as f:
        f.write(result_str)

if __name__ == "__main__":
    main()