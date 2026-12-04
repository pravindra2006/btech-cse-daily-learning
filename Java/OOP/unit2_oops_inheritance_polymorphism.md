# Java Programming: Unit 2 — OOPS, Memory, Inheritance, Polymorphism, Inner Classes & Applets

Related notes & code: [Unit 1 Notes (Basics, JVM & Security)](../Basics/unit1_introduction_jvm_security.md) | [Unit 3 Notes (Threads, Swing, Packages & Exceptions)](../Notes/unit3_threads_swing_packages_exceptions.md) | [Unit 4 Notes (Collections, JDBC, I/O & Reflection)](../Collections/unit4_collections_jdbc_io_reflection.md) | [Unit 2 Demo Program](../Programs/Unit2OopDemo.java)

---

## 1. OOPS Implementation

### A. Classes, Objects, Attributes, Methods & Reference Variables
- **Class:** A logical blueprint/template defining properties (**attributes/fields**) and behaviors (**methods**). Does not consume object memory in the Heap until instantiated.
- **Object:** A runtime instance of a class stored in the **Heap** with its own state, identity, and behavior.
- **Reference Variable:** A variable declared on the **Stack** (or inside another object) that holds the **memory reference (handle)** pointing to the object in the Heap—or `null` if unlinked.

```text
Stack Frame (main)                   Heap Memory
+------------------+                 +-----------------------------+
| s1 : 0x4A10      | ──────────────► | Student Object @ 0x4A10     |
| s2 : 0x4A10      | ──────┐         |   name = "Aarav"            |
+------------------+       └───────► |   rollNo = 101              |
                                     +-----------------------------+
  Note: s1 and s2 are two reference variables aliasing the SAME object.
```

### B. Data Encapsulation
**Encapsulation** wraps data (fields) and code (methods) into a single unit (`class`) and hides internal representation using `private` fields exposed safely via controlled `public` getters/setters (allowing validation).

```java
public class BankAccount {
    private double balance; // Data hiding

    public void deposit(double amount) {
        if (amount > 0) balance += amount;
    }

    public double getBalance() {
        return balance;
    }
}
```

### C. Constructors
A **constructor** is a special block/method invoked automatically by `new` to initialize a newly created object.
- **Rules:** Same name as class; **no return type** (not even `void`); cannot be `abstract`, `static`, `final`, or `synchronized`.
- **Types:**
  1. **Default Constructor:** Inserted automatically by `javac` *only* if no explicit constructor is written.
  2. **No-Arg Constructor:** Explicit zero-parameter constructor `Student() { ... }`.
  3. **Parameterized Constructor:** Accepts arguments to initialize fields `Student(String name, int id)`.
  4. **Copy Constructor (user-defined):** Initializes an object using another object `Student(Student other)`.

### D. Anonymous Block (Instance Initializer Block)
An **anonymous / instance initializer block** `{ ... }` runs **every time an object is created**, *before* the constructor body (after `super()`). Useful for sharing common initialization code across multiple overloaded constructors.

### E. Method Overloading (Compile-Time Polymorphism)
Defining multiple methods in the same class with the **same name** but **different parameter lists** (number, data type, or order of parameters).
- Return type alone **cannot** differentiate overloaded methods.
- Resolved at **compile time** (static binding), including widening promotion if an exact match isn't found (`int` $\rightarrow$ `long` $\rightarrow$ `float` $\rightarrow$ `double`).

### F. Static Data Members, Static Block & Static Methods
The `static` keyword binds a member to the **class itself** rather than individual instances (shared across all objects, stored in Class/Method Area).

| `static` Member | Behavior & Key Rules |
| :--- | :--- |
| **Static Variable** | Single copy shared by all objects of the class (e.g., `static int studentCount = 0;`). |
| **Static Block** | `static { ... }` executes **once** when the class is initialized by the ClassLoader (before `main()`). |
| **Static Method** | Called via `ClassName.method()`. Cannot access non-static fields/methods or `this`/`super` directly. |

---

## 2. JVM Memory Structure: Stack, Heap, Class & Method Area

```mermaid
flowchart LR
    subgraph THREAD["Per-Thread Memory"]
        STK["JVM Stack<br/>• Stack Frames (per method call)<br/>• Local primitives<br/>• Object reference variables<br/>• Throws StackOverflowError"]
    end

    subgraph SHARED["Shared Across All Threads"]
        HP["Heap Area<br/>• All Objects & Arrays<br/>• Instance variables<br/>• Young Gen (Eden, S0, S1) + Old Gen<br/>• Managed by GC<br/>• Throws OutOfMemoryError"]
        MA["Class / Method Area (Metaspace)<br/>• Class metadata & Bytecode<br/>• Runtime Constant Pool<br/>• Static variables & static blocks<br/>• Method definitions"]
    end

    STK -->|"Reference points to"| HP
    HP -->|"Object header links class metadata"| MA
```

| Memory Area | Scope | What Is Stored | Lifetime & Management |
| :--- | :--- | :--- | :--- |
| **Stack** | Per thread (LIFO) | Method stack frames, local primitive variables, object references | Created on method call, destroyed on return; fast automatic cleanup |
| **Heap** | Shared (all threads) | Objects (`new`), instance fields, arrays, String Pool | Freed asynchronously by **Garbage Collector (GC)** |
| **Class & Method Area** | Shared (all threads) | `.class` metadata, method bytecode, static fields, Constant Pool | Loaded once per class; stored in **Metaspace** (native memory, Java 8+) |

---

## 3. Class Loading & Execution Flow

### A. Class Loading Operations (3 Phases)

```mermaid
flowchart LR
    LD["1. Loading<br/>Read .class binary &<br/>create java.lang.Class in Heap"] --> VER["2a. Verification<br/>Bytecode structural &<br/>type safety checks"]
    VER --> PREP["2b. Preparation<br/>Allocate static fields &<br/>set default values (0/null)"]
    PREP --> RES["2c. Resolution<br/>Symbolic references -> Direct<br/>memory references"]
    RES --> INIT["3. Initialization<br/>Assign actual static values &<br/>run static { } blocks"]
```

### B. Static vs. Dynamic & Implicit vs. Explicit Class Loading

| Dimension | Static / Implicit Class Loading | Dynamic / Explicit Class Loading |
| :--- | :--- | :--- |
| **How Triggered** | Automatically by JVM when code uses `new`, `extends`, or accesses a `static` member | Programmatically at runtime via `Class.forName("...")` or `ClassLoader.loadClass("...")` |
| **Compile-Time Knowledge** | Class name known at compile time | Class name can come from config/input at runtime |
| **Missing Class Error** | `NoClassDefFoundError` (Error / unchecked) | `ClassNotFoundException` (Checked exception) |
| **Use Cases** | Normal object instantiation | JDBC drivers, plugins, dependency injection frameworks |

### C. Complete Initialization & Execution Order
When a child class `Child extends Parent` is instantiated with `new Child()`:
1. **Static initialization (once per class, top-down):** `Parent` static fields/blocks $\rightarrow$ `Child` static fields/blocks.
2. **Parent instance initialization:** `Parent` instance fields & `{ ... }` anonymous blocks $\rightarrow$ `Parent` constructor body.
3. **Child instance initialization:** `Child` instance fields & `{ ... }` anonymous blocks $\rightarrow$ `Child` constructor body.

---

## 4. Argument Passing Mechanism & Wrapper Classes

### A. Java Is Strictly Pass-by-Value
Java **never** passes variables by reference—it always passes a **copy of the value** on the stack:

1. **Passing Primitive Arguments:** The method receives a copy of the primitive value. Modifying the parameter inside the method does **not** affect the caller's variable.
2. **Passing Objects (Copy of Reference):** The method receives a **copy of the object's reference address**.
   - **Mutating fields** through that reference (`obj.setName("X")`) **is visible** to the caller because both references point to the same Heap object.
   - **Reassigning the parameter** (`obj = new Student(...)`) only changes the local copy and does **not** rebind the caller's reference.

### B. Wrapper Classes (`java.lang`)
Wrapper classes encapsulate primitive values as objects so primitives work with Collections, Generics, and `null`.

| Primitive | `byte` | `short` | `int` | `long` | `float` | `double` | `char` | `boolean` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Wrapper** | `Byte` | `Short` | **`Integer`** | `Long` | `Float` | `Double` | **`Character`** | `Boolean` |

- **Autoboxing:** Automatic conversion from primitive $\rightarrow$ wrapper (`Integer x = 10;` compiles to `Integer.valueOf(10)`).
- **Unboxing:** Automatic conversion from wrapper $\rightarrow$ primitive (`int y = x;` compiles to `x.intValue()`).
- **Integer Cache Trap:** `Integer.valueOf()` caches values from **`-128` to `127`**, so `Integer a = 100, b = 100; a == b` is `true`, whereas `200 == 200` on `Integer` is `false` (always use `.equals()`).

---

## 5. The `this` Keyword

`this` is a final reference variable inside every instance method/constructor pointing to the **current calling object**:

1. **Referencing Instance Members (Resolving Shadowing):**
   ```java
   this.name = name; // Distinguishes instance field from local parameter
   ```
2. **Intra-Class Constructor Chaining (`this(...)`):**
   - Calls another overloaded constructor in the *same* class to avoid duplicated setup logic.
   - Must be the **very first statement** inside the constructor (cannot be combined with `super(...)` in the same constructor).
3. **Method Chaining (Fluent Builder Pattern):**
   ```java
   class QueryBuilder {
       QueryBuilder select(String cols) { /* ... */ return this; }
       QueryBuilder where(String cond)  { /* ... */ return this; }
   }
   // Usage: new QueryBuilder().select("*").where("id = 1");
   ```
4. **Passing / Returning Current Instance:** `register(this)` in event listeners or returning `this`.

---

## 6. Inheritance & Code Reusability

**Inheritance** allows a subclass (`child`) to acquire fields and methods of a superclass (`parent`) using `extends`, promoting code reuse and extensibility.

### Types of Inheritance in Java
- **Supported via Classes:** Single (`A -> B`), Multilevel (`A -> B -> C`), Hierarchical (`A -> B`, `A -> C`).
- **Multiple & Hybrid Inheritance:** **Not allowed with classes** to prevent the **Diamond Problem** (ambiguity when two parents define the same method); supported via **Interfaces**.

### Usage of `super` Keyword
`super` refers to the **immediate parent class**:
1. `super.field` — Accesses a hidden parent field.
2. `super.method()` — Calls the overridden parent version of a method.
3. `super(args)` — Invokes a parent constructor (automatically inserted as `super()` if omitted; must be first statement).

### Method Overriding
A subclass provides its own implementation of an inherited non-`final`, non-`static`, non-`private` method with the **same signature**:
- Must have **same name & parameter list**.
- Return type must be identical or a **covariant subtype** (e.g., parent returns `Animal`, child returns `Dog`).
- Access modifier cannot be more restrictive (`protected` $\rightarrow$ `public` is valid; `public` $\rightarrow$ `private` is invalid).
- Checked exceptions thrown cannot be broader than the parent method's exceptions.
- Use `@Override` so the compiler verifies the signature.

### The `java.lang.Object` Class
Every class in Java implicitly extends `java.lang.Object` (root of the class hierarchy). Key methods:
- `toString()` — Human-readable string representation (override for clean logging).
- `equals(Object o)` & `hashCode()` — Logical equality and hash bucket contract (override both together).
- `getClass()` — Returns the runtime `Class<?>` metadata object.
- `clone()` — Shallow object copy (requires `Cloneable`).
- `wait()`, `notify()`, `notifyAll()` — Thread coordination monitors.

---

## 7. Inheritance & Runtime Polymorphism

### A. Static Binding vs. Dynamic Binding

| Aspect | Static Binding (Early Binding) | Dynamic Binding (Late Binding) |
| :--- | :--- | :--- |
| **Resolved When** | Compile time (`javac`) | Runtime (JVM) |
| **Resolved Using** | **Reference variable type** | **Actual Heap object type** |
| **Applies To** | `private`, `final`, `static` methods; fields; **Method Overloading** | **Method Overriding** (non-static, non-final instance methods) |

### B. `Is-A` Relation, Generalization & Dynamic Method Dispatch
- Inheritance models an **`Is-A`** relationship (`SavingsAccount Is-A Account`).
- **Generalization / Upcasting:** Storing a subclass object in a superclass reference (`Account acc = new SavingsAccount();`).
- **Runtime Polymorphism (Dynamic Method Dispatch):** Calling `acc.calculateInterest()` invokes `SavingsAccount`'s overridden implementation at runtime, enabling extensible frameworks that program to base types.
- **Downcasting & `instanceof`:** Converting back (`((SavingsAccount) acc).addBonus()`) should be guarded with `if (acc instanceof SavingsAccount sa)` to avoid `ClassCastException`.

### C. Abstract Classes & Methods
- Declared with `abstract class Shape { abstract double area(); }`.
- Cannot be instantiated directly with `new`, but **can have constructors**, concrete methods, instance fields, and `static` methods.
- A concrete subclass **must** implement all inherited abstract methods (or be declared `abstract` itself).

### D. The `final` Keyword

| Target | Effect of `final` |
| :--- | :--- |
| **Variable** | Constant—value/reference cannot be reassigned once initialized (blank `final` must be set in every constructor). |
| **Method** | Cannot be **overridden** by subclasses (allows JVM inlining). |
| **Class** | Cannot be **inherited / extended** (e.g., `String`, `Integer`, `Math`). |

---

## 8. Interfaces and Role-Based Inheritance

### A. Classes vs. Interfaces

| Feature | Abstract Class | Interface |
| :--- | :--- | :--- |
| **Purpose** | Partial abstraction; shared state & identity (`Is-A`) | Pure contract / capability (`Can-Do` / Role) |
| **Multiple Inheritance** | A class extends only **one** class | A class can `implement` **multiple** interfaces |
| **Fields** | Any visibility, mutable or `final` | Implicitly `public static final` (constants only) |
| **Methods** | Concrete + `abstract` methods | Implicitly `public abstract`; since Java 8: `default` & `static`; since Java 9: `private` |
| **Constructors** | Yes (invoked via `super()`) | **No** constructors |

### B. Feature-Based & Role-Based Inheritance
- **Class Inheritance (Identity):** `Dog extends Animal` defines *what an object fundamentally is*.
- **Feature-Based Inheritance (Mixins via Interfaces):** Interfaces like `Serializable`, `Cloneable`, `Flyable`, or `Auditable` attach orthogonal **capabilities/features** (`default` methods let interfaces share reusable behavior without multiple class inheritance).
- **Role-Based Inheritance:** A single `Person` or `Account` object plays different **roles** in different subsystems by implementing role interfaces (`Payable`, `Authenticatable`, `Reportable`) or wrapping behavior with **Strategy / Decorator** patterns.

### C. Static vs. Dynamic Classing Environment
- **Static Classing Environment:** Core Java fixes class types, fields, and `extends`/`implements` hierarchies at compile time for speed and early error detection.
- **Dynamic Classing Environment:** Languages like Python/Ruby alter classes at runtime. Java bridges this gap dynamically via:
  1. **Polymorphism & Interfaces** (swapping implementations at runtime).
  2. **Reflection API (`java.lang.reflect`)** & **Dynamic Proxies (`Proxy.newProxyInstance`)**.
  3. **Custom `ClassLoader`s & Bytecode Libraries** (ASM, ByteBuddy — used by Spring/Hibernate).

### D. Interface Applications in Real Scenarios
- **JDBC (`java.sql.Connection`, `Driver`):** Application code talks to standard interfaces while MySQL/PostgreSQL vendors plug in drivers.
- **Sorting (`Comparable<T>`, `Comparator<T>`):** Custom ordering rules without changing collection code.
- **Concurrency (`Runnable`, `Callable`):** Decoupling task logic from thread scheduling.
- **Callbacks & Payment Gateways:** `PaymentGateway` interface implemented by `UpiPayment`, `CardPayment`, `NetBankingPayment`.

---

## 9. `Has-A` Relation: Association, Aggregation & Composition

```mermaid
flowchart LR
    ASSOC["Association (Uses-A)<br/>Teacher ◄──► Student<br/>Independent lifecycles"]
    AGG["Aggregation (Weak Has-A)<br/>Department ◇── Professor<br/>Professor survives if Dept closes"]
    COMP["Composition (Strong Part-Of)<br/>House ◆── Room<br/>Room cannot exist without House"]
```

| Relationship | Meaning | Ownership & Coupling | Lifecycle Dependency | Java Implementation Pattern |
| :--- | :--- | :--- | :--- | :--- |
| **Association** | *Uses-A* | No ownership; peer-to-peer | Both exist independently | Method parameter or independent reference |
| **Aggregation** | *Has-A* (Weak) | Shared ownership | Child survives parent deletion | Passed in from outside via constructor/setter (`this.prof = prof`) |
| **Composition** | *Part-Of* (Strong) | Exclusive ownership | Child dies with parent | Instantiated internally inside parent (`this.engine = new Engine()`) |

---

## 10. Nested Classes, Inner Classes & Anonymous Inner Classes

```mermaid
flowchart TB
    NC["Nested Class (Class inside Class)"]
    NC --> SN["1. Static Nested Class<br/>(static class Inner)"]
    NC --> IC["Non-Static Inner Classes"]
    IC --> MIC["2. Member Inner Class<br/>(Defined at class member level)"]
    IC --> LIC["3. Local Inner Class<br/>(Defined inside a method/block)"]
    IC --> AIC["4. Anonymous Inner Class<br/>(No name; inline instantiation)"]
```

| Type | Declaration Context | Outer Access | Instantiation Syntax |
| :--- | :--- | :--- | :--- |
| **Static Nested Class** | `static class` inside outer class | Only `static` members of outer class | `new Outer.StaticNested()` |
| **Member Inner Class** | Non-static class inside outer class | **All** outer members (including `private`) | `outerObj.new MemberInner()` |
| **Local Inner Class** | Inside a method or block | Outer members + `final` / effectively-final local vars | `new LocalInner()` inside that method |
| **Anonymous Inner Class** | Inline expression implementing an interface or extending a class | Outer members + effectively-final local vars | `Runnable r = new Runnable() { public void run() {} };` |

---

## 11. `StringBuffer` Class

Unlike `String` (**immutable** — every concatenation creates a new object), `StringBuffer` represents a **mutable, thread-safe** sequence of characters (`java.lang.StringBuffer`).

### `String` vs. `StringBuffer` vs. `StringBuilder`

| Property | `String` | `StringBuffer` | `StringBuilder` |
| :--- | :--- | :--- | :--- |
| **Mutability** | Immutable | **Mutable** | **Mutable** |
| **Thread Safety** | Thread-safe (immutable) | **Thread-safe (`synchronized`)** | Not thread-safe |
| **Performance** | Slow for heavy concatenation | Moderate (synchronization overhead) | **Fastest** (single-threaded) |
| **Storage** | String Constant Pool / Heap | Heap | Heap |

### Key Constructors & Capacity
- `new StringBuffer()` — default capacity **16** characters.
- `new StringBuffer(int capacity)` / `new StringBuffer(String str)` (`16 + str.length()`).
- **Growth formula when exceeded:** $\text{newCapacity} = (\text{oldCapacity} \times 2) + 2$.

### Essential Methods
`append(s)`, `insert(offset, s)`, `replace(start, end, s)`, `delete(start, end)`, `reverse()`, `charAt(i)`, `length()`, `capacity()`, `ensureCapacity(min)`.

---

## 12. `StringTokenizer` Class (`java.util`)

`StringTokenizer` is a legacy utility class used to break a string into **tokens** based on delimiter characters (default delimiters: whitespace `" \t\n\r\f"`).

### Constructors & Methods
- `StringTokenizer(String str)` — splits by default whitespace.
- `StringTokenizer(String str, String delim)` — splits using any character in `delim` (e.g., `",;"`).
- `StringTokenizer(String str, String delim, boolean returnDelims)` — if `true`, delimiters themselves are returned as tokens.
- **Core Methods:** `hasMoreTokens()`, `nextToken()`, `countTokens()`.

```java
StringTokenizer st = new StringTokenizer("Java,OOP,JVM", ",");
while (st.hasMoreTokens()) {
    System.out.println(st.nextToken());
}
```
*(Modern alternative: `String.split(regex)` or `Scanner`, since `StringTokenizer` treats `delim` as individual characters rather than a full regex/substring.)*

---

## 13. Applets, Life Cycle & Security Concerns

A **Java Applet** (`java.applet.Applet` / `javax.swing.JApplet`) is a small client-side Java program downloaded from a web server and executed inside a Java-enabled browser or `appletviewer`. *(Deprecated in Java 9, removed in Java 17+ in favor of HTML5/JS/WebAssembly.)*

### Applet 5-State Life Cycle

```mermaid
flowchart LR
    BORN["Born / Initialized<br/>init()<br/>(Called ONCE)"] -->|"auto after init()"| RUN["Running / Started<br/>start()<br/>(Called on every visit)"]
    RUN --> PAINT["Display / Render<br/>paint(Graphics g)<br/>(Triggered by repaint)"]
    RUN -->|"leave page / minimize"| IDLE["Idle / Stopped<br/>stop()<br/>(Pause threads)"]
    IDLE -->|"revisit page"| RUN
    IDLE -->|"close browser / exit"| DEAD["Destroyed<br/>destroy()<br/>(Called ONCE; cleanup)"]
```

| Life Cycle Method | Defined In | When Called & Frequency | Typical Responsibility |
| :--- | :--- | :--- | :--- |
| `public void init()` | `Applet` | **Once** when applet is first loaded | Initialize variables, GUI layout, load media/params |
| `public void start()` | `Applet` | After `init()` and every time page is revisited | Start or resume animations and worker threads |
| `public void paint(Graphics g)` | `Component` (AWT) | After `start()` and whenever window needs redraw | Draw text, shapes, and images via `Graphics g` |
| `public void stop()` | `Applet` | When user leaves web page or minimizes browser | Pause animations/threads to conserve CPU |
| `public void destroy()` | `Applet` | **Once** right before browser unloads applet | Release open resources, final cleanup |

### Applet Security Concerns & Sandbox Restrictions
Because applets run **untrusted code** downloaded automatically over the internet, the JVM restricts unsigned applets inside a strict **Sandbox**:
1. **No Local File Access:** Cannot read, write, list, or delete files on the client hard drive.
2. **Restricted Networking:** Cannot open sockets to arbitrary machines—only back to the **originating web server** (prevents port scanning / internal intranet attacks).
3. **No OS Process Execution or Native Code:** Cannot run `Runtime.getRuntime().exec(...)` or load local `.dll`/`.so` libraries via JNI.
4. **Why Applets Were Phased Out:** Repeated browser plugin CVEs (sandbox escapes, deserialization/reflection bugs) and the rise of modern HTML5/WebAssembly led browsers (Chrome, Firefox, Edge) to drop NPAPI plugins, and Java 9/17 removed the Applet API.
