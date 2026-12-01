package campus.model;

/**
 * Unit 2: Faculty subclass demonstrating multiple role-based interfaces
 * (Authenticatable via CampusMember + Payable) and runtime overriding.
 */
public class Faculty extends CampusMember implements Payable {
    private final String designation;
    private final double baseSalary;
    private final double researchAllowance;

    public Faculty(
        String memberId,
        String fullName,
        Department department,
        String designation,
        double baseSalary,
        double researchAllowance
    ) {
        super(memberId, fullName, department);
        this.designation = designation;
        this.baseSalary = baseSalary;
        this.researchAllowance = researchAllowance;
    }

    @Override
    public int getClearanceLevel() {
        return 4; // Access up to STUDENT_RECORDS and LOCAL_FILESYSTEM
    }

    @Override
    public String getRoleTitle() {
        return "Faculty (" + designation + ")";
    }

    @Override
    public double computeMonthlyPayout() {
        return baseSalary + researchAllowance;
    }
}
