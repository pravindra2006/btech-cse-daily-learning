package campus.model;

/**
 * Unit 2: Aggregation target (Weak Has-A).
 * A Department exists independently even if a Student leaves or is destroyed.
 */
public class Department {
    private final String code;
    private final String name;

    public Department(String code, String name) {
        this.code = code;
        this.name = name;
    }

    public String getCode() {
        return code;
    }

    public String getName() {
        return name;
    }

    @Override
    public String toString() {
        return code + " (" + name + ")";
    }
}
