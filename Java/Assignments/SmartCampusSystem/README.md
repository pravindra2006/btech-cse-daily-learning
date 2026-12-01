# SmartCampus & Sandbox Security System (Java Unit 1 & Unit 2 Assignment)

A modular Core Java assignment project built around **Unit 1** (JVM Architecture, ClassLoaders, JAR Packaging, Data Types/Casting, Sandbox Security Policy) and **Unit 2** (OOP, Static/Instance Initializers, `this`/`super`, Runtime Polymorphism, Role-Based Interfaces, Aggregation vs. Composition, Inner Classes, `StringBuffer`, `StringTokenizer`, and Applet 5-State Lifecycle Simulation).

Related notes: [Unit 1 Notes](../../Basics/unit1_introduction_jvm_security.md) | [Unit 2 Notes](../../OOP/unit2_oops_inheritance_polymorphism.md)

---

## Project Structure

```text
SmartCampusSystem/
├── README.md
├── web/
│   └── index.html                                 # Interactive browser dashboard (http://127.0.0.1:8767)
└── src/
    └── campus/
        ├── Main.java                                  # End-to-end CLI simulation driver
        ├── TestSuite.java                             # Pure-JDK unit assertion suite
        ├── WebServer.java                             # Pure-JDK HttpServer lab backend (port 8767)
        ├── model/
        │   ├── CampusMember.java                      # Abstract base, static/instance blocks, final, Object overrides
        │   ├── Department.java                        # Aggregation (independent lifecycle)
        │   ├── Student.java                           # Composition (GradeCard), this(...), overloading, fluent API
        │   ├── Faculty.java                           # Role-based interface implementation + overriding
        │   └── Payable.java                           # Role interface
        ├── security/
        │   ├── Authenticatable.java                   # Interface with Java 8 default method
        │   └── SandboxPolicy.java                     # CodeSource rules & SecurityException enforcement
        └── engine/
            ├── AuditLogBuffer.java                    # StringBuffer capacity growth & StringTokenizer parser
            ├── ClassLoaderInspector.java              # Bootstrap/Platform/App loaders & Class.forName/loadClass
            └── AppletLifecycleSimulator.java          # Member, Local & Anonymous Inner Classes + 5-state lifecycle
```

---

## How to Compile, Run, Test & Package as Executable JAR

From `Java/Assignments/SmartCampusSystem/`:

```bash
# 1. Compile all packages
mkdir -p out
javac -d out $(find src -name "*.java")

# 2. Run the full assignment simulation
java -cp out campus.Main

# 3. Run the verification test suite
java -cp out campus.TestSuite

# 4. Launch the interactive Web Lab at http://127.0.0.1:8767
java -cp out campus.WebServer

# 5. Package and execute as a runnable JAR (Unit 1 JAR format)
jar cfe out/smart-campus.jar campus.Main -C out .
java -jar out/smart-campus.jar
```
