package campus.model;

import campus.security.Authenticatable;
import java.util.Objects;

/**
 * Unit 2: Abstract generalization base class demonstrating:
 * - Static data members & static initializer block
 * - Anonymous / instance initializer block
 * - Final fields & final template method
 * - Encapsulation & Object class overrides (toString, equals, hashCode)
 */
public abstract class CampusMember implements Authenticatable {
    private static int totalMembersCreated;

    static {
        totalMembersCreated = 0;
    }

    private final String memberId;
    private String fullName;
    private final Department department; // Aggregation (shared reference)

    {
        // Instance initializer runs before constructor body on every object creation
        totalMembersCreated++;
    }

    protected CampusMember(String memberId, String fullName, Department department) {
        this.memberId = memberId;
        this.fullName = fullName;
        this.department = department;
    }

    public static int getTotalMembersCreated() {
        return totalMembersCreated;
    }

    // Final method cannot be overridden by subclasses
    public final String getMemberId() {
        return memberId;
    }

    public String getFullName() {
        return fullName;
    }

    public void setFullName(String fullName) {
        if (fullName != null && !fullName.isBlank()) {
            this.fullName = fullName;
        }
    }

    public Department getDepartment() {
        return department;
    }

    @Override
    public String getPrincipalId() {
        return memberId;
    }

    // Abstract contract for runtime polymorphism
    public abstract String getRoleTitle();

    @Override
    public String toString() {
        return "[" + getRoleTitle() + "] " + memberId + " - " + fullName
            + " | Dept: " + department.getCode();
    }

    @Override
    public boolean equals(Object obj) {
        if (this == obj) return true;
        if (!(obj instanceof CampusMember other)) return false;
        return Objects.equals(memberId, other.memberId);
    }

    @Override
    public int hashCode() {
        return Objects.hash(memberId);
    }
}
