# Java Programming: Unit 1 — Introduction to Java, JVM Architecture & Security

Related notes & code: [Unit 2 Notes (OOP & Polymorphism)](../OOP/unit2_oops_inheritance_polymorphism.md) | [Unit 3 Notes (Threads, Swing, Packages & Exceptions)](../Notes/unit3_threads_swing_packages_exceptions.md) | [Unit 4 Notes (Collections, JDBC, I/O & Reflection)](../Collections/unit4_collections_jdbc_io_reflection.md) | [Unit 1 Demo Program](../Programs/Unit1BasicsDemo.java)

---

## 1. Evolution of Java

Java was initiated in **1991** by **James Gosling, Mike Sheridan, and Patrick Naughton** (the **Green Team**) at **Sun Microsystems** for interactive consumer electronics (set-top boxes, smart appliances).

1. **Green Project (1991):** Originally named **Greentalk** (`.gt`), then **Oak** (named after an oak tree outside Gosling's office).
2. **Renamed to Java (1995):** Trademark conflicts forced a rename; inspired by *Java coffee* from Indonesia. Sun publicly released **Java 1.0 (1995)** with the motto **"Write Once, Run Anywhere" (WORA)**.
3. **Major Milestones:**
   - **J2SE 1.2 (1998):** Swing, Collections Framework, JIT compiler, "Java 2" branding.
   - **J2SE 5.0 (2004):** Generics, Annotations, Autoboxing, Enhanced `for`-each loop, Enums, Varargs.
   - **Oracle Acquisition (2010):** Oracle acquired Sun Microsystems and became steward of Java.
   - **Java SE 8 LTS (2014):** Lambda expressions, Streams API, `Optional`, `default`/`static` interface methods, Metaspace replacing PermGen.
   - **Java SE 11 LTS (2018):** `var` (Java 10), HTTP Client API, single-file source execution (`java Hello.java`).
   - **Java SE 17 LTS (2021) & Java SE 21 LTS (2023):** Sealed classes, Records, Pattern Matching, Virtual Threads (Project Loom).

---

## 2. Object-Oriented Programming Structure (OOPS)

Java is built around the **Object-Oriented Programming** paradigm, organizing software around **objects** (data + behavior) rather than standalone functions.

```mermaid
flowchart TB
    OOP["Object-Oriented Programming (OOP)"]
    OOP --> ABS["Abstraction<br/>(Hide internal complexity; show essentials)"]
    OOP --> ENC["Encapsulation<br/>(Wrap data + methods; private fields)"]
    OOP --> INH["Inheritance<br/>(IS-A reuse via extends / implements)"]
    OOP --> POLY["Polymorphism<br/>(One interface, many forms)"]
```

### Procedural vs. Object-Oriented Structure

| Aspect | Procedural Programming (e.g., C) | Object-Oriented Programming (e.g., Java) |
| :--- | :--- | :--- |
| **Approach** | Top-down; program divided into functions | Bottom-up; program divided into classes & objects |
| **Data Security** | Global data is exposed across functions | Data hiding via access modifiers (`private`, `protected`) |
| **Code Reusability** | Limited (function calls) | High via Inheritance & Composition |
| **Polymorphism** | Not natively supported | Supported via Overloading & Overriding |

### Basic Structure of a Java Program

```java
package com.example.basics;          // 1. Package declaration (optional)
import java.util.Scanner;            // 2. Import statements (optional)

public class HelloWorld {            // 3. Class declaration (matches filename)
    static int count = 1;            // 4. Fields / variables

    public static void main(String[] args) {   // 5. Entry point
        System.out.println("Hello, Java!");
    }
}
```

---

## 3. Overview & Characteristics (Buzzwords) of Java

1. **Simple:** Clean syntax derived from C/C++; removes error-prone features like explicit pointers, operator overloading, and multiple class inheritance; includes automatic Garbage Collection.
2. **Object-Oriented:** Everything (except primitives) is an object modeled via classes.
3. **Platform Independent:** Compiles to **bytecode** (`.class`), which runs on any OS that has a JVM.
4. **Secured:** No explicit pointers, runs inside a JVM sandbox, uses a **Bytecode Verifier** and **Security Manager**.
5. **Robust:** Strong compile-time + runtime type checking, automatic memory management (GC), and structured exception handling (`try-catch-finally`).
6. **Architecture Neutral:** Fixed data type sizes across all CPUs (e.g., `int` is always 4 bytes regardless of 32-bit or 64-bit hardware).
7. **Portable:** Architecture neutrality + standardized libraries ensure identical behavior across platforms without implementation-dependent sizes.
8. **Interpreted & High Performance:** Bytecode is interpreted by the JVM while the **JIT (Just-In-Time) Compiler** compiles hot code paths directly into native machine code.
9. **Multithreaded:** Built-in `Thread` class, `Runnable`, `synchronized`, and concurrency utilities support concurrent execution.
10. **Distributed:** Supports networked applications via `java.net`, Sockets, RMI, and HTTP APIs.
11. **Dynamic:** Classes are loaded on demand at runtime (`ClassLoader`, Reflection), linking new modules dynamically.

---

## 4. Java Program Compilation and Execution Process

Java uses a **two-stage** model: **Compile-time** (`javac`) and **Runtime** (`java` / JVM).

```mermaid
flowchart LR
    SRC["Source Code<br/>(Hello.java)"] -->|"javac Hello.java<br/>(Compile Time)"| BC["Bytecode<br/>(Hello.class)"]
    BC -->|"java Hello<br/>(Runtime)"| CL["Class Loader<br/>Subsystem"]
    CL --> BV["Bytecode Verifier<br/>(Safety & Type Checks)"]
    BV --> EE["Execution Engine<br/>(Interpreter + JIT Compiler)"]
    EE --> OS["Native Machine Code<br/>(Windows / Linux / macOS)"]
```

### Step-by-Step Flow
1. **Write Source Code:** Save human-readable code in `Hello.java`.
2. **Compile (`javac`):** `javac` checks syntax/types and translates `.java` into platform-independent **bytecode** (`.class`).
3. **Class Loading:** The JVM Class Loader loads `.class` binary data into the **Method Area**.
4. **Bytecode Verification:** Verifier ensures stack integrity, valid opcodes, and access-control compliance.
5. **Execution:** The **Execution Engine** interprets bytecode instruction-by-instruction and uses the **JIT Compiler** to compile frequently executed methods ("hot spots") into native CPU instructions.

---

## 5. Organization of the Java Virtual Machine (JVM)

The **JVM** is an abstract computing machine divided into **three primary subsystems**:

```mermaid
flowchart TB
    CLASSFILE[".class Files"] --> CLS

    subgraph CLS["1. Class Loader Subsystem"]
        L["Loading<br/>(Bootstrap, Platform/Ext, Application)"]
        LK["Linking<br/>(Verify -> Prepare -> Resolve)"]
        IN["Initialization<br/>(Static variables & static blocks)"]
        L --> LK --> IN
    end

    CLS --> RDA

    subgraph RDA["2. Runtime Data Area (Memory)"]
        direction LR
        MA["Method Area<br/>(Shared)<br/>Class metadata, bytecode, static vars"]
        HP["Heap Area<br/>(Shared)<br/>Objects & Arrays"]
        ST["JVM Stacks<br/>(Per Thread)<br/>Stack Frames & local vars"]
        PC["PC Registers<br/>(Per Thread)<br/>Current instruction addr"]
        NM["Native Method Stacks<br/>(Per Thread)<br/>C/C++ JNI calls"]
    end

    RDA <--> EE

    subgraph EE["3. Execution Engine"]
        INT["Interpreter"]
        JIT["JIT Compiler + Profiler"]
        GC["Garbage Collector (GC)"]
    end

    EE <--> JNI["Java Native Interface (JNI)"]
    JNI <--> NML["Native Method Libraries (.dll / .so)"]
```

### Subsystem Breakdown

1. **Class Loader Subsystem:**
   - **Loading:** Reads `.class` files and creates a `java.lang.Class` object in the Heap. Uses the **Parent Delegation Model** across three loaders:
     1. *Bootstrap ClassLoader:* Loads core JDK classes (`java.lang.*`, `java.util.*`), written in native C/C++.
     2. *Platform / Extension ClassLoader:* Loads standard Java platform/extension modules.
     3. *Application / System ClassLoader:* Loads classes from `-classpath` / `-cp`.
   - **Linking:**
     1. *Verification:* Confirms bytecode obeys JVM rules; throws `VerifyError` on tampering.
     2. *Preparation:* Allocates memory for `static` fields and assigns **default values** (`0`, `false`, `null`).
     3. *Resolution:* Replaces symbolic references in the Constant Pool with direct memory references.
   - **Initialization:** Assigns programmer-defined values to `static` variables and runs `static { ... }` blocks.

2. **Runtime Data Area:**
   - **Method Area (shared):** Class structures, runtime constant pool, field/method metadata, method bytecode, static variables (implemented as **Metaspace** in Java 8+).
   - **Heap Area (shared):** Stores all class instances (objects) and arrays; managed by the Garbage Collector.
   - **JVM Stack (per thread):** Stores **Stack Frames** created per method invocation (local variables, operand stack, frame data).
   - **PC Register (per thread):** Holds the address of the currently executing JVM instruction (`undefined` for native methods).
   - **Native Method Stack (per thread):** Supports native methods written in C/C++ via JNI.

3. **Execution Engine:**
   - **Interpreter:** Executes bytecode quickly at startup, line by line, without ahead-of-time compilation overhead.
   - **JIT Compiler:** Uses a **Profiler** to detect hot methods and compiles them to native machine code for near-C execution speed.
   - **Garbage Collector:** Reclaims Heap memory from unreachable objects automatically.

---

## 6. Client-Side Programming in Java

**Client-side programming** executes code on the **user's machine** (handling UI rendering, input validation, graphics, and local interaction) rather than on a remote web server.

| Technology | Role in Java Client-Side Programming | Status |
| :--- | :--- | :--- |
| **Applets (`java.applet.Applet`)** | Embedded Java programs running inside a web browser | Deprecated in Java 9, removed in Java 17+ |
| **AWT (`java.awt.*`)** | Heavyweight OS-native GUI components (frames, buttons, graphics) | Legacy / base layer for Swing |
| **Swing (`javax.swing.*`)** | Lightweight, platform-consistent GUI toolkit built on AWT | Maintained (desktop tools, IDEs) |
| **JavaFX (`javafx.*`)** | Modern rich client GUI framework (CSS styling, FXML, media, 2D/3D) | Active via OpenJFX |

- **Client-Side vs. Server-Side:** Client-side (Swing, JavaFX, Applets) focuses on UI/UX on the user device; Server-side (Servlets, JSP, Spring Boot) processes business logic, databases, and HTTP responses on the server.

---

## 7. Platform Independency & Portability

- **Platform Independency ("Write Once, Run Anywhere"):**
  - `javac` compiles `.java` into **bytecode**, not CPU-specific machine code.
  - Because every OS (Windows, Linux, macOS) has its own **JVM** implementation, the *same* `.class` file executes identically everywhere.
  - **Key distinction:** **Bytecode is platform-independent**, while the **JVM itself is platform-dependent**.
- **Portability:**
  - Java eliminates implementation-defined behaviors found in C/C++:
    - Fixed primitive bit-widths (`int` = 32-bit everywhere, `long` = 64-bit everywhere).
    - Standardized **IEEE 754** floating-point arithmetic and **UTF-16** `char` representation.
    - Well-defined evaluation order (left-to-right operand evaluation).

---

## 8. Security in Java (Language-Level Safety)

Java provides strong built-in security before the Security Manager is even involved:
- **No Explicit Pointers:** Programs cannot compute raw memory addresses or overwrite arbitrary RAM.
- **Automatic Bounds Checking:** Array and string indices are checked at runtime (`ArrayIndexOutOfBoundsException`), preventing classic buffer overflow exploits.
- **Automatic Memory Management:** Garbage Collection eliminates dangling pointers and double-free bugs.
- **Strong Static Typing & Encapsulation:** Invalid casts throw `ClassCastException`; `private`/`protected` access rules are verified both at compile time and at bytecode load time.
- **No Uninitialized Variables:** Class/instance fields receive safe defaults; local variables must be explicitly initialized before use.

---

## 9. Relation Between JVM, JRE, and JDK

```text
+-----------------------------------------------------------------------+
|  JDK (Java Development Kit)                                           |
|  = JRE + Development Tools (javac, jar, javadoc, jdb, javap)          |
|  +-----------------------------------------------------------------+  |
|  |  JRE (Java Runtime Environment)                                 |  |
|  |  = JVM + Standard Class Libraries (java.lang, java.util, ...)   |  |
|  |  +-----------------------------------------------------------+  |  |
|  |  |  JVM (Java Virtual Machine)                               |  |  |
|  |  |  ClassLoader + Runtime Data Areas + Execution Engine      |  |  |
|  |  +-----------------------------------------------------------+  |  |
|  +-----------------------------------------------------------------+  |
+-----------------------------------------------------------------------+
```

| Component | Full Form | Contains | Used For | Platform Dependent? |
| :--- | :--- | :--- | :--- | :--- |
| **JVM** | Java Virtual Machine | ClassLoader, Memory Areas, Interpreter, JIT, GC | Executing bytecode (`.class`) | **Yes** (abstract spec; OS-specific impl) |
| **JRE** | Java Runtime Environment | JVM + Core Java Libraries + Runtime configs | **Running** Java applications | **Yes** |
| **JDK** | Java Development Kit | JRE + `javac`, `jar`, `jdb`, `javadoc` | **Developing, compiling & running** Java apps | **Yes** |

*(Note: Since Java 11, Oracle/OpenJDK ships only the JDK and uses `jlink` to build custom minimal runtime images instead of a separate standalone JRE installer.)*

---

## 10. Introduction to JAR Format

A **JAR (Java ARchive)** file packages multiple `.class` files, libraries, and resources (images, audio, properties) into a single compressed **ZIP-format** archive.

### Key Benefits
- **Compression & Faster Downloads:** Reduces file size and HTTP round-trips.
- **Portability & Versioning:** Packages modular libraries cleanly (`my-app-1.0.0.jar`).
- **Digital Signing:** JAR entries can be signed (`jarsigner`) to verify author authenticity and integrity.
- **Executable JARs:** Can run directly via `java -jar app.jar` when a main class is declared.

### Structure & Manifest (`META-INF/MANIFEST.MF`)
```text
app.jar
├── META-INF/
│   └── MANIFEST.MF      <-- Metadata (Manifest-Version, Main-Class, Class-Path)
├── com/example/Main.class
└── resources/config.properties
```

### Common `jar` Commands
```bash
jar cf app.jar *.class                  # Create JAR archive
jar cfe app.jar Main *.class            # Create executable JAR with Main-Class entry point
jar tf app.jar                          # List contents of JAR
jar xf app.jar                          # Extract contents of JAR
java -jar app.jar                       # Execute a runnable JAR
```

---

## 11. Naming Conventions in Java

Java follows standard **camelCase / PascalCase** naming conventions for readability across the ecosystem:

| Identifier Type | Convention | Rules & Best Practices | Examples |
| :--- | :--- | :--- | :--- |
| **Class** | `PascalCase` | Nouns; each word capitalized | `Student`, `BankAccount`, `HashMap` |
| **Interface** | `PascalCase` | Adjectives/nouns (`-able`, `-ible`) | `Runnable`, `Serializable`, `Comparable` |
| **Method** | `camelCase` | Verbs; starts lowercase | `main()`, `calculateTax()`, `getName()` |
| **Variable** | `camelCase` | Meaningful short names; avoid leading `_` or `$` | `totalMarks`, `studentAge`, `isActive` |
| **Constant** | `UPPER_SNAKE_CASE` | `static final`; all caps with underscores | `MAX_VALUE`, `PI`, `DEFAULT_TIMEOUT` |
| **Package** | `lowercase` | Reverse domain name separated by dots | `java.util`, `com.college.cse.oops` |

---

## 12. Data Types & Type Casting

### A. Data Types Overview

```mermaid
flowchart TB
    DT["Java Data Types"]
    DT --> PRIM["Primitive (8 types, stored by value)"]
    DT --> NONP["Non-Primitive / Reference (stored by reference)"]
    PRIM --> BOOL["boolean (1 bit logical)"]
    PRIM --> CHAR["char (2 bytes, UTF-16)"]
    PRIM --> NUM["Numeric Integral & Floating"]
    NUM --> INTG["byte (1B) | short (2B) | int (4B) | long (8B)"]
    NUM --> FLT["float (4B) | double (8B)"]
    NONP --> REF["Classes, Interfaces, Arrays, Strings, Enums"]
```

| Type | Size | Default Value | Range / Notes |
| :--- | :---: | :---: | :--- |
| `byte` | 1 byte (8 bits) | `0` | `-128` to `127` |
| `short` | 2 bytes (16 bits) | `0` | `-32,768` to `32,767` |
| `int` | 4 bytes (32 bits) | `0` | $-2^{31}$ to $2^{31}-1$ (`~2.14 billion`) |
| `long` | 8 bytes (64 bits) | `0L` | $-2^{63}$ to $2^{63}-1$ (suffix `L`) |
| `float` | 4 bytes (32 bits) | `0.0f` | Single-precision IEEE 754 (~6–7 decimal digits, suffix `f`) |
| `double` | 8 bytes (64 bits) | `0.0d` | Double-precision IEEE 754 (~15 decimal digits) |
| `char` | 2 bytes (16 bits) | `'\u0000'` | `0` to `65,535` (unsigned Unicode UTF-16) |
| `boolean` | JVM-dependent | `false` | `true` or `false` (cannot cast to/from `int`) |

### B. Type Casting & Type Promotion

1. **Widening (Implicit / Automatic) Casting:** Smaller type $\rightarrow$ larger compatible type; **no data loss**.
   ```text
   byte ──► short ──► int ──► long ──► float ──► double
                        ▲
                      char
   ```
   ```java
   int a = 42;
   double d = a;   // Implicit widening: 42.0
   ```

2. **Narrowing (Explicit / Manual) Casting:** Larger type $\rightarrow$ smaller type using `(targetType)`; **may lose precision/truncate**.
   ```text
   double ──► float ──► long ──► int ──► short ──► byte
   ```
   ```java
   double pi = 3.14159;
   int truncated = (int) pi; // Explicit narrowing: 3
   ```

3. **Type Promotion in Expressions:**
   - `byte`, `short`, and `char` operands are automatically promoted to `int` in arithmetic expressions (e.g., `byte b = 10; b = (byte)(b * 2);` requires cast).
   - If any operand is `long`, `float`, or `double`, the whole expression promotes to the widest operand type.

---

## 13. Operators in Java

| Category | Operators | Example / Key Behavior |
| :--- | :--- | :--- |
| **Arithmetic** | `+`, `-`, `*`, `/`, `%` | Integer division truncates (`7 / 2 == 3`); `%` gives remainder |
| **Unary** | `+`, `-`, `++`, `--`, `!`, `~` | Pre (`++x`: increment then use) vs Post (`x++`: use then increment) |
| **Assignment** | `=`, `+=`, `-=`, `*=`, `/=`, `%=` | Compound assignments include an implicit cast (`b += 2;` valid on `byte`) |
| **Relational** | `==`, `!=`, `<`, `>`, `<=`, `>=` | Compare primitives by value; compare objects by reference |
| **Logical** | `&&`, `\|\|`, `!` | Short-circuit evaluation (`&&` skips right side if left is `false`) |
| **Ternary** | `condition ? expr1 : expr2` | Compact `if-else` expression |
| **Bitwise** | `&`, `\|`, `^`, `~` | Operates bit-by-bit on integral values |
| **Shift** | `<<`, `>>`, `>>>` | `<<` left shift, `>>` signed right shift, `>>>` unsigned zero-fill right shift |
| **Type Comparison** | `instanceof` | Tests whether an object is an instance of a class/interface |

**Precedence Summary (High $\rightarrow$ Low):** Postfix (`x++`) $\rightarrow$ Unary (`++x`, `!`) $\rightarrow$ Multiplicative (`*`, `/`, `%`) $\rightarrow$ Additive (`+`, `-`) $\rightarrow$ Shift $\rightarrow$ Relational (`<`, `instanceof`) $\rightarrow$ Equality (`==`, `!=`) $\rightarrow$ Bitwise (`&`, `^`, `|`) $\rightarrow$ Logical (`&&`, `||`) $\rightarrow$ Ternary (`?:`) $\rightarrow$ Assignment (`=`, `+=`).

---

## 14. Security Promises of the JVM

The JVM enforces four foundational promises at load and execution time:
1. **Type Safety:** Every value has a verified type; invalid memory reinterpretation (type confusion) is rejected before execution.
2. **Memory Safety:** Stack frames cannot overflow into adjacent objects without triggering `StackOverflowError`; arrays/buffers cannot be read/written out of bounds.
3. **Access Control Enforcement:** `private`, package-private, `protected`, and `public` visibility rules are enforced by the JVM at runtime—not merely by `javac`.
4. **Namespace Isolation:** Classes loaded by different ClassLoaders live in separate runtime namespaces, preventing untrusted classes from spoofing core classes like `java.lang.String`.

---

## 15. Security Architecture and Security Policy

Java's security architecture (pioneered by Dr. Li Gong) uses a **defense-in-depth** pipeline so even compiled bytecode from an untrusted network source cannot compromise the host OS.

```mermaid
flowchart LR
    CODE["Untrusted / Local<br/>.class or .jar"] --> CL["Class Loader<br/>(Separate Namespaces)"]
    CL --> BV["Bytecode Verifier<br/>(Static Structural & Type Check)"]
    BV --> SM["Security Manager &<br/>AccessController"]
    POL["Security Policy File<br/>(.java.policy)<br/>Permissions per CodeSource"] --> SM
    SM -->|"Allowed"| RES["System Resources<br/>(Files, Sockets, Properties)"]
    SM -->|"Denied"| EX["SecurityException"]
```

### Core Components
1. **Class Loader:** Isolates untrusted classes and delegates core API loading (`java.*`) upward to the trusted Bootstrap loader.
2. **Bytecode Verifier:** Inspects `.class` files during linking to confirm:
   - No operand stack overflow or underflow.
   - Valid local variable/register types before read.
   - Method arguments match object types; no illegal type casts.
   - Visibility (`private`/`protected`) is respected.
   - Fails fast with `java.lang.VerifyError`.
3. **Security Manager (`java.lang.SecurityManager`) & `AccessController`:**
   - Intercepts sensitive runtime calls (file I/O, network sockets, `System.exit()`, reflection, thread creation).
   - Walks the call stack via `AccessController.checkPermission(Permission)` to ensure every caller has the required permission.
4. **Security Policy & Protection Domains:**
   - A **Policy** file (`java.policy` / `~/.java.policy`) maps a **CodeSource** (origin URL + cryptographic digital signature/keystore alias) to granted **Permissions** (`FilePermission`, `SocketPermission`, `PropertyPermission`).
   - Example policy rule:
     ```text
     grant codeBase "https://trusted.example.com/-" signedBy "admin" {
         permission java.io.FilePermission "/tmp/*", "read,write";
         permission java.net.SocketPermission "*.example.com:443", "connect";
     };
     ```

*(Note: `SecurityManager` was deprecated for removal in Java 17 via JEP 411 because modern cloud/container OS sandboxing replaced JVM-level policy files.)*

---

## 16. Security Aspects & The Sandbox Model

The **Sandbox Model** separates code into **trusted** and **untrusted** execution zones:

| Security Aspect | Trusted Local Code (JDK 1.0–1.1 / Signed) | Untrusted Remote Code (Sandbox / Applet) |
| :--- | :--- | :--- |
| **Local File System** | Full read/write/delete access | **Blocked** (cannot read, write, or delete local files) |
| **Network Access** | Connect/listen on arbitrary hosts & ports | **Restricted** (only back to the originating host server) |
| **Native Code / Processes** | Can load JNI libraries & execute OS commands | **Blocked** (`Runtime.exec()`, `System.loadLibrary()` denied) |
| **System Properties & Exit** | Full access; can call `System.exit()` | **Blocked** (only non-sensitive properties like `java.version`) |
| **Evolution (Java 1.2+)** | Evolved into **Fine-Grained Policy-Based Security**: both local and remote code run in configurable `ProtectionDomain`s granted minimal least-privilege permissions |

### Key Security Aspects Summary
- **Authentication & Integrity:** Digital signatures on `.jar` files verify publisher identity and detect tampering in transit.
- **Least Privilege:** Grant code only the explicit permissions declared in the security policy.
- **Fail-Safe Defaults:** If no policy grants a permission, the action is denied with `AccessControlException` / `SecurityException`.
