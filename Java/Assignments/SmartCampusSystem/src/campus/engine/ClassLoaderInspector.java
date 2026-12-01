package campus.engine;

import campus.model.CampusMember;

/**
 * Unit 1 & 2: Inspects JVM ClassLoaders (Bootstrap / Platform / Application),
 * Heap runtime stats, and demonstrates Explicit/Dynamic Class Loading
 * (Class.forName & ClassLoader.loadClass).
 */
public final class ClassLoaderInspector {

    private ClassLoaderInspector() {}

    public static String describeHierarchy(Class<?> targetClass) {
        ClassLoader appLoader = targetClass.getClassLoader();
        ClassLoader platformLoader = (appLoader != null) ? appLoader.getParent() : null;
        ClassLoader bootstrapLoader = String.class.getClassLoader(); // null = native Bootstrap

        return "Target=" + targetClass.getName()
            + "\n  Application Loader : " + appLoader
            + "\n  Platform Loader    : " + platformLoader
            + "\n  Bootstrap Loader   : " + bootstrapLoader + " (native C/C++)";
    }

    public static Class<?> loadExplicitly(String fqcn) throws ClassNotFoundException {
        // Explicit / Dynamic class loading + initialization
        return Class.forName(fqcn);
    }

    public static Class<?> loadViaClassLoader(String fqcn) throws ClassNotFoundException {
        // Explicit loading without immediate static initialization
        ClassLoader loader = CampusMember.class.getClassLoader();
        return loader.loadClass(fqcn);
    }

    public static String heapSnapshotMb() {
        Runtime rt = Runtime.getRuntime();
        long totalMb = rt.totalMemory() / (1024 * 1024);
        long freeMb = rt.freeMemory() / (1024 * 1024);
        long usedMb = totalMb - freeMb;
        return "Heap Used=" + usedMb + " MB / Committed=" + totalMb + " MB";
    }
}
