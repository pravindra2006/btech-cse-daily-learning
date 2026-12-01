package campus;

import campus.engine.AppletLifecycleSimulator;
import campus.engine.AuditLogBuffer;
import campus.engine.ClassLoaderInspector;
import campus.model.CampusMember;
import campus.model.Department;
import campus.model.Faculty;
import campus.model.Payable;
import campus.model.Student;
import campus.security.SandboxPolicy;
import campus.security.SandboxPolicy.CodeSourceRule;
import campus.security.SandboxPolicy.ResourceType;

import java.util.List;

/**
 * Main driver for the SmartCampus & Sandbox Security Assignment (Unit 1 & Unit 2).
 */
public class Main {

    // Demonstrates Java Pass-by-Value (primitive vs object reference copy)
    private static void adjustAndRebind(int localSemester, Student refCopy) {
        localSemester = 8;                // Only modifies stack copy
        refCopy.updatePerformance(9.45);  // Mutates shared Heap object
        refCopy = new Student("TEMP", "Shadow", refCopy.getDepartment()); // Rebinds local copy only
    }

    public static void main(String[] args) {
        System.out.println("============================================================");
        System.out.println("  SMART CAMPUS & SANDBOX SECURITY SYSTEM (JAVA UNIT 1 & 2)");
        System.out.println("============================================================\n");

        // 1. Aggregation & Composition + StringTokenizer Batch Ingestion
        Department cse = new Department("CSE", "Computer Science & Engineering");
        String batchData =
            "24CSE5724|Pravindra Singh|8.90|94|4\n"
            + "24CSE5725|Aarav Sharma|8.40|88|4\n";
        List<Student> students = AuditLogBuffer.parseStudentBatch(batchData, cse);

        Faculty mentor = new Faculty(
            "FAC-101", "Dr. Meera Iyer", cse, "Associate Professor", 85000.0, 15000.0
        );

        // Method chaining + overloading on Student
        Student primary = students.get(0).updatePerformance(9.10, 96);
        int callerSem = primary.getSemester();
        adjustAndRebind(callerSem, primary);

        System.out.println("[1] OOP, Polymorphism & Pass-by-Value");
        CampusMember[] members = { primary, students.get(1), mentor }; // Upcasting / Is-A
        for (CampusMember member : members) {
            System.out.println("  " + member + " | Clearance=" + member.getClearanceLevel());
            if (member instanceof Payable payable) {
                System.out.println("    -> Payable Role Monthly Payout: INR " + payable.computeMonthlyPayout());
            }
        }
        System.out.println("  Total CampusMembers created (static + instance block): "
            + CampusMember.getTotalMembersCreated());
        System.out.println("  Pass-by-value check: callerSem=" + callerSem
            + ", updated CGPA=" + primary.getGradeCard().getCgpa()
            + ", rounded byte=" + primary.getGradeCard().getRoundedCgpaByte() + "\n");

        // 2. Sandbox Security Model & Policy Enforcement
        System.out.println("[2] JVM Sandbox Policy Simulation");
        CodeSourceRule untrustedRemote = new CodeSourceRule("http://untrusted.example/applet", false, 2);
        CodeSourceRule trustedLocal = new CodeSourceRule("file:///campus/signed/core.jar", true, 5);

        try {
            SandboxPolicy.enforce(primary, untrustedRemote, ResourceType.LAB_WORKSPACE);
            System.out.println("  ALLOWED: Student -> LAB_WORKSPACE (remote unsigned)");
            SandboxPolicy.enforce(primary, untrustedRemote, ResourceType.LOCAL_FILESYSTEM);
        } catch (SecurityException ex) {
            System.out.println("  BLOCKED: " + ex.getMessage());
        }

        SandboxPolicy.enforce(mentor, trustedLocal, ResourceType.LOCAL_FILESYSTEM);
        System.out.println("  ALLOWED: Faculty -> LOCAL_FILESYSTEM (signed local)\n");

        // 3. ClassLoader Hierarchy & Dynamic Explicit Class Loading
        System.out.println("[3] ClassLoader Hierarchy, Dynamic Loading & Memory");
        System.out.println(ClassLoaderInspector.describeHierarchy(Main.class));
        try {
            Class<?> dynamicCls = ClassLoaderInspector.loadExplicitly("campus.model.Faculty");
            System.out.println("  Explicitly loaded via Class.forName: " + dynamicCls.getName());
        } catch (ClassNotFoundException e) {
            System.out.println("  Dynamic load error: " + e.getMessage());
        }
        System.out.println("  " + ClassLoaderInspector.heapSnapshotMb() + "\n");

        // 4. Inner Classes, Anonymous Inner Class & Applet Lifecycle Simulation
        System.out.println("[4] Applet 5-State Lifecycle & Inner Classes");
        AppletLifecycleSimulator simulator = new AppletLifecycleSimulator("CampusNoticeApplet");
        AuditLogBuffer auditLog = new AuditLogBuffer();

        // Anonymous Inner Class implementing LifecycleObserver
        simulator.simulateSession(true, new AppletLifecycleSimulator.LifecycleObserver() {
            @Override
            public void onStateChanged(String state, String detail) {
                auditLog.appendEvent("APPLET", state + " -> " + detail);
            }
        });
        System.out.print(auditLog.dump());
        System.out.println("  Audit StringBuffer length=" + auditLog.length()
            + ", capacity=" + auditLog.capacity());
    }
}
