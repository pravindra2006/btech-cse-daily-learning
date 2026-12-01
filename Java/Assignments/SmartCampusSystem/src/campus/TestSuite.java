package campus;

import campus.engine.AppletLifecycleSimulator;
import campus.engine.AuditLogBuffer;
import campus.engine.ClassLoaderInspector;
import campus.model.CampusMember;
import campus.model.Department;
import campus.model.Faculty;
import campus.model.Student;
import campus.security.SandboxPolicy;
import campus.security.SandboxPolicy.CodeSourceRule;
import campus.security.SandboxPolicy.ResourceType;

import java.util.List;

/**
 * Standalone verification suite (pure JDK, no external test framework needed)
 * covering Unit 1 & Unit 2 invariants.
 */
public class TestSuite {

    private static int passed = 0;

    private static void check(boolean condition, String name) {
        if (!condition) {
            throw new AssertionError("FAILED: " + name);
        }
        passed++;
        System.out.println("[PASS] " + name);
    }

    public static void main(String[] args) throws Exception {
        Department cse = new Department("CSE", "Computer Science");

        // 1. Casting & Wrapper Cache (-128..127)
        double raw = 8.75;
        byte narrowed = (byte) Math.round(raw);
        check(narrowed == 9, "Explicit narrowing cast double -> byte");
        Integer cachedA = 127;
        Integer cachedB = 127;
        Integer uncachedA = 200;
        Integer uncachedB = 200;
        check(cachedA == cachedB, "Wrapper Integer cache hit (-128..127)");
        check(uncachedA != uncachedB && uncachedA.equals(uncachedB),
            "Wrapper Integer >127 requires .equals()");

        // 2. StringTokenizer batch parsing + Composition + Aggregation
        List<Student> list = AuditLogBuffer.parseStudentBatch(
            "S1|Ananya|9.2|95|4\nS2|Rohan|7.8|82|4\n", cse
        );
        check(list.size() == 2, "StringTokenizer parses 2 student records");
        check(list.get(0).getDepartment() == cse, "Aggregation shares Department instance");
        check(list.get(0).getGradeCard() != list.get(1).getGradeCard(),
            "Composition creates separate GradeCard per Student");

        // 3. Static counter & Object.equals contract
        int beforeCount = CampusMember.getTotalMembersCreated();
        Student duplicateId = new Student("S1", "Ananya Clone", cse);
        check(CampusMember.getTotalMembersCreated() == beforeCount + 1,
            "Instance initializer increments static counter");
        check(list.get(0).equals(duplicateId), "Object.equals compares by memberId");

        // 4. Method chaining & overloading
        duplicateId.updatePerformance(9.6, 99);
        check(duplicateId.getGradeCard().getCgpa() == 9.6
            && duplicateId.getGradeCard().getAttendancePercent() == 99,
            "Overloaded updatePerformance + method chaining");

        // 5. Runtime polymorphism & Sandbox enforcement
        Faculty fac = new Faculty("F1", "Prof. Rao", cse, "Professor", 90000, 20000);
        check(fac.computeMonthlyPayout() == 110000.0, "Payable role payout calculation");

        CodeSourceRule sandboxRule = new CodeSourceRule("http://remote", false, 2);
        boolean denied = false;
        try {
            SandboxPolicy.enforce(fac, sandboxRule, ResourceType.LOCAL_FILESYSTEM);
        } catch (SecurityException ex) {
            denied = true;
        }
        check(denied, "Sandbox caps untrusted CodeSource even for high-clearance principal");

        // 6. Dynamic explicit class loading (valid + missing)
        Class<?> loaded = ClassLoaderInspector.loadViaClassLoader("campus.model.Student");
        check(loaded == Student.class, "ClassLoader.loadClass returns Student.class");
        boolean missingCaught = false;
        try {
            ClassLoaderInspector.loadExplicitly("campus.model.NonExistentClass");
        } catch (ClassNotFoundException ex) {
            missingCaught = true;
        }
        check(missingCaught, "Class.forName throws ClassNotFoundException for missing class");

        // 7. StringBuffer capacity growth & Applet 5-state lifecycle order
        AuditLogBuffer buf = new AuditLogBuffer();
        int initialCap = buf.capacity();
        buf.appendEvent("TEST", "0123456789012345678901234567890123456789");
        check(buf.capacity() > initialCap, "StringBuffer expands capacity dynamically");

        AppletLifecycleSimulator sim = new AppletLifecycleSimulator("TestApplet");
        List<String> states = sim.simulateSession(false, null);
        check(states.size() == 5
            && states.get(0).contains("init()")
            && states.get(1).contains("start()")
            && states.get(2).contains("paint(Graphics)")
            && states.get(3).contains("stop()")
            && states.get(4).contains("destroy()"),
            "Applet 5-state lifecycle order: init -> start -> paint -> stop -> destroy");

        System.out.println("\nALL " + passed + " TESTS PASSED.");
    }
}
