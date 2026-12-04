import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.DataInputStream;
import java.io.DataOutputStream;
import java.io.IOException;
import java.io.RandomAccessFile;
import java.lang.reflect.Constructor;
import java.lang.reflect.Method;
import java.lang.reflect.Modifier;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.HashSet;
import java.util.List;
import java.util.ListIterator;
import java.util.Map;
import java.util.Objects;
import java.util.Properties;
import java.util.Set;
import java.util.TreeMap;

/**
 * Unit 4 Demo: Collections (List, Set, Map, Iterator/ListIterator, Comparable,
 * Comparator, equals/hashCode, Properties), I/O (DataInput/OutputStream,
 * RandomAccessFile), Reflection (custom javap, Constructor.newInstance, calling
 * private method), and Java 9 features (List.of, Map.of, ProcessHandle).
 */
public class Unit4CollectionsIoReflectionDemo {

    static class Student implements Comparable<Student> {
        private final int roll;
        private final String name;
        private final double cgpa;

        Student(int roll, String name, double cgpa) {
            this.roll = roll;
            this.name = name;
            this.cgpa = cgpa;
        }

        private String secretGreeting(String prefix) {
            return prefix + ", " + name + " (Roll " + roll + ")";
        }

        @Override
        public int compareTo(Student other) {
            return Integer.compare(this.roll, other.roll);
        }

        @Override
        public boolean equals(Object o) {
            if (this == o) return true;
            if (!(o instanceof Student s)) return false;
            return roll == s.roll && Objects.equals(name, s.name);
        }

        @Override
        public int hashCode() {
            return Objects.hash(roll, name);
        }

        @Override
        public String toString() {
            return roll + ":" + name + "(" + cgpa + ")";
        }
    }

    // Mini custom javap using Reflection
    static void miniJavap(Class<?> clazz) {
        System.out.println("Mini-javap for: " + Modifier.toString(clazz.getModifiers())
                + " " + clazz.getSimpleName());
        for (Constructor<?> c : clazz.getDeclaredConstructors()) {
            System.out.println("  ctor: " + c.getName() + " params=" + c.getParameterCount());
        }
        for (Method m : clazz.getDeclaredMethods()) {
            System.out.println("  method: " + Modifier.toString(m.getModifiers())
                    + " " + m.getReturnType().getSimpleName() + " " + m.getName() + "()");
        }
    }

    public static void main(String[] args) throws Exception {
        System.out.println("=== Unit 4: Collections, I/O, Reflection & Java 9 Demo ===");

        // 1. List, Comparable, Comparator, binarySearch & ListIterator
        List<Student> list = new ArrayList<>(List.of(
                new Student(103, "Kabir", 8.4),
                new Student(101, "Aarav", 9.2),
                new Student(102, "Diya", 9.5)
        ));
        Collections.sort(list); // Natural order (roll)
        System.out.println("Sorted by roll (Comparable): " + list);

        int idx = Collections.binarySearch(list, new Student(102, "Diya", 0.0));
        System.out.println("BinarySearch roll 102 index: " + idx);

        list.sort(Comparator.comparingDouble((Student s) -> s.cgpa).reversed());
        System.out.println("Sorted by CGPA desc (Comparator): " + list);

        ListIterator<Student> lit = list.listIterator(list.size());
        System.out.print("Reverse ListIterator: ");
        while (lit.hasPrevious()) {
            System.out.print(lit.previous().name + (lit.hasPrevious() ? " <- " : "\n"));
        }

        // 2. HashSet with equals/hashCode & TreeMap
        Set<Student> unique = new HashSet<>(list);
        unique.add(new Student(101, "Aarav", 9.2)); // Deduplicated via equals/hashCode
        System.out.println("Unique Set size: " + unique.size());

        Map<String, Integer> marks = new TreeMap<>(Map.of("Java", 95, "CN", 91, "DAA", 89));
        System.out.println("Sorted TreeMap: " + marks);

        // 3. Properties demo
        Properties props = new Properties();
        props.setProperty("db.url", "jdbc:mysql://localhost:3306/campus");
        props.setProperty("db.user", "student");
        System.out.println("Property db.url = " + props.getProperty("db.url"));

        // 4. DataOutputStream / DataInputStream & RandomAccessFile
        ByteArrayOutputStream baos = new ByteArrayOutputStream();
        try (DataOutputStream dos = new DataOutputStream(baos)) {
            dos.writeInt(2026);
            dos.writeUTF("JavaIO");
        }
        try (DataInputStream dis = new DataInputStream(new ByteArrayInputStream(baos.toByteArray()))) {
            System.out.println("DataInputStream read: " + dis.readInt() + " / " + dis.readUTF());
        }

        Path tempRaf = Files.createTempFile("unit4_raf_", ".dat");
        try (RandomAccessFile raf = new RandomAccessFile(tempRaf.toFile(), "rw")) {
            raf.writeInt(10);
            raf.writeInt(20);
            raf.seek(4);
            raf.writeInt(99); // Overwrite second int in-place
            raf.seek(0);
            System.out.println("RandomAccessFile values: " + raf.readInt() + ", " + raf.readInt());
        } finally {
            Files.deleteIfExists(tempRaf);
        }

        // 5. Reflection: mini-javap, Constructor.newInstance(), and calling private method
        miniJavap(Student.class);
        Constructor<Student> ctor = Student.class.getDeclaredConstructor(int.class, String.class, double.class);
        Student reflected = ctor.newInstance(109, "Meera", 9.6);
        Method secretMethod = Student.class.getDeclaredMethod("secretGreeting", String.class);
        secretMethod.setAccessible(true);
        System.out.println("Private method output: " + secretMethod.invoke(reflected, "Welcome"));

        // 6. Java 9 ProcessHandle
        System.out.println("Current JVM PID (Java 9 ProcessHandle): " + ProcessHandle.current().pid());
    }
}
