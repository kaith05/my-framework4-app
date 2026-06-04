from typing import List

class SudokuBoard:
    """数独の盤面データを保持・管理するドメインクラス"""
    
    def __init__(self, matrix: List[List[int]]) -> None:
        if len(matrix) != 9 or any(len(row) != 9 for row in matrix):
            raise ValueError("数独の盤面は9x9の二次元配列である必要があります。")
        
        # 内部データをカプセル化（外部から直接バグを生む書き換えをさせない）
        self._matrix = [row[:] for row in matrix]

    def get_value(self, row: int, col: int) -> int:
        """指定したマスの値を取得"""
        return self._matrix[row][col]

    def set_value(self, row: int, col: int, value: int) -> None:
        """指定したマスに値を設定（0は空欄）"""
        if not (0 <= value <= 9):
            raise ValueError("設定できる値は0〜9（0は空欄）のみです。")
        self._matrix[row][col] = value

    def is_empty(self, row: int, col: int) -> bool:
        """指定したマスが空欄（0）かどうかを判定"""
        return self._matrix[row][col] == 0

    def print_board(self) -> str:
        """現在の盤面を綺麗に整形した文字列として出力"""
        lines = []
        for i, row in enumerate(self._matrix):
            if i % 3 == 0 and i != 0:
                lines.append("-" * 21)
            
            row_str = []
            for j, val in enumerate(row):
                if j % 3 == 0 and j != 0:
                    row_str.append("|")
                row_str.append(str(val) if val != 0 else ".")
            lines.append(" ".join(row_str))
        return "\n".join(lines)