package test.java.com.example;


import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.assertEquals;

public class AppTest {

    @Test
    public void testApp() {
        // Assuming App has a method called getGreeting that returns a greeting message
        App app = new App();
        String expected = "Hello, World!";
        String actual = app.getGreeting();
        assertEquals(expected, actual);
    }
}