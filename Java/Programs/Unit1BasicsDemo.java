/**
 * Unit 1 Demo: Data Types, Type Casting, Type Promotion, Operators,
 * String/Wrapper basics, and JVM/ClassLoader inspection.
 */
public class Unit1BasicsDemo {

    // Constant naming convention: UPPER_SNAKE_CASE
    public static final double PI_APPROX = 3.14159;

    public static void main(String[] args) {
        System.out.println("=== Unit 1: Java Basics & JVM Demo ===");

        // 1. Widening (Implicit) & Narrowing (Explicit) Casting
        int wholeNumber = 42;
        double widened = wholeNumber;          // int -> double (implicit)
        int narrowed = (int) PI_APPROX;        // double -> int (explicit truncation)
        System.out.println("Widened: " + widened + ", Narrowed: " + narrowed);

        // 2. Type promotion in expressions
        byte a = 40, b = 50;
        byte productMod = (byte) (a * 2);      // a * 2 promotes to int; cast back to byte
        System.out.println("Byte promotion & cast (40 * 2): " + productMod);
        System.out.println("a + b promoted to int: " + (a + b));

        // 3. Operators: Shift (signed >> vs unsigned >>>) & Ternary
        int neg = -8;
        System.out.println("-8 >> 1 (signed): " + (neg >> 1));
        System.out.println("-8 >>> 1 (unsigned): " + (neg >>> 1));
        String parity = (wholeNumber % 2 == 0) ? "Even" : "Odd";
        System.out.println("42 is: " + parity);

        // 4. ClassLoader hierarchy inspection
        ClassLoader appLoader = Unit1BasicsDemo.class.getClassLoader();
        System.out.println("App ClassLoader: " + appLoader);
        System.out.println("Platform ClassLoader: " + appLoader.getParent());
        System.out.println("Bootstrap ClassLoader (for String): " + String.class.getClassLoader());
    }
}
