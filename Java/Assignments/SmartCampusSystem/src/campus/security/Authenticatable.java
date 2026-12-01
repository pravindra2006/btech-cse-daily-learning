package campus.security;

/**
 * Unit 1 & 2: Role/Capability interface for sandbox permission checks.
 */
public interface Authenticatable {
    String getPrincipalId();
    int getClearanceLevel();

    // Java 8 default method: feature-based inheritance across unrelated classes
    default boolean canAccess(SandboxPolicy.ResourceType resource) {
        return getClearanceLevel() >= resource.getRequiredClearance();
    }
}
