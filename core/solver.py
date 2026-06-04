from core.board import SudokuBoard

class SudokuSolver:
    """数独をバックトラッキングアルゴリズムで解くロジッククラス"""

    def solve(self, board: SudokuBoard) -> bool:
        """盤面を解析し、再帰的に解を導き出す。解けたらTrueを返す。"""
        # 1. 空いているマスを探す
        empty_pos = self._find_empty(board)
        if not empty_pos:
            return True  # 全部のマスが埋まったらクリア
        
        row, col = empty_pos

        # 2. 1〜9の数字を順番に試す
        for num in range(1, 10):
            if self._is_valid(board, row, col, num):
                # 置けそうなら、仮に置いてみる
                board.set_value(row, col, num)

                # その状態で次のマスへ進む（再帰）
                if self.solve(board):
                    return True

                # 先で詰まったら、0に戻して（バックトラック）次の数字を試す
                board.set_value(row, col, 0)

        return False  # どの数字を入れても解けない場合、手前の処理に戻る

    def _find_empty(self, board: SudokuBoard) -> tuple[int, int] | None:
        """空欄（0）の座標(row, col)を返す"""
        for r in range(9):
            for c in range(9):
                if board.is_empty(r, c):
                    return r, c
        return None

    def _is_valid(self, board: SudokuBoard, row: int, col: int, num: int) -> bool:
        """指定した数字をそこに置いてもルール違反にならないかチェック"""
        # 行チェック
        for c in range(9):
            if board.get_value(row, c) == num:
                return False

        # 列チェック
        for r in range(9):
            if board.get_value(r, col) == num:
                return False

        # 3x3のブロックチェック
        box_row = (row // 3) * 3
        box_col = (col // 3) * 3
        for r in range(box_row, box_row + 3):
            for c in range(box_col, box_col + 3):
                if board.get_value(r, c) == num:
                    return False

        return True