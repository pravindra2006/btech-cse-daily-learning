# Java Programming: Unit 3 & Unit 4 — Revision Sheet & Exam Q&A

Quick-revision guide consolidating the highest-yield concepts, tricky edge cases, comparison tables, and viva/exam questions from **Unit 3** and **Unit 4**.

- Full Unit 3 Notes: [unit3_threads_swing_packages_exceptions.md](unit3_threads_swing_packages_exceptions.md)
- Full Unit 4 Notes: [unit4_collections_jdbc_io_reflection.md](../Collections/unit4_collections_jdbc_io_reflection.md)
- Practice Program: [Unit3Unit4RevisionPractice.java](../Programs/Unit3Unit4RevisionPractice.java)

---

## Part A: Unit 3 Revision (Multithreading, Swing/AWT, Packages, Exceptions)

### 1. Multithreading Traps & Key Rules
- **`start()` vs. `run()`:** `t.start()` allocates a new JVM call stack and transitions `NEW -> RUNNABLE`; `t.run()` executes synchronously on the caller's stack. Calling `t.start()` twice throws `IllegalThreadStateException`.
- **`Thread.State` transitions:**
  - `NEW` $\rightarrow$ `RUNNABLE` (`start()`)
  - `RUNNABLE` $\rightarrow$ `BLOCKED` (waiting to enter `synchronized` monitor)
  - `RUNNABLE` $\rightarrow$ `WAITING` (`wait()`, `join()`, `LockSupport.park()`)
  - `RUNNABLE` $\rightarrow$ `TIMED_WAITING` (`sleep(ms)`, `wait(ms)`, `join(ms)`)
  - `RUNNABLE` $\rightarrow$ `TERMINATED` (normal return or uncaught exception)
- **`sleep()` vs. `wait()`:**
  - `Thread.sleep(ms)` is static and **keeps all held monitor locks**.
  - `obj.wait()` is an instance method on `Object`, **must** be called inside `synchronized(obj)` (else `IllegalMonitorStateException`), and **releases** `obj`'s monitor lock.
- **Overriding `synchronized`:** The `synchronized` modifier is **not inherited**. If a subclass overrides a `synchronized` method without re-declaring `synchronized`, the override is **unsynchronized**.
- **Spurious Wakeups:** Always wait inside a `while (!condition)` loop, never a plain `if`.

### 2. Swing, AWT & Event Handling Quick Recall
- **AWT vs. Swing:** AWT uses heavyweight native OS peers (`Frame`, `Panel`, `Button`); Swing uses lightweight Java-drawn components (`JPanel`, `JButton`, `JLabel`) except top-level containers (`JFrame`, `JDialog`).
- **Custom Painting:** Override `paint(Graphics g)` in AWT; override `protected void paintComponent(Graphics g)` on `JPanel` in Swing (always call `super.paintComponent(g)` first) and trigger redraws with `repaint()`.
- **Default Layouts:**
  - `JFrame` / `Frame` / `Dialog` $\rightarrow$ `BorderLayout` (`CENTER` takes remaining space)
  - `JPanel` / `Panel` / `Applet` $\rightarrow$ `FlowLayout`
  - `GridLayout(r, c)` $\rightarrow$ uniform equal-sized cells
  - `CardLayout` $\rightarrow$ stacked wizard/tab views (`show`, `next`, `previous`)
  - `GridBagLayout` $\rightarrow$ flexible spanning with `GridBagConstraints`, `Insets`, `Dimension`
- **Delegation Event Model:** Event Source $\rightarrow$ Event Object $\rightarrow$ Registered Listener (`ActionListener`, `KeyListener`, `MouseListener`, `WindowListener`, `FocusListener`).
- **Adapters:** `MouseAdapter`, `KeyAdapter`, `WindowAdapter`, `FocusAdapter`, `MouseMotionAdapter` provide empty default implementations for multi-method listener interfaces. `ActionListener` has only 1 method (`actionPerformed`), so it has no adapter and supports lambdas.

### 3. Packages, `CLASSPATH`, Access Modifiers & Exceptions
- **Package & `CLASSPATH`:** `package` must be the first non-comment line; compile with `javac -d out ...` and run with `java -cp out ...`. Always include `.` in `CLASSPATH` if loading local classes.
- **`import pkg.*`** imports classes directly inside `pkg`, **not** subpackages.
- **Access Modifiers:**
  - `private`: same class only
  - `default` (package-private): same class + same package
  - `protected`: same class + same package + subclasses in **other** packages (via inheritance)
  - `public`: everywhere
- **Private Inheritance:** Java does **not** support C++-style `private` inheritance (`class B extends A` is always public `IS-A`). Use `private` composition (`HAS-A`) or a `private` inner class instead.
- **Exception Hierarchy:** `Throwable` splits into `Error` (unchecked fatal JVM errors like `OutOfMemoryError`, `StackOverflowError`) and `Exception` (checked compile-time exceptions like `IOException`, `SQLException` + unchecked `RuntimeException` subclasses like `NullPointerException`, `ArithmeticException`).
- **Catch Ordering & `finally`:** Specific `catch` blocks must come before general `catch (Exception e)`. `finally` always executes (even after `return` in `try`/`catch`) unless `System.exit()` is called or the JVM crashes. Prefer **try-with-resources** for `AutoCloseable` objects.

---

## Part B: Unit 4 Revision (Collections, JDBC, I/O Streams, Reflection & Java 9)

### 1. Collections Framework (`java.util`)
- **Core Interfaces:** `Collection<E>` (`List`, `Set`, `Queue`/`Deque`) vs. `Map<K, V>` (separate hierarchy).
- **`List` Implementations:**
  - `ArrayList`: $O(1)$ indexed random access, dynamic array, allows duplicates & `null`.
  - `LinkedList`: $O(1)$ ends insert/delete, doubly linked list, implements `List` + `Deque`.
  - `Vector`: legacy synchronized dynamic array (prefer `Collections.synchronizedList` or `CopyOnWriteArrayList`).
- **`Set` & `Map` Implementations:**
  - `HashSet` / `HashMap`: $O(1)$ average lookup, unordered, 1 `null` key/element allowed.
  - `LinkedHashSet` / `LinkedHashMap`: preserves insertion order (or access order for LRU).
  - `TreeSet` / `TreeMap`: $O(\log n)$ Red-Black tree, sorted, **no `null` keys/elements**.
  - `Hashtable` / `Properties`: legacy synchronized map, **no `null` keys or values**.
- **`equals()` and `hashCode()` Contract:**
  - `a.equals(b) == true` $\implies$ `a.hashCode() == b.hashCode()`.
  - Overriding `equals()` without `hashCode()` breaks `HashSet` and `HashMap` lookups/deduplication.
- **`Comparable` vs. `Comparator`:**
  - `Comparable<T>` (`compareTo(T)`) defines natural ordering inside the target class.
  - `Comparator<T>` (`compare(T, T)`) defines external/multiple orderings without modifying the target class.
- **Iterators:**
  - `Enumeration`: legacy (`Vector`, `Hashtable`), forward-only, read-only.
  - `Iterator`: all `Collection`s, forward-only, supports `remove()`, fail-fast (`ConcurrentModificationException`).
  - `ListIterator`: `List` only, bidirectional (`hasPrevious()`/`previous()`), supports `add()`, `set()`, `remove()`.
- **Generics & PECS:**
  - Compile-time type safety via **Type Erasure** at bytecode level.
  - **PECS:** Producer `extends` (`List<? extends Number>` for reading), Consumer `super` (`List<? super Integer>` for writing).

### 2. JDBC (`java.sql`)
- **4 Driver Types:**
  - Type 1: JDBC-ODBC Bridge (native, removed in Java 8)
  - Type 2: Native-API / Partly Java (needs vendor C/C++ client)
  - Type 3: Network Protocol / Middleware (3-tier)
  - Type 4: **Thin Driver (100% Pure Java)** — direct socket wire protocol, industry standard.
- **`Statement` vs. `PreparedStatement` vs. `CallableStatement`:**
  - `Statement`: uncompiled SQL strings, vulnerable to SQL injection.
  - `PreparedStatement`: precompiled with `?` placeholders, safe against SQL injection, supports `addBatch()` / `executeBatch()`.
  - `CallableStatement`: invokes stored procedures (`{call proc(?, ?)}`) and functions (`{? = call func(?)}`) using `registerOutParameter()`.
- **Execution Methods:** `executeQuery()` $\rightarrow$ `ResultSet` (`SELECT`); `executeUpdate()` $\rightarrow$ `int` (`INSERT`/`UPDATE`/`DELETE`/DDL); `execute()` $\rightarrow$ `boolean`.
- **Transactions:** `conn.setAutoCommit(false)` $\rightarrow$ `Savepoint` $\rightarrow$ `conn.commit()` / `conn.rollback()`.
- **Metadata:** `ResultSetMetaData` (columns/types of a query result) vs. `DatabaseMetaData` (DB engine, driver version, tables).

### 3. Java I/O Streams & `RandomAccessFile`
- **Byte Streams (`InputStream`/`OutputStream`)** vs. **Character Streams (`Reader`/`Writer`)**.
- **Decorator Pattern (`FilterInputStream`/`FilterOutputStream`):** Layer `BufferedInputStream` (8 KB buffer), `DataInputStream` (typed primitives: `readInt()`, `readUTF()` in exact write order), `PrintStream` (never throws `IOException`, uses `checkError()`).
- **`RandomAccessFile`:** Non-sequential read/write at arbitrary byte offsets using `seek(long pos)`, `getFilePointer()`, `length()`; modes `"r"`, `"rw"`, `"rws"`, `"rwd"`; implements both `DataInput` and `DataOutput`.

### 4. Reflection API & Java 9 Highlights
- **Obtaining `Class<?>`:** `Class.forName("...")`, `MyClass.class`, `obj.getClass()`.
- **Instantiation:** Prefer `clazz.getDeclaredConstructor(...).newInstance(...)` over deprecated `Class.newInstance()`.
- **Custom `javap`:** Inspect `Modifier.toString(c.getModifiers())`, `getDeclaredConstructors()`, `getDeclaredFields()`, `getDeclaredMethods()`.
- **Private Access:** `Method m = ...; m.setAccessible(true); m.invoke(target, args);`.
- **Java 9 Key Features:** JPMS (`module-info.java`), `jshell`, immutable factories (`List.of`, `Set.of`, `Map.of`), `private` interface methods, effectively-final try-with-resources (`try (br)`), diamond on anonymous classes, `Stream.takeWhile`/`dropWhile`, `Optional.ifPresentOrElse`, `ProcessHandle`, HTTP/2 client, Compact Strings (`byte[]` + coder).

---

## High-Yield Viva / Exam Questions (Quick Answers)

1. **Why is `wait()` in `Object` instead of `Thread`?**
   Because every Java object has an intrinsic monitor lock, and `wait()`/`notify()` operate on the **lock's** wait-set, not on a thread directly.
2. **What happens if `try` and `finally` both have a `return` statement?**
   `finally` runs before `try`'s return completes, so the `return` inside `finally` overrides the value returned from `try` (avoid returning from `finally` in production code!).
3. **Why does `HashSet` allow one `null` while `TreeSet` throws `NullPointerException`?**
   `HashSet` handles `null` by mapping it to bucket `0` without calling `hashCode()`, whereas `TreeSet` calls `compareTo()`/`compare()` on keys, which cannot compare `null` cleanly by default.
4. **Why is `PreparedStatement` faster and safer than `Statement`?**
   The DB precompiles and caches the SQL execution plan once, and parameter values are bound separately so malicious input cannot alter SQL syntax.
5. **What is the difference between `Class.forName()` and `ClassLoader.loadClass()`?**
   `Class.forName(name)` loads **and initializes** (runs `static` blocks of) the class by default (which is why JDBC drivers historically registered themselves via `static {}`), whereas `loadClass()` only loads without initializing until first active use.
