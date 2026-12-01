package campus.security;

/**
 * Unit 1: Models Java's Sandbox Security Architecture & Policy rules
 * (Trusted Local vs Untrusted Remote CodeSource, least privilege).
 */
public final class SandboxPolicy {

    public enum ResourceType {
        PUBLIC_CATALOG(1),
        LAB_WORKSPACE(2),
        STUDENT_RECORDS(3),
        LOCAL_FILESYSTEM(4),
        SYSTEM_EXEC(5);

        private final int requiredClearance;

        ResourceType(int requiredClearance) {
            this.requiredClearance = requiredClearance;
        }

        public int getRequiredClearance() {
            return requiredClearance;
        }
    }

    // Static nested class representing a ProtectionDomain / CodeSource entry
    public static final class CodeSourceRule {
        private final String origin;
        private final boolean signed;
        private final int maxClearance;

        public CodeSourceRule(String origin, boolean signed, int maxClearance) {
            this.origin = origin;
            this.signed = signed;
            this.maxClearance = maxClearance;
        }

        public String getOrigin() {
            return origin;
        }

        public boolean isSigned() {
            return signed;
        }

        public int getMaxClearance() {
            return maxClearance;
        }
    }

    private SandboxPolicy() {
        // Utility/policy class cannot be instantiated
    }

    public static void enforce(Authenticatable actor, CodeSourceRule source, ResourceType target) {
        int effectiveClearance = Math.min(actor.getClearanceLevel(), source.getMaxClearance());
        if (effectiveClearance < target.getRequiredClearance()) {
            throw new SecurityException(
                "SANDBOX DENIED: principal=" + actor.getPrincipalId()
                + ", origin=" + source.getOrigin()
                + " (signed=" + source.isSigned() + ")"
                + ", effectiveClearance=" + effectiveClearance
                + " < required=" + target.getRequiredClearance()
                + " for " + target
            );
        }
    }
}
