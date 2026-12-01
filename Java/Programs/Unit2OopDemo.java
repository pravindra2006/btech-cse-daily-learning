import java.util.StringTokenizer;

/**
 * Unit 2 Demo: Initialization order, this/super chaining, Polymorphism,
 * Role-based Interfaces, Composition vs Aggregation, Inner Classes,
 * StringBuffer, and StringTokenizer.
 */
public class Unit2OopDemo {

    // Role-based interface
    interface Payable {
        double computePayout();
    }

    // Base class (Abstract generalization)
    static abstract class Person {
        private final String name;

        static {
            System.out.println("[Static Block] Person class initialized");
        }

        {
            System.out.println("[Instance Block] Person initializer running");
        }

        Person(String name) {
            this.name = name;
        }

        public String getName() {
            return name;
        }

        public abstract String role();
    }

    // Subclass demonstrating constructor chaining, overriding, and role interface
    static class TeachingAssistant extends Person implements Payable {
        private int hours;
        private double hourlyRate;

        // Intra-class constructor chaining with this(...)
        TeachingAssistant(String name) {
            this(name, 10, 250.0);
        }

        TeachingAssistant(String name, int hours, double hourlyRate) {
            super(name);
            this.hours = hours;
            this.hourlyRate = hourlyRate;
        }

        // Method chaining (fluent setter)
        TeachingAssistant addHours(int extra) {
            this.hours += extra;
            return this;
        }

        @Override
        public String role() {
            return "Teaching Assistant";
        }

        @Override
        public double computePayout() {
            return hours * hourlyRate;
        }
    }

    // Composition: Engine lifecycle is owned by Car
    static class Engine {
        private final String type;
        Engine(String type) { this.type = type; }
        String getType() { return type; }
    }

    static class Car {
        private final Engine engine; // Composition
        Car(String engineType) {
            this.engine = new Engine(engineType);
        }
        String spec() { return "Car with " + engine.getType(); }
    }

    // Argument passing demo
    static void tryMutateAndReassign(int primitive, StringBuffer buffer) {
        primitive = 999;            // Does NOT affect caller
        buffer.append(" + Mutated"); // Mutates shared Heap object
        buffer = new StringBuffer("Reassigned"); // Does NOT rebind caller ref
    }

    public static void main(String[] args) {
        System.out.println("=== Unit 2: Java OOP Demo ===");

        // 1. Runtime polymorphism & fluent method chaining
        TeachingAssistant ta = new TeachingAssistant("Riya").addHours(5);
        Person p = ta; // Upcasting (Is-A)
        System.out.println(p.getName() + " | Role: " + p.role() + " | Payout: " + ta.computePayout());

        // 2. Argument passing & StringBuffer
        int num = 10;
        StringBuffer sb = new StringBuffer("CoreJava");
        tryMutateAndReassign(num, sb);
        System.out.println("Primitive after call: " + num + " | StringBuffer: " + sb);

        // 3. Composition
        Car car = new Car("Hybrid V6");
        System.out.println(car.spec());

        // 4. Anonymous Inner Class
        Payable bonus = new Payable() {
            @Override
            public double computePayout() {
                return 1500.0;
            }
        };
        System.out.println("Anonymous Inner Class Bonus: " + bonus.computePayout());

        // 5. StringTokenizer
        StringTokenizer st = new StringTokenizer("Class,Object,Polymorphism,Interface", ",");
        System.out.print("Tokens (" + st.countTokens() + "): ");
        while (st.hasMoreTokens()) {
            System.out.print(st.nextToken() + (st.hasMoreTokens() ? " | " : "\n"));
        }
    }
}
