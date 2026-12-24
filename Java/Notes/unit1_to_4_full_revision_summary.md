# Java Programming: Unit 1–4 Full Syllabus Revision Summary

Master pre-exam reference uniting **Unit 1 (JVM, Types & Security)**, **Unit 2 (OOP, Memory, Polymorphism & Strings)**, **Unit 3 (Multithreading, Swing/AWT, Packages & Exceptions)**, and **Unit 4 (Collections, JDBC, I/O, Reflection & Java 9)**.

- Unit Revision Sheets: [Unit 1–2 Sheet](unit1_unit2_revision_sheet.md) · [Unit 3–4 Sheet](unit3_unit4_revision_sheet.md)
- Automated Full-Syllabus Verifier: [Unit1To4RevisionVerifier.java](../Programs/Unit1To4RevisionVerifier.java)

---

## 1. End-to-End Architecture & Memory Map (Units 1–4)

```text
.java ──javac──► .class (Bytecode) ──ClassLoader (Bootstrap -> Platform -> App)──► Verifier & JIT
                                                │
           ┌────────────────────────────────────┼────────────────────────────────────┐
           ▼                                    ▼                                    ▼
     Method Area / Metaspace                  Heap                           Per-Thread JVM Stack
 (Class metadata, static fields)   (Objects, Arrays, String Pool)     (Frames, locals, object references)
```

| Unit | Core Pillars | High-Yield Exam Focus |
| :---: | :--- | :--- |
| **Unit 1** | JDK/JRE/JVM, ClassLoader, Primitive Casting, Shifts, Sandbox | `byte`/`short`/`char` promote to `int`; `>>` vs `>>>`; parent delegation prevents core spoofing |
| **Unit 2** | Init Order, Pass-by-Value, Overriding vs Hiding, Interfaces, Inner Classes | `static` $\to$ instance $\to$ ctor order; fields bind to **reference**, instance methods to **runtime object** |
| **Unit 3** | Threads, `wait`/`notifyAll`, Swing/AWT Layouts, Scopes, Exceptions | `sleep` keeps lock vs `wait` releases lock; `synchronized` not inherited; `finally` & suppressed exceptions |
| **Unit 4** | Collections, Generics PECS, JDBC, Decorated I/O & `RAF`, Reflection, Java 9 | `equals`/`hashCode` contract; `TreeSet` rejects `null`; `PreparedStatement`; `setAccessible(true)` |

---

## 2. Top 12 Output-Prediction & Concept Traps

1. **Wrapper Cache (`Integer`):** `-128..127` autoboxed values share cached instances (`==` is `true`); outside that range `==` compares distinct Heap references (`false`). Always use `.equals()`.
2. **Method Overriding vs. Field/Static Hiding:** For `Parent p = new Child();`, `p.instanceMethod()` runs **`Child`** (dynamic dispatch), whereas `p.field` and `p.staticMethod()` resolve to **`Parent`** (static compile-time resolution).
3. **`static` vs. Instance Initialization Order:** `Parent static` $\to$ `Child static` $\to$ `Parent instance/ctor` $\to$ `Child instance/ctor`. Static blocks execute **only once** when the class loads.
4. **`start()` vs. `run()`:** `t.start()` spawns a new OS/JVM call stack (`NEW -> RUNNABLE`); `t.run()` executes synchronously on the caller thread. Calling `start()` twice throws `IllegalThreadStateException`.
5. **Overriding `synchronized`:** The `synchronized` keyword is **not part of the method signature** and is **not inherited** by overriding methods unless re-declared.
6. **`wait()` Guard:** Always wrap `wait()` in `while (!cond)` inside a `synchronized(lock)` block to guard against spurious wakeups and stolen signals.
7. **`finally` Return & Try-with-Resources Suppressed Exceptions:** A `return` in `finally` overrides any pending `return` or exception from `try`! With try-with-resources, if both `try` and `close()` throw, the `try` exception is primary and `close()`'s exception is attached to `primary.getSuppressed()`.
8. **Access Modifiers Across Packages:** `protected` members in another package are accessible **only through inheritance** on a subclass instance (`Sub`), **not** through a bare `Super` reference!
9. **`equals()` Without `hashCode()`:** Violates the contract (`a.equals(b) => a.hashCode() == b.hashCode()`), causing `HashSet` duplicates and failed `HashMap` lookups.
10. **Fail-Fast Iterators vs. `TreeSet` Nulls:** Modifying a `Collection` structurally during `Iterator` traversal (other than `it.remove()`) throws `ConcurrentModificationException`. `TreeSet`/`TreeMap` and `Hashtable`/`Properties` reject `null` keys (`NullPointerException`).
11. **Generics PECS:** Read via `? extends T` (**Producer Extends** — cannot add elements except `null`), write via `? super T` (**Consumer Super** — reads back only as `Object`).
12. **JDBC & Reflection Essentials:** Type-4 Thin Driver (pure Java); `PreparedStatement` prevents SQL injection; `Class.forName()` runs static initializers while `ClassLoader.loadClass()` does not; `getDeclaredMethod` finds private methods (unlike `getMethod`), requiring `setAccessible(true)` to invoke.

---

## 3. Master Comparison Cheat Sheet

| Category | Option A | Option B | Deciding Rule |
| :--- | :--- | :--- | :--- |
| **Strings** | `String` (immutable) | `StringBuffer` (sync) / `StringBuilder` (fast) | Use `StringBuilder` in single-thread loops |
| **GUI** | AWT (heavyweight OS peers) | Swing (`JPanel`/`paintComponent`, lightweight) | Override `paintComponent(g)` in Swing |
| **Threads** | `Thread.sleep(ms)` (keeps lock) | `obj.wait()` (releases `obj` monitor) | `wait`/`notifyAll` for producer–consumer |
| **Ordering** | `Comparable` (`compareTo` in class) | `Comparator` (`compare` external) | External sorts need `Comparator` |
| **JDBC** | `Statement` (string SQL, unsafe) | `PreparedStatement` (`?` precompiled) | Use `PreparedStatement` + batching |
| **I/O** | `BufferedReader`/`DataInputStream` | `RandomAccessFile` (`seek(pos)`) | Sequential stream vs arbitrary byte offset |
| **Java 9+** | `Arrays.asList` (fixed-size mutable) | `List.of` / `Set.of` / `Map.of` (unmodifiable) | `List.of` rejects `null` & structural edits |
