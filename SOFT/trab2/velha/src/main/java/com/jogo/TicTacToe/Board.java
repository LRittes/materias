package com.jogo.TicTacToe;
/*
 * To change this license header, choose License Headers in Project Properties.
 * To change this template file, choose Tools | Templates
 * and open the template in the editor.
 */

/**
 *
 * @author Administrador
 */
 public class Board {
    public int[][] Board = new int[3][3];

    int[] pattern1 = {0, 0, -1, 0, -1, 1, -1, 1};
    int[] pattern2 = {-1, 1, -1, 1, 0, 0, -1, 0};
    int[] pattern3 = {-1, 0, 0, 0, -1, 1, -1, 1};
    int[] pattern4 = {-1, 1, -1, 1, -1, 0, 0, 0};

    int[][] patterns = {pattern1, pattern2, pattern3, pattern4};
    
    public Board(){
        clearBoard();
    }
    
    public void clearBoard(){
        for(int line=0 ; line<3 ; line++)
            for(int column=0 ; column<3 ; column++)
                Board[line][column]=0;
    }
    
    public void showBoard(){
        System.out.println();
        for(int line=0 ; line<3 ; line++){
        
            for(int column=0 ; column<3 ; column++){
                
                if(Board[line][column]==-1){
                    System.out.print("X");
                }
                if(Board[line][column]==1){
                    System.out.print("O");
                }
                if(Board[line][column]==0){
                    System.out.print(" ");
                }
                
                if(column==0 || column==1)
                    System.out.print("|");
            }
            System.out.println();
        }
                
    }

    public int getPosition(int[] attempt){
        return Board[attempt[0]][attempt[1]];
    }
    
    public void setPosition(int[] attempt, int player){
        if(player == 1)
            Board[attempt[0]][attempt[1]] = -1;
        else
            Board[attempt[0]][attempt[1]] = 1;
    }

    public int checkLines(){
        for(int line=0 ; line<3 ; line++){

            if( (Board[line][0] + Board[line][1] + Board[line][2]) == -3)
                return -1;
            if( (Board[line][0] + Board[line][1] + Board[line][2]) == 3)
                return 1;
        }
        
        return 0;
                
    }
    
    public int checkColumns(){
        for(int column=0 ; column<3 ; column++){

            if( (Board[0][column] + Board[1][column] + Board[2][column]) == -3)
                return -1;
            if( (Board[0][column] + Board[1][column] + Board[2][column]) == 3)
                return 1;
        }
        
        return 0;
                
    }
    
    public int checkDiagonals(){
        if( (Board[0][0] + Board[1][1] + Board[2][2]) == -3)
            return -1;
        if( (Board[0][0] + Board[1][1] + Board[2][2]) == 3)
            return 1;
        if( (Board[0][2] + Board[1][1] + Board[2][0]) == -3)
            return -1;
        if( (Board[0][2] + Board[1][1] + Board[2][0]) == 3)
            return 1;
        
        return 0;
    }

    public void fillBoardToDraw(int pattern){
        if(pattern == 1){
            this.setPosition(new int[]{0,0}, 2);
            this.setPosition(new int[]{1,0}, 1);
            this.setPosition(new int[]{2,0}, 1);

            this.setPosition(new int[]{0,1}, 1);
            this.setPosition(new int[]{1,1}, 2);
            this.setPosition(new int[]{2,1}, 2);

            this.setPosition(new int[]{2,2}, 1);
        }
        else if(pattern == 2){
            this.setPosition(new int[]{1,0}, 1);
            this.setPosition(new int[]{2,0}, 2);

            this.setPosition(new int[]{1,1}, 2);
            this.setPosition(new int[]{2,1}, 1);

            this.setPosition(new int[]{0,2}, 1);
            this.setPosition(new int[]{1,2}, 2);
            this.setPosition(new int[]{2,2}, 1);
        }
        else if(pattern == 3){
            this.setPosition(new int[]{0,0}, 1);
            
            this.setPosition(new int[]{0,1}, 2);
            this.setPosition(new int[]{1,1}, 2);
            this.setPosition(new int[]{2,1}, 1);

            this.setPosition(new int[]{0,2}, 1);
            this.setPosition(new int[]{1,2}, 1);
            this.setPosition(new int[]{2,2}, 2);
        }
        else if(pattern == 4){
            this.setPosition(new int[]{0,0}, 1);
            this.setPosition(new int[]{1,0}, 2);
            this.setPosition(new int[]{2,0}, 1);
            
            this.setPosition(new int[]{0,1}, 1);
            this.setPosition(new int[]{1,1}, 2);

            this.setPosition(new int[]{0,2}, 2);
            this.setPosition(new int[]{1,2}, 1);
        }
    }

    public boolean checkDrawPatterns(){
        int[] sums = new int[8];
        for (int i = 0; i < 3; i++) {
            sums[0] += Board[0][i]; // row 1
            sums[1] += Board[1][i]; // row 2
            sums[2] += Board[2][i]; // row 3
            sums[3] += Board[i][2 - i]; // diag 1
            sums[4] += Board[i][0]; // col 1
            sums[5] += Board[i][1]; // col 2
            sums[6] += Board[i][2]; // col 3
            sums[7] += Board[i][i]; // diag 2
        }

        for (int i = 0; i < 4; i++) {
            boolean match = true;
            for (int j = 0; j < 8; j++) {
                if (sums[j] != patterns[i][j]) {
                    match = false;
                    break;
                }
            }
            if (match) return true;
        }
        return false;
    }
    
    public boolean fullBoard(){
        for(int line=0 ; line<3 ; line++)
            for(int column=0 ; column<3 ; column++)
                if( Board[line][column]==0 )
                    return false;
        return true;
    }
}