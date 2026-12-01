package campus.engine;

import campus.model.Department;
import campus.model.Student;
import java.util.ArrayList;
import java.util.List;
import java.util.StringTokenizer;

/**
 * Unit 2: Demonstrates StringBuffer (thread-safe mutable log & capacity tracking)
 * and StringTokenizer (parsing delimited campus batch commands).
 */
public class AuditLogBuffer {
    private final StringBuffer buffer = new StringBuffer(32);

    public AuditLogBuffer appendEvent(String category, String detail) {
        buffer.append('[')
              .append(category)
              .append("] ")
              .append(detail)
              .append('\n');
        return this;
    }

    public int length() {
        return buffer.length();
    }

    public int capacity() {
        return buffer.capacity();
    }

    public String dump() {
        return buffer.toString();
    }

    /**
     * Parses lines of format: ID|NAME|CGPA|ATTENDANCE|SEMESTER
     * using java.util.StringTokenizer.
     */
    public static List<Student> parseStudentBatch(String rawBatch, Department dept) {
        List<Student> students = new ArrayList<>();
        StringTokenizer lineTokenizer = new StringTokenizer(rawBatch, "\n");
        while (lineTokenizer.hasMoreTokens()) {
            String line = lineTokenizer.nextToken().trim();
            if (line.isEmpty()) continue;

            StringTokenizer fieldTokenizer = new StringTokenizer(line, "|");
            if (fieldTokenizer.countTokens() != 5) {
                throw new IllegalArgumentException("Invalid record: " + line);
            }
            String id = fieldTokenizer.nextToken().trim();
            String name = fieldTokenizer.nextToken().trim();
            double cgpa = Double.parseDouble(fieldTokenizer.nextToken().trim());
            int attendance = Integer.parseInt(fieldTokenizer.nextToken().trim());
            Integer semester = Integer.valueOf(fieldTokenizer.nextToken().trim());

            students.add(new Student(id, name, dept, cgpa, attendance, semester));
        }
        return students;
    }
}
