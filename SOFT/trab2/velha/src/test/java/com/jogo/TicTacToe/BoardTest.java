package com.jogo.TicTacToe;

import org.junit.jupiter.api.*;

public class BoardTest {

    private int[] pattern1 = {0, 0, -1, 0, -1, 1, -1, 1};
    private int[] pattern2 = {-1, 1, -1, 1, 0, 0, -1, 0};
    private int[] pattern3 = {-1, 0, 0, 0, -1, 1, -1, 1};
    private int[] pattern4 = {-1, 1, -1, 1, -1, 0, 0, 0};

    @Test
    void DrawPattern1() {
        Board board = new Board();
        
        board.setPosition(new int[]{0,0}, 2);
        board.setPosition(new int[]{1,0}, 1);
        board.setPosition(new int[]{2,0}, 1);

        board.setPosition(new int[]{0,1}, 1);
        board.setPosition(new int[]{1,1}, 2);
        board.setPosition(new int[]{2,1}, 2);

        board.setPosition(new int[]{2,2}, 1);

        int sumCol1 = board.getPosition(new int[]{0,0}) + board.getPosition(new int[]{1,0}) + board.getPosition(new int[]{2,0});
        int sumCol2 = board.getPosition(new int[]{0,1}) + board.getPosition(new int[]{1,1}) + board.getPosition(new int[]{2,1});
        int sumCol3 = board.getPosition(new int[]{0,2}) + board.getPosition(new int[]{1,2}) + board.getPosition(new int[]{2,2});

        int sumDiag1 = board.getPosition(new int[]{0,2}) + board.getPosition(new int[]{1,1}) + board.getPosition(new int[]{2,0});
        int sumDiag2 = board.getPosition(new int[]{0,0}) + board.getPosition(new int[]{1,1}) + board.getPosition(new int[]{2,2});

        int sumRow1 = board.getPosition(new int[]{0,0}) + board.getPosition(new int[]{0,1}) + board.getPosition(new int[]{0,2});
        int sumRow2 = board.getPosition(new int[]{1,0}) + board.getPosition(new int[]{1,1}) + board.getPosition(new int[]{1,2});
        int sumRow3 = board.getPosition(new int[]{2,0}) + board.getPosition(new int[]{2,1}) + board.getPosition(new int[]{2,2});

        Assertions.assertEquals(pattern1[0], sumRow1);
        Assertions.assertEquals(pattern1[1], sumRow2);
        Assertions.assertEquals(pattern1[2], sumRow3);
        Assertions.assertEquals(pattern1[3], sumDiag1);
        Assertions.assertEquals(pattern1[4], sumCol1);
        Assertions.assertEquals(pattern1[5], sumCol2);
        Assertions.assertEquals(pattern1[6], sumCol3);
        Assertions.assertEquals(pattern1[7], sumDiag2);
        Assertions.assertEquals(false, board.fullBoard());

        int[][] positions = {{0,2}, {1,2}};
        int choose = (int) (Math.random() * 2);

        board.setPosition(positions[choose], 2);
        board.setPosition(positions[1 - choose], 1);

        Assertions.assertEquals(true, board.fullBoard());
        Assertions.assertEquals(0, board.checkLines());
        Assertions.assertEquals(0, board.checkColumns());
        Assertions.assertEquals(0, board.checkDiagonals());

    }

    @Test
    void DrawPattern2() {
        Board board = new Board();
        board.setPosition(new int[]{1,0}, 1);
        board.setPosition(new int[]{2,0}, 2);

        board.setPosition(new int[]{1,1}, 2);
        board.setPosition(new int[]{2,1}, 1);

        board.setPosition(new int[]{0,2}, 1);
        board.setPosition(new int[]{1,2}, 2);
        board.setPosition(new int[]{2,2}, 1);

        int sumCol1 = board.getPosition(new int[]{0,0}) + board.getPosition(new int[]{1,0}) + board.getPosition(new int[]{2,0});
        int sumCol2 = board.getPosition(new int[]{0,1}) + board.getPosition(new int[]{1,1}) + board.getPosition(new int[]{2,1});
        int sumCol3 = board.getPosition(new int[]{0,2}) + board.getPosition(new int[]{1,2}) + board.getPosition(new int[]{2,2});

        int sumDiag1 = board.getPosition(new int[]{0,2}) + board.getPosition(new int[]{1,1}) + board.getPosition(new int[]{2,0});
        int sumDiag2 = board.getPosition(new int[]{0,0}) + board.getPosition(new int[]{1,1}) + board.getPosition(new int[]{2,2});

        int sumRow1 = board.getPosition(new int[]{0,0}) + board.getPosition(new int[]{0,1}) + board.getPosition(new int[]{0,2});
        int sumRow2 = board.getPosition(new int[]{1,0}) + board.getPosition(new int[]{1,1}) + board.getPosition(new int[]{1,2});
        int sumRow3 = board.getPosition(new int[]{2,0}) + board.getPosition(new int[]{2,1}) + board.getPosition(new int[]{2,2});

        Assertions.assertEquals(pattern2[0], sumRow1);
        Assertions.assertEquals(pattern2[1], sumRow2);
        Assertions.assertEquals(pattern2[2], sumRow3);
        Assertions.assertEquals(pattern2[3], sumDiag1);
        Assertions.assertEquals(pattern2[4], sumCol1);
        Assertions.assertEquals(pattern2[5], sumCol2);
        Assertions.assertEquals(pattern2[6], sumCol3);
        Assertions.assertEquals(pattern2[7], sumDiag2);
        Assertions.assertEquals(false, board.fullBoard());


        int[][] positions = {{0,0}, {0,1}};
        int choose = (int) (Math.random() * 2);

        board.setPosition(positions[choose], 2);
        board.setPosition(positions[1 - choose], 1);

        Assertions.assertEquals(true, board.fullBoard());
        Assertions.assertEquals(0, board.checkLines());
        Assertions.assertEquals(0, board.checkColumns());
        Assertions.assertEquals(0, board.checkDiagonals());
    }

    @Test
    void DrawPattern3() {
        Board board = new Board();

        board.setPosition(new int[]{0,0}, 1);
        
        board.setPosition(new int[]{0,1}, 2);
        board.setPosition(new int[]{1,1}, 2);
        board.setPosition(new int[]{2,1}, 1);

        board.setPosition(new int[]{0,2}, 1);
        board.setPosition(new int[]{1,2}, 1);
        board.setPosition(new int[]{2,2}, 2);

        int sumCol1 = board.getPosition(new int[]{0,0}) + board.getPosition(new int[]{1,0}) + board.getPosition(new int[]{2,0});
        int sumCol2 = board.getPosition(new int[]{0,1}) + board.getPosition(new int[]{1,1}) + board.getPosition(new int[]{2,1});
        int sumCol3 = board.getPosition(new int[]{0,2}) + board.getPosition(new int[]{1,2}) + board.getPosition(new int[]{2,2});

        int sumDiag1 = board.getPosition(new int[]{0,2}) + board.getPosition(new int[]{1,1}) + board.getPosition(new int[]{2,0});
        int sumDiag2 = board.getPosition(new int[]{0,0}) + board.getPosition(new int[]{1,1}) + board.getPosition(new int[]{2,2});

        int sumRow1 = board.getPosition(new int[]{0,0}) + board.getPosition(new int[]{0,1}) + board.getPosition(new int[]{0,2});
        int sumRow2 = board.getPosition(new int[]{1,0}) + board.getPosition(new int[]{1,1}) + board.getPosition(new int[]{1,2});
        int sumRow3 = board.getPosition(new int[]{2,0}) + board.getPosition(new int[]{2,1}) + board.getPosition(new int[]{2,2});

        Assertions.assertEquals(pattern3[0], sumRow1);
        Assertions.assertEquals(pattern3[1], sumRow2);
        Assertions.assertEquals(pattern3[2], sumRow3);
        Assertions.assertEquals(pattern3[3], sumDiag1);
        Assertions.assertEquals(pattern3[4], sumCol1);
        Assertions.assertEquals(pattern3[5], sumCol2);
        Assertions.assertEquals(pattern3[6], sumCol3);
        Assertions.assertEquals(pattern3[7], sumDiag2);
        Assertions.assertEquals(false, board.fullBoard());

        int[][] positions = {{1,0}, {2,0}};
        int choose = (int) (Math.random() * 2);

        board.setPosition(positions[choose], 2);
        board.setPosition(positions[1 - choose], 1);

        Assertions.assertEquals(true, board.fullBoard());
        Assertions.assertEquals(0, board.checkLines());
        Assertions.assertEquals(0, board.checkColumns());
        Assertions.assertEquals(0, board.checkDiagonals());
    }

    @Test
    void DrawPattern4() {
        Board board = new Board();

        board.setPosition(new int[]{0,0}, 1);
        board.setPosition(new int[]{1,0}, 2);
        board.setPosition(new int[]{2,0}, 1);
        
        board.setPosition(new int[]{0,1}, 1);
        board.setPosition(new int[]{1,1}, 2);

        board.setPosition(new int[]{0,2}, 2);
        board.setPosition(new int[]{1,2}, 1);

        int sumCol1 = board.getPosition(new int[]{0,0}) + board.getPosition(new int[]{1,0}) + board.getPosition(new int[]{2,0});
        int sumCol2 = board.getPosition(new int[]{0,1}) + board.getPosition(new int[]{1,1}) + board.getPosition(new int[]{2,1});
        int sumCol3 = board.getPosition(new int[]{0,2}) + board.getPosition(new int[]{1,2}) + board.getPosition(new int[]{2,2});

        int sumDiag1 = board.getPosition(new int[]{0,2}) + board.getPosition(new int[]{1,1}) + board.getPosition(new int[]{2,0});
        int sumDiag2 = board.getPosition(new int[]{0,0}) + board.getPosition(new int[]{1,1}) + board.getPosition(new int[]{2,2});

        int sumRow1 = board.getPosition(new int[]{0,0}) + board.getPosition(new int[]{0,1}) + board.getPosition(new int[]{0,2});
        int sumRow2 = board.getPosition(new int[]{1,0}) + board.getPosition(new int[]{1,1}) + board.getPosition(new int[]{1,2});
        int sumRow3 = board.getPosition(new int[]{2,0}) + board.getPosition(new int[]{2,1}) + board.getPosition(new int[]{2,2});

        Assertions.assertEquals(pattern4[0], sumRow1);
        Assertions.assertEquals(pattern4[1], sumRow2);
        Assertions.assertEquals(pattern4[2], sumRow3);
        Assertions.assertEquals(pattern4[3], sumDiag1);
        Assertions.assertEquals(pattern4[4], sumCol1);
        Assertions.assertEquals(pattern4[5], sumCol2);
        Assertions.assertEquals(pattern4[6], sumCol3);
        Assertions.assertEquals(pattern4[7], sumDiag2);
        Assertions.assertEquals(false, board.fullBoard());

        int[][] positions = {{2,1}, {2,2}};
        int choose = (int) (Math.random() * 2);

        board.setPosition(positions[choose], 2);
        board.setPosition(positions[1 - choose], 1);

        Assertions.assertEquals(true, board.fullBoard());
        Assertions.assertEquals(0, board.checkLines());
        Assertions.assertEquals(0, board.checkColumns());
        Assertions.assertEquals(0, board.checkDiagonals());
    }
}
