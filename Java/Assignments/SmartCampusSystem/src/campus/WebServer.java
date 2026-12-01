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
import com.sun.net.httpserver.HttpExchange;
import com.sun.net.httpserver.HttpServer;

import java.io.IOException;
import java.io.OutputStream;
import java.net.InetSocketAddress;
import java.net.URLDecoder;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/**
 * Pure-JDK HTTP server (com.sun.net.httpserver) exposing live Java Unit 1 & 2
 * simulations (Sandbox Policy, OOP/Tokenizer, ClassLoader/Heap, Applet Lifecycle)
 * at http://127.0.0.1:8767.
 */
public class WebServer {

    private static final int PORT = 8767;
    private static final Department CSE = new Department("CSE", "Computer Science & Engineering");
    private static final List<CampusMember> ROSTER = new ArrayList<>();
    private static final AuditLogBuffer LOG_BUFFER = new AuditLogBuffer();

    static {
        ROSTER.add(new Student("24CSE5724", "Pravindra Singh", CSE, 9.10, 96, 4));
        ROSTER.add(new Student("24CSE5725", "Aarav Sharma", CSE, 8.40, 88, 4));
        ROSTER.add(new Faculty("FAC-101", "Dr. Meera Iyer", CSE, "Associate Professor", 85000, 15000));
        LOG_BUFFER.appendEvent("BOOT", "Initialized roster with 2 Students + 1 Faculty");
    }

    public static void main(String[] args) throws IOException {
        HttpServer server = HttpServer.create(new InetSocketAddress("127.0.0.1", PORT), 0);

        server.createContext("/", exchange -> {
            Path htmlPath = Path.of("web", "index.html");
            if (!Files.exists(htmlPath)) {
                sendText(exchange, 404, "text/plain", "web/index.html not found");
                return;
            }
            byte[] bytes = Files.readAllBytes(htmlPath);
            exchange.getResponseHeaders().set("Content-Type", "text/html; charset=UTF-8");
            exchange.sendResponseHeaders(200, bytes.length);
            try (OutputStream os = exchange.getResponseBody()) {
                os.write(bytes);
            }
        });

        server.createContext("/api/state", exchange -> {
            StringBuilder membersJson = new StringBuilder("[");
            for (int i = 0; i < ROSTER.size(); i++) {
                CampusMember m = ROSTER.get(i);
                if (i > 0) membersJson.append(',');
                String extra = (m instanceof Student s)
                    ? "\"cgpa\":" + s.getGradeCard().getCgpa() + ",\"attendance\":" + s.getGradeCard().getAttendancePercent()
                    : "\"payout\":" + ((Faculty) m).computeMonthlyPayout();
                membersJson.append("{")
                    .append("\"id\":").append(quote(m.getMemberId())).append(',')
                    .append("\"name\":").append(quote(m.getFullName())).append(',')
                    .append("\"role\":").append(quote(m.getRoleTitle())).append(',')
                    .append("\"clearance\":").append(m.getClearanceLevel()).append(',')
                    .append(extra)
                    .append("}");
            }
            membersJson.append("]");

            String json = "{"
                + "\"totalCreated\":" + CampusMember.getTotalMembersCreated() + ","
                + "\"members\":" + membersJson + ","
                + "\"heap\":" + quote(ClassLoaderInspector.heapSnapshotMb()) + ","
                + "\"classLoader\":" + quote(ClassLoaderInspector.describeHierarchy(WebServer.class)) + ","
                + "\"bufferLength\":" + LOG_BUFFER.length() + ","
                + "\"bufferCapacity\":" + LOG_BUFFER.capacity() + ","
                + "\"logs\":" + quote(LOG_BUFFER.dump())
                + "}";
            sendText(exchange, 200, "application/json", json);
        });

        server.createContext("/api/add-batch", exchange -> {
            Map<String, String> q = parseQuery(exchange.getRequestURI().getRawQuery());
            String line = q.getOrDefault("record", "24CSE5799|Riya Verma|8.85|91|4");
            try {
                List<Student> parsed = AuditLogBuffer.parseStudentBatch(line, CSE);
                ROSTER.addAll(parsed);
                for (Student s : parsed) {
                    LOG_BUFFER.appendEvent("TOKENIZER", "Added " + s.getMemberId() + " (" + s.getFullName() + ")");
                }
                sendText(exchange, 200, "application/json", "{\"ok\":true,\"added\":" + parsed.size() + "}");
            } catch (Exception ex) {
                sendText(exchange, 400, "application/json", "{\"ok\":false,\"error\":" + quote(ex.getMessage()) + "}");
            }
        });

        server.createContext("/api/sandbox", exchange -> {
            Map<String, String> q = parseQuery(exchange.getRequestURI().getRawQuery());
            String memberId = q.getOrDefault("memberId", "24CSE5724");
            String sourceType = q.getOrDefault("source", "remote");
            String resName = q.getOrDefault("resource", "LOCAL_FILESYSTEM");

            CampusMember actor = ROSTER.stream()
                .filter(m -> m.getMemberId().equals(memberId))
                .findFirst()
                .orElse(ROSTER.get(0));

            CodeSourceRule rule = "local".equals(sourceType)
                ? new CodeSourceRule("file:///campus/signed/core.jar", true, 5)
                : new CodeSourceRule("http://untrusted.example/applet", false, 2);
            ResourceType resource = ResourceType.valueOf(resName);

            try {
                SandboxPolicy.enforce(actor, rule, resource);
                String msg = "ALLOWED: " + actor.getMemberId() + " -> " + resource + " (" + rule.getOrigin() + ")";
                LOG_BUFFER.appendEvent("SANDBOX", msg);
                sendText(exchange, 200, "application/json", "{\"allowed\":true,\"message\":" + quote(msg) + "}");
            } catch (SecurityException ex) {
                LOG_BUFFER.appendEvent("SANDBOX", ex.getMessage());
                sendText(exchange, 200, "application/json", "{\"allowed\":false,\"message\":" + quote(ex.getMessage()) + "}");
            }
        });

        server.createContext("/api/applet", exchange -> {
            Map<String, String> q = parseQuery(exchange.getRequestURI().getRawQuery());
            boolean revisit = Boolean.parseBoolean(q.getOrDefault("revisit", "true"));
            AppletLifecycleSimulator sim = new AppletLifecycleSimulator("CampusNoticeApplet");
            List<String> steps = sim.simulateSession(revisit, (state, detail) ->
                LOG_BUFFER.appendEvent("APPLET", state + " -> " + detail)
            );
            StringBuilder arr = new StringBuilder("[");
            for (int i = 0; i < steps.size(); i++) {
                if (i > 0) arr.append(',');
                arr.append(quote(steps.get(i)));
            }
            arr.append("]");
            sendText(exchange, 200, "application/json", "{\"steps\":" + arr + "}");
        });

        server.createContext("/api/classload", exchange -> {
            Map<String, String> q = parseQuery(exchange.getRequestURI().getRawQuery());
            String fqcn = q.getOrDefault("className", "campus.model.Faculty");
            try {
                Class<?> cls = ClassLoaderInspector.loadExplicitly(fqcn);
                String info = ClassLoaderInspector.describeHierarchy(cls);
                LOG_BUFFER.appendEvent("CLASSLOAD", "Class.forName(" + cls.getName() + ") succeeded");
                sendText(exchange, 200, "application/json", "{\"ok\":true,\"info\":" + quote(info) + "}");
            } catch (ClassNotFoundException ex) {
                String err = "ClassNotFoundException: " + ex.getMessage();
                LOG_BUFFER.appendEvent("CLASSLOAD", err);
                sendText(exchange, 200, "application/json", "{\"ok\":false,\"info\":" + quote(err) + "}");
            }
        });

        server.setExecutor(null);
        server.start();
        System.out.println("SmartCampus Web Lab running at http://127.0.0.1:" + PORT);
    }

    private static Map<String, String> parseQuery(String raw) {
        Map<String, String> map = new LinkedHashMap<>();
        if (raw == null || raw.isBlank()) return map;
        for (String pair : raw.split("&")) {
            int eq = pair.indexOf('=');
            if (eq > 0) {
                String k = URLDecoder.decode(pair.substring(0, eq), StandardCharsets.UTF_8);
                String v = URLDecoder.decode(pair.substring(eq + 1), StandardCharsets.UTF_8);
                map.put(k, v);
            }
        }
        return map;
    }

    private static void sendText(HttpExchange ex, int status, String contentType, String body) throws IOException {
        byte[] bytes = body.getBytes(StandardCharsets.UTF_8);
        ex.getResponseHeaders().set("Content-Type", contentType + "; charset=UTF-8");
        ex.sendResponseHeaders(status, bytes.length);
        try (OutputStream os = ex.getResponseBody()) {
            os.write(bytes);
        }
    }

    private static String quote(String s) {
        if (s == null) return "null";
        return "\"" + s
            .replace("\\", "\\\\")
            .replace("\"", "\\\"")
            .replace("\n", "\\n")
            .replace("\r", "") + "\"";
    }
}
