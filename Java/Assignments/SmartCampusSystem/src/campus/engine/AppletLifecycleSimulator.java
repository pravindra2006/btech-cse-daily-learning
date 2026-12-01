package campus.engine;

import java.util.ArrayList;
import java.util.List;

/**
 * Unit 2: Simulates the 5-state Java Applet Life Cycle (init -> start -> paint -> stop -> destroy)
 * while demonstrating Member Inner Class, Local Inner Class, and Anonymous Inner Class.
 */
public class AppletLifecycleSimulator {

    public interface LifecycleObserver {
        void onStateChanged(String state, String detail);
    }

    private final String widgetName;
    private final List<String> trace = new ArrayList<>();

    public AppletLifecycleSimulator(String widgetName) {
        this.widgetName = widgetName;
    }

    // Member Inner Class: accesses private outer fields directly
    public class LifecycleTracer {
        public void record(String state, String detail) {
            String entry = widgetName + " -> " + state + " (" + detail + ")";
            trace.add(entry);
        }
    }

    public List<String> simulateSession(boolean includeRevisit, LifecycleObserver externalObserver) {
        LifecycleTracer tracer = new LifecycleTracer();

        // Local Inner Class defined inside a method
        class AppletContainer {
            void init() {
                emit("init()", "Called ONCE: allocate UI & params");
            }
            void start() {
                emit("start()", "Enter/resume execution");
            }
            void paint() {
                emit("paint(Graphics)", "Render widget canvas");
            }
            void stop() {
                emit("stop()", "User left page / paused threads");
            }
            void destroy() {
                emit("destroy()", "Called ONCE: release resources");
            }
            private void emit(String state, String detail) {
                tracer.record(state, detail);
                if (externalObserver != null) {
                    externalObserver.onStateChanged(state, detail);
                }
            }
        }

        AppletContainer container = new AppletContainer();
        container.init();
        container.start();
        container.paint();
        container.stop();
        if (includeRevisit) {
            container.start();
            container.paint();
            container.stop();
        }
        container.destroy();
        return List.copyOf(trace);
    }
}
