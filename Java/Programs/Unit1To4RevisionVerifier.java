import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.IOException;
import java.io.RandomAccessFile;
import java.lang.reflect.Constructor;
import java.lang.reflect.Field;
import java.lang.reflect.Method;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Optional;
import java.util.Set;
import java.util.StringTokenizer;
import java.util.TreeSet;

/**
 * Full-Syllabus Unit 1-4 Revision Verifier.
 * Uses Java assertions (`java -ea`) and explicit checks across:
 * - Unit 1: Type promotion, unsigned shift, Integer cache, ClassLoader hierarchy
 * - Unit 2: Init order, pass-by-value, dynamic dispatch vs field/static hiding, StringBuffer, StringTokenizer
 * - Unit 3: Thread lifecycle, wait/notifyAll, try-with-resources getSuppressed(), finally order
 * - Unit 4: equals/hashCode, TreeSet Comparator, PECS, Buffered/RandomAccessFile, Reflection, Java 9 APIs
 */
public class Unit1To4RevisionVerifier {

    private static final List<String> INIT_TRACE = new ArrayList<>();

    static class Parent {
        static {
            INIT_TRACE.add("Parent.static");
        }

        String label = "ParentField";

        {
            INIT_TRACE.add("Parent.instance");
        }

        Parent() {
            INIT_TRACE.add("Parent.ctor");
        }

        static String who() {
            return "Parent.staticMethod";
        }

        String greet() {
            return "Parent.greet";
        }
    }

    static class Child extends Parent {
        static {
            INIT_TRACE.add("Child.static");
        }

        String label = "ChildField";

        {
            INIT_TRACE.add("Child.instance");
        }

        Child() {
            super();
            INIT_TRACE.add("Child.ctor");
        }

        static String who() {
            return "Child.staticMethod";
        }

        @Override
        String greet() {
            return "Child.greet";
        }
    }

    static class FailingResource implements AutoCloseable {
        @Override
        public void close() throws IOException {
            throw new IOException("close-failure");
        }
    }

    static final class KeyRecord {
        private final int id;
        private final String code;

        KeyRecord(int id, String code) {
            this.id = id;
            this.code = code;
        }

        @Override
        public boolean equals(Object o) {
            if (this == o) return true;
            if (!(o instanceof KeyRecord other)) return false;
            return id == other.id && Objects.equals(code, other.code);
        }

        @Override
        public int hashCode() {
            return Objects.hash(id, code);
        }
    }

    static class HiddenVault {
        private String secret = "JAVA_1_TO_4";

        private HiddenVault() {
        }

        private String reveal(String owner) {
            return owner + ":" + secret;
        }
    }

    static class MonitorGate {
        private boolean ready = false;

        synchronized void open() {
            ready = true;
            notifyAll();
        }

        synchronized void awaitOpen() throws InterruptedException {
            while (!ready) {
                wait();
            }
        }
    }

    static void mutateAndRebind(StringBuffer sb, int primitive) {
        primitive += 100;
        sb.append("-ok");
        sb = new StringBuffer("rebound");
    }

    static int finallyOverridesTry() {
        try {
            return 10;
        } finally {
            return 20;
        }
    }

    static double sumProducer(List<? extends Number> src) {
        double sum = 0.0;
        for (Number n : src) {
            sum += n.doubleValue();
        }
        return sum;
    }

    static void addConsumer(List<? super Integer> dst) {
        dst.add(10);
        dst.add(20);
    }

    private static void verifyUnit1() {
        byte a = 40;
        byte b = 50;
        int promoted = a * b;
        assert promoted == 2000;
        assert (-8 >> 1) == -4;
        assert (-8 >>> 1) == 2147483644;

        Integer cached1 = 127;
        Integer cached2 = 127;
        Integer uncached1 = 128;
        Integer uncached2 = 128;
        assert cached1 == cached2;
        assert uncached1 != uncached2 && uncached1.equals(uncached2);

        ClassLoader appLoader = Unit1To4RevisionVerifier.class.getClassLoader();
        assert appLoader != null;
        assert String.class.getClassLoader() == null; // Bootstrap ClassLoader
        System.out.println("[Unit 1] Promotion, >>> shift, Integer cache (-128..127), Bootstrap ClassLoader verified.");
    }

    private static void verifyUnit2() {
        Parent poly = new Child();
        assert INIT_TRACE.equals(List.of(
                "Parent.static",
                "Child.static",
                "Parent.instance",
                "Parent.ctor",
                "Child.instance",
                "Child.ctor"
        ));
        // Methods dispatch dynamically; fields & static methods bind to reference type!
        assert poly.greet().equals("Child.greet");
        assert poly.label.equals("ParentField");
        assert poly.who().equals("Parent.staticMethod");

        StringBuffer sb = new StringBuffer("unit2");
        assert sb.capacity() == 16 + "unit2".length();
        mutateAndRebind(sb, 5);
        assert sb.toString().equals("unit2-ok");

        StringTokenizer st = new StringTokenizer("JVM,OOP,Inherit,Poly", ",");
        assert st.countTokens() == 4;
        System.out.println("[Unit 2] Init order, dynamic dispatch vs hiding, pass-by-value, StringBuffer/Tokenizer verified.");
    }

    private static void verifyUnit3() throws InterruptedException {
        MonitorGate gate = new MonitorGate();
        Thread waiter = new Thread(() -> {
            try {
                gate.awaitOpen();
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
            }
        });
        assert waiter.getState() == Thread.State.NEW;
        waiter.start();
        gate.open();
        waiter.join();
        assert waiter.getState() == Thread.State.TERMINATED;

        assert finallyOverridesTry() == 20;

        try (FailingResource ignored = new FailingResource()) {
            throw new IllegalStateException("primary-failure");
        } catch (Exception ex) {
            assert ex.getMessage().equals("primary-failure");
            assert ex.getSuppressed().length == 1;
            assert ex.getSuppressed()[0].getMessage().equals("close-failure");
        }
        System.out.println("[Unit 3] Thread lifecycle, wait/notifyAll, finally override, suppressed exceptions verified.");
    }

    private static void verifyUnit4() throws Exception {
        Set<KeyRecord> set = new HashSet<>();
        set.add(new KeyRecord(1, "CN"));
        set.add(new KeyRecord(1, "CN"));
        assert set.size() == 1;

        TreeSet<String> sorted = new TreeSet<>(Comparator.comparingInt(String::length).thenComparing(Comparator.naturalOrder()));
        sorted.addAll(List.of("Java", "CN", "FLA"));
        assert List.copyOf(sorted).equals(List.of("CN", "FLA", "Java"));

        List<Number> nums = new ArrayList<>();
        addConsumer(nums);
        assert sumProducer(nums) == 30.0;

        Path txt = Files.createTempFile("j_u14_", ".txt");
        Path bin = Files.createTempFile("j_u14_", ".bin");
        try {
            try (BufferedWriter bw = Files.newBufferedWriter(txt, StandardCharsets.UTF_8)) {
                bw.write("Unit1-4 Verified");
            }
            try (BufferedReader br = Files.newBufferedReader(txt, StandardCharsets.UTF_8)) {
                assert "Unit1-4 Verified".equals(br.readLine());
            }
            try (RandomAccessFile raf = new RandomAccessFile(bin.toFile(), "rw")) {
                raf.writeInt(10);
                raf.writeInt(20);
                raf.seek(4);
                raf.writeInt(42);
                raf.seek(0);
                assert raf.readInt() == 10 && raf.readInt() == 42;
            }
        } finally {
            Files.deleteIfExists(txt);
            Files.deleteIfExists(bin);
        }

        Constructor<HiddenVault> ctor = HiddenVault.class.getDeclaredConstructor();
        ctor.setAccessible(true);
        HiddenVault vault = ctor.newInstance();
        Field f = HiddenVault.class.getDeclaredField("secret");
        f.setAccessible(true);
        assert "JAVA_1_TO_4".equals(f.get(vault));
        Method m = HiddenVault.class.getDeclaredMethod("reveal", String.class);
        m.setAccessible(true);
        assert "Pravindra:JAVA_1_TO_4".equals(m.invoke(vault, "Pravindra"));

        List<String> immutable = List.of("U1", "U2", "U3", "U4");
        assert immutable.stream().takeWhile(s -> !s.equals("U3")).toList().equals(List.of("U1", "U2"));
        Map<String, Integer> scores = Map.of("FLA", 100, "CN", 100, "Java", 100);
        assert Optional.ofNullable(scores.get("Java")).orElse(0) == 100;

        System.out.println("[Unit 4] HashSet/TreeSet, PECS, Buffered/RAF I/O, Reflection, Java 9 APIs verified.");
    }

    public static void main(String[] args) throws Exception {
        verifyUnit1();
        verifyUnit2();
        verifyUnit3();
        verifyUnit4();
        System.out.println("\nAll Java Unit 1-4 revision checks passed.");
    }
}
