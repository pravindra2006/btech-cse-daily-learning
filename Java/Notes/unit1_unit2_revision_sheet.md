# Java Programming: Unit 1 & Unit 2 — Revision Sheet & Exam Q&A

Quick-revision guide consolidating the highest-yield concepts, memory diagrams, tricky execution-order rules, comparison tables, and viva/exam questions from **Unit 1** and **Unit 2**.

- Full Unit 1 Notes: [unit1_introduction_jvm_security.md](../Basics/unit1_introduction_jvm_security.md)
- Full Unit 2 Notes: [unit2_oops_inheritance_polymorphism.md](../OOP/unit2_oops_inheritance_polymorphism.md)
- Full-Syllabus Unit 1–4 Summary: [unit1_to_4_full_revision_summary.md](unit1_to_4_full_revision_summary.md)
- Unit 1–4 Verifier Program: [Unit1To4RevisionVerifier.java](../Programs/Unit1To4RevisionVerifier.java)

---

## Part A: Unit 1 Revision (Java Basics, JVM Architecture, Types & Security)

### 1. JVM vs. JRE vs. JDK & Compilation Flow
- **Flow:** `.java` $\xrightarrow{\texttt{javac}}$ `.class` (platform-independent **bytecode**) $\xrightarrow{\text{JVM}}$ ClassLoader $\to$ Bytecode Verifier $\to$ Interpreter / **JIT Compiler** $\to$ Native Machine Code.
- **JVM:** Runtime engine executing bytecode (ClassLoader Subsystem + Runtime Data Areas + Execution Engine + JNI).
- **JRE:** JVM + Standard Java Class Libraries (`java.lang`, `java.util`, etc.) — runs Java apps.
- **JDK:** JRE + Development Tools (`javac`, `jar`, `javadoc`, `jdb`, `javap`) — builds & runs Java apps.
- **JAR (`META-INF/MANIFEST.MF`):** ZIP-based archive bundling `.class` files and resources; executable JARs declare `Main-Class: ...`.

### 2. ClassLoader Delegation & JVM Security Model
- **Three Loading Phases:** **Loading** (read `.class` binary) $\to$ **Linking** (*Verify* bytecode magic `0xCAFEBABE` & stack safety $\to$ *Prepare* static fields with zero defaults $\to$ *Resolve* symbolic references) $\to$ **Initialization** (execute `static` field assignments & `static {}` blocks).
- **Parent Delegation Hierarchy:** Bootstrap (`java.lang.*`, returns `null` from `getClassLoader()`) $\leftarrow$ Platform/Extension $\leftarrow$ Application/System (`CLASSPATH`). Prevents spoofing core classes like `java.lang.String`.
- **Language Safety & Sandbox:** No raw pointer arithmetic, automatic Garbage Collection, mandatory array bounds & null checks, **Bytecode Verifier**, `ClassLoader` namespace isolation, and `SecurityManager` / Policy (`java.security.Permission`).

### 3. Primitive Data Types, Type Promotion & Shift Operators
- **Sizes (Bytes):** `byte` (1), `short` (2), `char` (2, unsigned `0..65535`), `int` (4), `long` (8), `float` (4), `double` (8), `boolean` (JVM-dependent, logically 1 bit).
- **Promotion Rules in Expressions:**
  1. `byte`, `short`, and `char` ALWAYS promote to **`int`** in arithmetic expressions (`byte b = 10; b = b * 2;` fails without `(byte)` cast; compound `b *= 2;` inserts an implicit cast).
  2. Mixed operands promote to the widest type (`int` $\to$ `long` $\to$ `float` $\to$ `double`).
- **Shift Operators:** `>>` is **arithmetic (signed)** shift (preserves sign bit); `>>>` is **logical (unsigned)** shift (fills leading bits with `0`, turning `-8 >>> 1` into `2147483644`).

---

## Part B: Unit 2 Revision (JVM Memory, Initialization, Inheritance, Polymorphism & Strings)

### 1. JVM Memory Areas & Pass-by-Value Trap
- **Method Area / Metaspace:** Class metadata, bytecode, static variables, Runtime Constant Pool.
- **Heap:** All object instances (`new`), arrays, and String Pool (shared across threads, GC-managed).
- **JVM Stack (per thread):** Stack frames holding local primitives, operand stacks, and **references** pointing into the Heap.
- **Pass-by-Value Rule:** Java is **strictly pass-by-value**. Passing an object reference copies the **reference value** (address):
  - Mutating fields via the parameter (`buf.append(...)`) **is visible** to the caller.
  - Reassigning the parameter (`buf = new StringBuffer(...)`) **does NOT change** the caller's reference.

### 2. Complete Initialization & Execution Order
When creating a `Child` instance (extending `Parent`) for the first time:
1. `Parent` `static` fields & `static {}` blocks (top-down, **once per class load**)
2. `Child` `static` fields & `static {}` blocks
3. `Parent` instance fields & anonymous instance `{}` blocks
4. `Parent` constructor body (triggered via `super(...)`)
5. `Child` instance fields & anonymous instance `{}` blocks
6. `Child` constructor body

> **`this(...)` vs `super(...)`:** Must be the **very first statement** in a constructor — therefore a constructor can never explicitly contain both!

### 3. Overloading vs. Overriding, Hiding & `Object` Class

| Aspect | Method Overloading (Compile-Time) | Method Overriding (Runtime) |
| :--- | :--- | :--- |
| **Binding** | **Static binding** (reference type & arg types) | **Dynamic method dispatch** (runtime object type) |
| **Signature** | Same name, **different parameter list** | **Identical** parameter list & name |
| **Return Type** | Can differ | Same or **covariant subtype** |
| **Access / `static` / `final`** | No restriction | Cannot reduce visibility; `static`/`final`/`private` methods are **not overridden** (`static` is *hidden*) |

- **Field Hiding Trap:** Variables (`int x = ...`) are resolved at **compile time** using the **reference type**, NOT polymorphic dispatch!
- **`java.lang.Object` Core Methods:** `toString()`, `equals(Object)`, `hashCode()`, `getClass()`, `clone()`, `wait()`, `notify()`, `notifyAll()`.

### 4. Abstraction, Relationships, Inner Classes & Strings
- **Abstract Class vs. Interface:** Abstract classes model **`IS-A` partial implementation** (constructors, instance state, single inheritance via `extends`). Interfaces model **capabilities / roles** (`Payable`, `Comparable`; multiple via `implements`; `public static final` constants + `default`/`static`/`private` Java 8–9 methods).
- **`HAS-A` Relationships:** **Association** (uses-a), **Aggregation** (weak ownership, shared lifecycle — e.g., `Department` $\diamond$ `Student`), **Composition** (strong ownership, child dies with parent — e.g., `Car` $\blacklozenge$ `Engine`).
- **Nested / Inner Classes:** Static nested class (no outer `this`), Member inner class (holds outer `this`), Local inner class, **Anonymous inner class** (one-off inline subclass/implementation; captured locals must be `final` or effectively final).

| Class | Mutability | Thread-Safe | Typical Use |
| :--- | :---: | :---: | :--- |
| `String` | **Immutable** | Yes | Constants, map keys, pooled literals |
| `StringBuffer` | **Mutable** | **Yes** (`synchronized`) | Multi-threaded text building (`cap = old * 2 + 2`) |
| `StringBuilder` | **Mutable** | No (faster) | Single-threaded loops & concatenation |

- **`StringTokenizer`:** Legacy delimiter splitter (`countTokens()`, `hasMoreTokens()`, `nextToken()`); `String.split()` is preferred in modern regex-based code.
- **Applet 5-State Lifecycle:** `init()` (once) $\to$ `start()` (on entry/revisit) $\to$ `paint(Graphics)` $\to$ `stop()` (on leave) $\to$ `destroy()` (once on exit). Sandboxed untrusted applets cannot read/write local files or open arbitrary sockets.

---

## High-Yield Exam & Viva Q&A

1. **Why is Java platform-independent while the JVM itself is platform-dependent?**
   `javac` compiles source code into uniform bytecode (`.class`) that follows one JVM specification. Each OS/CPU needs its own native JVM implementation to translate that identical bytecode into local machine instructions.
2. **Why does `Integer a = 127, b = 127; a == b` evaluate to `true`, while `Integer c = 128, d = 128; c == d` evaluates to `false`?**
   `Integer.valueOf(int)` caches boxed `Integer` objects for `-128..127` (Integer Cache). Values outside that range allocate distinct Heap objects, so `==` compares references (`false`) instead of values (always use `.equals()` for wrapper equality!).
3. **What happens if a subclass declares a `static` method with the exact same signature as a `static` method in the superclass?**
   It performs **method hiding**, not overriding. Calling `Parent ref = new Child(); ref.staticMethod();` invokes **`Parent`'s** version because static calls bind at compile time to the reference type.
4. **Why does `StringBuffer` allocate `16` initial characters and grow by `oldCapacity * 2 + 2`?**
   Doubling capacity + 2 amortizes array reallocations during repeated `append()` calls, avoiding $O(n^2)$ copying overhead suffered by repeated `String +` concatenation.
5. **Can an abstract class have a constructor if it cannot be instantiated directly?**
   **Yes!** Its constructor is invoked via `super(...)` during subclass instantiation to initialize fields declared in the abstract base class.
