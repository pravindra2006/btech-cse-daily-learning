package campus.model;

/**
 * Unit 1 & 2: Student subclass demonstrating:
 * - Composition (GradeCard created & owned internally by Student)
 * - Aggregation (Department passed from outside)
 * - Intra-class constructor chaining (this(...)) & super(...)
 * - Method overloading & method chaining (fluent API)
 * - Wrapper classes & primitive type casting
 */
public class Student extends CampusMember {

    // Composition: GradeCard cannot exist without its owning Student
    public static final class GradeCard {
        private double cgpa;
        private int attendancePercent;

        private GradeCard(double cgpa, int attendancePercent) {
            this.cgpa = cgpa;
            this.attendancePercent = attendancePercent;
        }

        public double getCgpa() {
            return cgpa;
        }

        public int getAttendancePercent() {
            return attendancePercent;
        }

        public byte getRoundedCgpaByte() {
            // Explicit narrowing cast (double -> byte) for compact reporting
            return (byte) Math.round(cgpa);
        }
    }

    private final GradeCard gradeCard;
    private Integer semester; // Wrapper class

    // Constructor chaining with this(...)
    public Student(String memberId, String fullName, Department department) {
        this(memberId, fullName, department, 8.0, 85, 4);
    }

    public Student(
        String memberId,
        String fullName,
        Department department,
        double cgpa,
        int attendancePercent,
        Integer semester
    ) {
        super(memberId, fullName, department);
        this.gradeCard = new GradeCard(cgpa, attendancePercent);
        this.semester = semester;
    }

    // Method chaining (fluent updates)
    public Student updatePerformance(double newCgpa) {
        this.gradeCard.cgpa = newCgpa;
        return this;
    }

    // Overloaded method (compile-time polymorphism)
    public Student updatePerformance(double newCgpa, int newAttendance) {
        this.gradeCard.cgpa = newCgpa;
        this.gradeCard.attendancePercent = newAttendance;
        return this;
    }

    public GradeCard getGradeCard() {
        return gradeCard;
    }

    public Integer getSemester() {
        return semester;
    }

    @Override
    public int getClearanceLevel() {
        return 2; // Access up to LAB_WORKSPACE
    }

    @Override
    public String getRoleTitle() {
        return "Student (Sem " + semester + ")";
    }
}
