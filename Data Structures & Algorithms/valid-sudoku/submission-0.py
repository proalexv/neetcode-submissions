class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:


        # Loop thorugh each row, then each index of said row, grabing each number, adding it to set, if the num is already in the set then we have a duplicate and we return false          
        # for each row
        
        for row in range(len(board)):
            # each char in row, check if there are any duplicates, returning false if so
            seen_set = set()
            for column in range(len(board[row])):
                if board[row][column] != ".":
                    if board[row][column] in seen_set: 
                        return False 
                    else: 
                        seen_set.add(board[row][column])
        
        for column_index in range(9):
            seen_set = set()
            
            for row_index in range(9):
                if board[row_index][column_index] != ".":
                    if board[row_index][column_index] in seen_set: 
                        return False 
                    else: 
                        seen_set.add(board[row_index][column_index])

        for row in range(0,9,3): 
            for column in range(0,9,3):
                
                seen_set = set()
               
                for row_offset in range(3):
                    for column_offset in range(3):
                        if board[row + row_offset][column + column_offset] != ".":
                            if board[row + row_offset][column + column_offset] in seen_set: 
                                return False 
                            else: 
                                seen_set.add(board[row + row_offset][column + column_offset])
        
        return True






        # Similar process for columns, where we check for no repeated number
        