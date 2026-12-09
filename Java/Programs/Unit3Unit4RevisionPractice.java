import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.IOException;
import java.io.RandomAccessFile;
import java.lang.reflect.Field;
import java.lang.reflect.Method;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Optional;
import java.util.TreeSet;
import java.util.stream.Collectors;

/**
 * Unit 3 & Unit 4 Integrated Revision Practice Program.
 * Covers:
 * - Unit 3: Thread states, synchronized counter, wait/notifyAll, custom exception, try-with-resources
 * - Unit 4: Generics PECS, HashMap/TreeSet (equals/hashCode + Comparator), Buffered I/O,
 *           RandomAccessFile, Reflection (private field/method), and Java 9 Stream/Optional APIs.
 */
public class Unit3Unit4RevisionPractice {

    static class RevisionValidationException extends Exception {
        RevisionValidationException(String message) {
            super(message);
        }
    }

    static class TopicScore implements Comparable<TopicScore> {
        private final String unit;
        private final String topic;
        private final int score;

        TopicScore(String unit, String topic, int score) throws RevisionValidationException {
            if (score < 0 || score > 100) {
                throw new RevisionValidationException("Score must be 0..100, got: " + score);
            }
            this.unit = unit;
            this.topic = topic;
            this.score = score;
        }

        String getUnit() {
            return unit;
        }

        String getTopic() {
            return topic;
        }

        int getScore() {
            return score;
        }

        @Override
        public int compareTo(TopicScore other) {
            int cmp = Integer.compare(other.score, this.score);
            return cmp != 0 ? cmp : this.topic.compareTo(other.topic);
        }

        @Override
        public boolean equals(Object o) {
            if (this == o) return true;
            if (!(o instanceof TopicScore that)) return false;
            return Objects.equals(unit, that.unit) && Objects.equals(topic, that.topic);
        }

        @Override
        public int hashCode() {
            return Objects.hash(unit, topic);
        }

        @Override
        public String toString() {
            return unit + ":" + topic + "=" + score + "%";
        }
    }

    static class RevisionCounter {
        private int completed = 0;

        public synchronized void markDone() {
            completed++;
            notifyAll();
        }

        public synchronized void waitUntil(int target) throws InterruptedException {
            while (completed < target) {
                wait();
            }
        }

        public synchronized int getCompleted() {
            return completed;
        }
    }

    static class SecretChecklist {
        private String status = "REVISED_UNIT_3_AND_4";

        private String summary(String student) {
            return student + " -> " + status;
        }
    }

    // PECS: Producer extends (read), Consumer super (write)
    static double averageNumbers(List<? extends Number> producer) {
        double sum = 0.0;
        for (Number n : producer) {
            sum += n.doubleValue();
        }
        return producer.isEmpty() ? 0.0 : sum / producer.size();
    }

    static void appendDefaultIds(List<? super Integer> consumer) {
        consumer.add(301);
        consumer.add(401);
    }

    public static void main(String[] args) throws Exception {
        System.out.println("=== Java Unit 3 & Unit 4 Revision Practice ===");

        // 1. Unit 3: Thread lifecycle + synchronized + wait/notifyAll
        RevisionCounter counter = new RevisionCounter();
        Runnable worker = () -> {
            for (int i = 0; i < 250; i++) {
                counter.markDone();
            }
        };
        Thread t1 = new Thread(worker, "Unit3-Reviser");
        Thread t2 = new Thread(worker, "Unit4-Reviser");
        System.out.println("Before start state: " + t1.getState());
        t1.start();
        t2.start();
        counter.waitUntil(500);
        t1.join();
        t2.join();
        System.out.println("After join state: " + t1.getState() + " | Completed drills: " + counter.getCompleted());

        // 2. Unit 3: Custom checked exception validation
        try {
            new TopicScore("Unit 3", "Invalid", 120);
        } catch (RevisionValidationException ex) {
            System.out.println("Validation caught: " + ex.getMessage());
        }

        // 3. Unit 4: Collections (TreeSet + HashMap + Comparator + equals/hashCode)
        List<TopicScore> scores = List.of(
                new TopicScore("Unit 3", "Multithreading", 94),
                new TopicScore("Unit 3", "Swing & Events", 88),
                new TopicScore("Unit 3", "Exceptions & Packages", 92),
                new TopicScore("Unit 4", "Collections & Generics", 96),
                new TopicScore("Unit 4", "JDBC & Transactions", 90),
                new TopicScore("Unit 4", "IO & Reflection", 91)
        );

        TreeSet<TopicScore> ranked = new TreeSet<>(scores);
        System.out.println("Top ranked (TreeSet): " + ranked.first());

        Map<String, List<TopicScore>> byUnit = new HashMap<>();
        for (TopicScore ts : scores) {
            byUnit.computeIfAbsent(ts.getUnit(), k -> new ArrayList<>()).add(ts);
        }
        byUnit.forEach((u, list) -> {
            list.sort(Comparator.comparing(TopicScore::getTopic));
            System.out.println(u + " topics: " + list);
        });

        // 4. Unit 4: Generics PECS
        List<Integer> drillIds = new ArrayList<>();
        appendDefaultIds(drillIds);
        System.out.println("PECS Consumer IDs: " + drillIds + " | Producer Avg: " + averageNumbers(drillIds));

        // 5. Unit 4: BufferedWriter/BufferedReader + RandomAccessFile (temp files cleaned up)
        Path tempLog = Files.createTempFile("java_revision_", ".txt");
        Path tempBin = Files.createTempFile("java_revision_", ".bin");
        try {
            try (BufferedWriter bw = Files.newBufferedWriter(tempLog, StandardCharsets.UTF_8)) {
                bw.write("Unit 3: Threads, Swing, Packages, Exceptions");
                bw.newLine();
                bw.write("Unit 4: Collections, JDBC, IO, Reflection, Java 9");
            }
            try (BufferedReader br = Files.newBufferedReader(tempLog, StandardCharsets.UTF_8)) {
                System.out.println("BufferedReader lines: " + br.lines().collect(Collectors.joining(" | ")));
            }

            try (RandomAccessFile raf = new RandomAccessFile(tempBin.toFile(), "rw")) {
                raf.writeInt(3);
                raf.writeInt(4);
                raf.seek(0);
                System.out.println("RandomAccessFile units: " + raf.readInt() + " & " + raf.readInt());
            }
        } finally {
            Files.deleteIfExists(tempLog);
            Files.deleteIfExists(tempBin);
        }

        // 6. Unit 4: Reflection private field & method + Java 9 Stream/Optional
        SecretChecklist checklist = new SecretChecklist();
        Field statusField = SecretChecklist.class.getDeclaredField("status");
        statusField.setAccessible(true);
        Method summaryMethod = SecretChecklist.class.getDeclaredMethod("summary", String.class);
        summaryMethod.setAccessible(true);
        System.out.println("Reflection field=" + statusField.get(checklist)
                + " | method=" + summaryMethod.invoke(checklist, "Pravindra"));

        List<Integer> above90 = scores.stream()
                .map(TopicScore::getScore)
                .sorted(Comparator.reverseOrder())
                .takeWhile(s -> s >= 90)
                .toList();
        System.out.println("Java 9 takeWhile (>=90): " + above90);

        Optional.of(ranked.first())
                .ifPresentOrElse(
                        top -> System.out.println("Best topic revised: " + top),
                        () -> System.out.println("No topics found")
                );
    }
}
