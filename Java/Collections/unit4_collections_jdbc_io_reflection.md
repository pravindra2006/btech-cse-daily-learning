# Java Programming: Unit 4 — Collections Framework, JDBC, I/O Streams, Reflection & Java 9

Related notes & code: [Unit 1 Notes (Basics & JVM)](../Basics/unit1_introduction_jvm_security.md) | [Unit 2 Notes (OOP & Applets)](../OOP/unit2_oops_inheritance_polymorphism.md) | [Unit 3 Notes (Threads, Swing, Packages & Exceptions)](../Notes/unit3_threads_swing_packages_exceptions.md) | [Unit 4 Demo Program](../Programs/Unit4CollectionsIoReflectionDemo.java)

---

## 1. Java Collections Framework (`java.util`)

### 1.1 Role and Importance of the Collection Framework
Before JDK 1.2, Java relied on ad-hoc classes (`Vector`, `Hashtable`, `Dictionary`, arrays) with inconsistent APIs. The **Java Collections Framework (JCF)** provides a unified, standardized architecture for storing and manipulating groups of objects:
1. **Reduces Programming Effort:** Ready-made dynamic data structures (`ArrayList`, `HashMap`, `TreeSet`, etc.) and algorithms (`sort`, `binarySearch`).
2. **Increases Performance & Quality:** Battle-tested, asymptotic-optimal implementations (dynamic arrays, hash tables, Red-Black trees).
3. **Interoperability & Polymorphism:** Coding to interfaces (`List<E>`, `Set<E>`, `Map<K, V>`) allows swapping implementations without rewriting business logic.
4. **Type Safety via Generics (Java 5+):** Catches invalid element types at **compile time** rather than throwing `ClassCastException` at runtime.

### 1.2 Hierarchy: `Collection` vs. `Map`

```mermaid
flowchart TB
    ITR["java.lang.Iterable&lt;E&gt;"] --> COL["java.util.Collection&lt;E&gt;"]

    COL --> LST["List&lt;E&gt;<br/>(Ordered, Duplicates Allowed, Indexed)"]
    COL --> SET["Set&lt;E&gt;<br/>(No Duplicates)"]
    COL --> QUE["Queue&lt;E&gt; / Deque&lt;E&gt;<br/>(FIFO / Double-Ended)"]

    LST --> AL["ArrayList"]
    LST --> LL["LinkedList (also Deque)"]
    LST --> VEC["Vector (Legacy Synchronized)"]
    VEC --> STK["Stack"]

    SET --> HS["HashSet"]
    HS --> LHS["LinkedHashSet"]
    SET --> SSET["SortedSet / NavigableSet"] --> TS["TreeSet"]

    MAP["java.util.Map&lt;K, V&gt;<br/>(Separate Hierarchy — Key-Value Pairs)"]
    MAP --> HM["HashMap"]
    HM --> LHM["LinkedHashMap"]
    MAP --> SMAP["SortedMap / NavigableMap"] --> TM["TreeMap"]
    MAP --> HT["Hashtable (Legacy Synchronized)"]
    HT --> PROP["Properties"]
```

### 1.3 `List` and `Set` Based Collections

| Interface / Class | Ordering | Duplicates | `null` Elements | Underlying Data Structure | Best For |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`ArrayList`** | Insertion order (indexed) | Allowed | Allowed | Resizable dynamic array | Fast $O(1)$ random access; iteration |
| **`LinkedList`** | Insertion order | Allowed | Allowed | Doubly linked list | Frequent $O(1)$ head/tail insert/delete (`Deque`) |
| **`Vector`** | Insertion order | Allowed | Allowed | Synchronized resizable array | Legacy thread-safe list (prefer `CopyOnWriteArrayList`) |
| **`HashSet`** | Unordered (hash-based) | **Not allowed** | 1 `null` allowed | Backed by `HashMap` | Fast $O(1)$ average lookup & deduplication |
| **`LinkedHashSet`** | Insertion order | **Not allowed** | 1 `null` allowed | Hash table + doubly linked list | Unique elements preserving insertion order |
| **`TreeSet`** | Sorted (natural / `Comparator`) | **Not allowed** | **Not allowed** (`NullPointerException`) | Red-Black Tree (`TreeMap`) | Sorted unique set, range queries (`headSet`, `subSet`) |

### 1.4 `Iterator`, `ListIterator` & `Enumeration`

#### `Iterator<E>` vs. `ListIterator<E>`
- **`Iterator<E>`** (works on any `Collection` — `List`, `Set`, `Queue`):
  - Forward-only traversal: `hasNext()`, `next()`, `remove()`.
  - **Fail-Fast:** Structural modification of the collection outside `iterator.remove()` throws `ConcurrentModificationException` via internal `modCount` tracking.
- **`ListIterator<E>`** (only for `List` via `list.listIterator()`):
  - **Bidirectional** traversal: `hasNext()`, `next()`, `hasPrevious()`, `previous()`.
  - Index inspection: `nextIndex()`, `previousIndex()`.
  - Safe mutation during iteration: `remove()`, `set(E)`, `add(E)`.

#### Difference Between `Enumeration` and `Iterator`

| Aspect | `Enumeration` (JDK 1.0) | `Iterator` (JDK 1.2+) |
| :--- | :--- | :--- |
| **Applies To** | Legacy classes (`Vector`, `Hashtable`, `Properties`) | All `Collection` classes (`List`, `Set`, `Queue`) |
| **Methods** | `hasMoreElements()`, `nextElement()` | `hasNext()`, `next()`, `remove()` |
| **Modification** | Read-only (cannot remove elements) | Supports safe element removal via `remove()` |
| **Fail-Fast Behavior** | Generally not fail-fast | Fail-fast (`ConcurrentModificationException`) |

### 1.5 Maps (`java.util.Map<K, V>`)
A `Map` stores unique **keys** mapped to **values** (does **not** extend `Collection`).
- **`HashMap`:** $O(1)$ average `put`/`get`; allows 1 `null` key and multiple `null` values; unordered.
- **`LinkedHashMap`:** Maintains insertion order (or access order for LRU caches).
- **`TreeMap`:** Red-Black Tree ($O(\log n)$); keys sorted by natural order or `Comparator`; no `null` keys.
- **`Hashtable`:** Legacy synchronized map; **no `null` keys or `null` values**.
- **Iterating a Map:**
  ```java
  for (Map.Entry<String, Integer> entry : scores.entrySet()) {
      System.out.println(entry.getKey() + " -> " + entry.getValue());
  }
  ```

### 1.6 Searching Elements in a `List`
1. **Linear Search ($O(n)$):**
   - `list.contains(target)` — returns `boolean` using `equals()`.
   - `list.indexOf(target)` / `list.lastIndexOf(target)` — returns index or `-1`.
2. **Binary Search ($O(\log n)$):**
   - `Collections.binarySearch(sortedList, key)` (or with a `Comparator`).
   - *Requirement:* List **must be sorted** beforehand; otherwise the result is undefined. Returns `(-(insertionPoint) - 1)` if not found.

### 1.7 Hash-Based vs. Tree-Based Collections & Role of `equals()` and `hashCode()`

| Dimension | Hash-Based (`HashSet`, `HashMap`) | Tree-Based (`TreeSet`, `TreeMap`) |
| :--- | :--- | :--- |
| **Mechanism** | `hashCode()` maps key to bucket array; `equals()` resolves collisions. (Java 8+ converts bucket chains $\ge 8$ nodes to balanced trees when table $\ge 64$.) | Balanced **Red-Black Tree** using `Comparable.compareTo()` or `Comparator.compare()`. |
| **Time Complexity** | $O(1)$ average for `add`, `get`, `remove` | $O(\log n)$ guaranteed for `add`, `get`, `remove` |
| **Default Load Factor** | `0.75` (initial capacity `16`, resizes $2\times$ at `12` entries) | N/A (node-based tree) |
| **Ordering** | None | Sorted ascending or custom order |

#### The `equals()` and `hashCode()` Contract
When using custom objects (`Student`, `Employee`) as keys in a `HashMap` or elements in a `HashSet`:
1. **Consistency:** `a.equals(b) == true` **MUST** imply `a.hashCode() == b.hashCode()`.
2. **Unequal objects** *may* share a hash code (collision), though distinct hashes improve performance.
3. **Why both must be overridden together:** If you override `equals()` without overriding `hashCode()`, two logically equal objects inherit different `Object.hashCode()` memory-derived integers, land in **different buckets**, and `HashSet`/`HashMap` treats them as duplicates/missing keys!

```java
class StudentKey {
    private final int id;
    private final String dept;

    StudentKey(int id, String dept) { this.id = id; this.dept = dept; }

    @Override
    public boolean equals(Object o) {
        if (this == o) return true;
        if (!(o instanceof StudentKey other)) return false;
        return id == other.id && Objects.equals(dept, other.dept);
    }

    @Override
    public int hashCode() {
        return Objects.hash(id, dept);
    }
}
```

### 1.8 `Comparable` vs. `Comparator`

| Feature | `java.lang.Comparable<T>` | `java.util.Comparator<T>` |
| :--- | :--- | :--- |
| **Purpose** | Defines the **single natural ordering** inside the class | Defines **external / multiple custom orderings** |
| **Method** | `int compareTo(T other)` | `int compare(T o1, T o2)` |
| **Modifies Target Class?** | Yes (target class implements `Comparable<T>`) | No (separate class, anonymous class, or lambda) |
| **Usage** | `Collections.sort(list)` | `list.sort(Comparator.comparing(Student::getGpa).reversed())` |

### 1.9 Thread Safety and `Vector`
- `Vector` and `Hashtable` synchronize **every individual method**, which adds lock overhead in single-threaded code and still does **not** make compound operations (like *check-then-act*: `if (!v.contains(x)) v.add(x);`) atomic without external synchronization.
- **Alternatives:**
  - `Collections.synchronizedList(new ArrayList<>())` / `Collections.synchronizedMap(...)` (must synchronize manually during iteration!).
  - **`java.util.concurrent` (Recommended):** `ConcurrentHashMap` (bucket/CAS locking), `CopyOnWriteArrayList` (read-heavy safe iteration).

### 1.10 Type Safety and Generics
- Before Java 5, collections held raw `Object` references, requiring manual casts and risking runtime `ClassCastException`.
- **Generics (`<T>`)** enforce compile-time type safety: `List<String> names = new ArrayList<>();`.
- **Bounded Type Parameters:** `<T extends Number>` restricts `T` to `Number` subclasses.
- **Wildcards:**
  - `<?>` — unbounded wildcard (read as `Object`).
  - `<? extends Number>` — **Upper-bounded** (Producer: safe to *read* `Number`, cannot *add* except `null`).
  - `<? super Integer>` — **Lower-bounded** (Consumer: safe to *add* `Integer`, reads as `Object`).
  - Remember **PECS**: *Producer `extends`, Consumer `super`*.
- **Type Erasure:** Generic type parameters exist at compile time and are erased to their bounds (`Object` or upper bound) in bytecode for backward compatibility.

### 1.11 Common Algorithms & `java.util.Collections` Class
`Collections` is a utility class containing static methods operating on collections:
- **Sorting & Shuffling:** `Collections.sort(list)`, `Collections.sort(list, comp)`, `Collections.reverse(list)`, `Collections.shuffle(list)`.
- **Searching & Stats:** `Collections.binarySearch(list, key)`, `Collections.min(col)`, `Collections.max(col)`, `Collections.frequency(col, obj)`, `Collections.disjoint(c1, c2)`.
- **Modification / Copy:** `Collections.fill(list, obj)`, `Collections.copy(dest, src)`, `Collections.swap(list, i, j)`.
- **Wrappers:** `Collections.unmodifiableList(list)`, `Collections.synchronizedList(list)`, `Collections.emptyList()`.

### 1.12 Managing `.properties` Files with `Properties`
`java.util.Properties` extends `Hashtable<Object, Object>` and stores String key–value pairs for externalized configuration (DB credentials, app settings):
```java
Properties props = new Properties();
try (InputStream in = new FileInputStream("config.properties")) {
    props.load(in);
}
String url = props.getProperty("db.url", "jdbc:mysql://localhost:3306/app");
props.setProperty("app.env", "production");
try (OutputStream out = new FileOutputStream("config.properties")) {
    props.store(out, "Updated configuration");
}
```

---

## 2. Database Connectivity Using JDBC (`java.sql` & `javax.sql`)

### 2.1 Overview of Native & ODBC Drivers vs. JDBC
- **Native Database Drivers:** C/C++ vendor-specific APIs (e.g., Oracle OCI, MySQL C client). Fast, but tightly coupled to one vendor and OS.
- **ODBC (Open Database Connectivity):** Microsoft's C-based standard API allowing applications to talk to different RDBMSs via ODBC drivers. Because ODBC is native C (platform-dependent pointers), pure Java code couldn't call it directly without native JNI bridges.
- **JDBC (Java Database Connectivity):** A pure-Java standard API (`java.sql.*`) providing database-independent connectivity across MySQL, PostgreSQL, Oracle, SQLite, etc.

```mermaid
flowchart LR
    APP["Java Application"] --> API["JDBC API<br/>(java.sql.*)"]
    API --> DM["DriverManager"]
    DM --> DRV["Vendor JDBC Driver<br/>(MySQL / PostgreSQL / Oracle)"]
    DRV --> DB[("Relational Database")]
```

### 2.2 Types of JDBC Drivers

| Driver Type | Name | How It Works | Pros & Cons |
| :--- | :--- | :--- | :--- |
| **Type 1** | **JDBC-ODBC Bridge** | Translates JDBC calls to ODBC calls using native C library | Easy prototype setup; slow, platform-dependent, **removed in Java 8** |
| **Type 2** | **Native-API / Partly Java** | Converts JDBC calls to vendor's native C/C++ client API | Faster than Type 1; requires native DB client installed on every machine |
| **Type 3** | **Network Protocol (Middleware)** | Pure Java client sends calls to a middleware server, which translates to DB protocol | 100% Java client, flexible routing; requires extra middleware tier |
| **Type 4** | **Thin Driver (Pure Java)** | Direct Pure-Java socket communication using DB vendor's wire protocol | **Fastest, platform-independent, zero native libs — industry standard** |

### 2.3 Usage of Drivers & Properties-Based Connection Factory
- **JDBC URL Format:** `jdbc:<subprotocol>:<subname>` (e.g., `jdbc:mysql://localhost:3306/campus`, `jdbc:postgresql://localhost:5432/campus`, `jdbc:sqlite:campus.db`).
- **Driver Loading:**
  - Pre-JDBC 4.0: `Class.forName("com.mysql.cj.jdbc.Driver");`
  - **JDBC 4.0+ (Java 6+):** Automatic discovery via `META-INF/services/java.sql.Driver` (SPI) when the driver JAR is on `CLASSPATH`.

#### Properties-Based Connection Factory Pattern
Separates credentials from Java source code using `db.properties` and a reusable factory class:
```java
public final class ConnectionFactory {
    private static final Properties PROPS = new Properties();

    static {
        try (InputStream in = ConnectionFactory.class
                .getClassLoader().getResourceAsStream("db.properties")) {
            if (in == null) throw new IllegalStateException("db.properties not found");
            PROPS.load(in);
            // Optional for legacy drivers: Class.forName(PROPS.getProperty("db.driver"));
        } catch (Exception e) {
            throw new ExceptionInInitializerError(e);
        }
    }

    public static Connection getConnection() throws SQLException {
        return DriverManager.getConnection(
                PROPS.getProperty("db.url"),
                PROPS.getProperty("db.user"),
                PROPS.getProperty("db.password")
        );
    }
}
```

### 2.4 Basic CRUD Operations (`INSERT`, `UPDATE`, `DELETE`, `SELECT`)

| Method on `Statement` / `PreparedStatement` | SQL Types | Return Value |
| :--- | :--- | :--- |
| `executeQuery()` | `SELECT` | `ResultSet` (cursor over rows) |
| `executeUpdate()` | `INSERT`, `UPDATE`, `DELETE`, DDL (`CREATE TABLE`) | `int` (number of affected rows, or `0` for DDL) |
| `execute()` | Any SQL (dynamic/unknown or multiple results) | `boolean` (`true` if first result is a `ResultSet`, `false` if update count) |

### 2.5 `Statement` vs. `PreparedStatement`

| Feature | `Statement` | `PreparedStatement` (Subclass of `Statement`) |
| :--- | :--- | :--- |
| **SQL Compilation** | Compiled by DB on **every execution** | **Precompiled** once; DB caches execution plan |
| **Parameters** | Concatenated strings (`"WHERE id=" + id`) | Positional placeholders `?` (`setInt(1, id)`, `setString(2, name)`) |
| **SQL Injection** | **Vulnerable** to SQL injection attacks | **Safe** (parameters bound as data, never parsed as SQL syntax) |
| **Use Case** | One-off DDL (`CREATE TABLE`) | Repeated CRUD queries with user input |

```java
String sql = "INSERT INTO students(roll_no, name, cgpa) VALUES (?, ?, ?)";
try (Connection conn = ConnectionFactory.getConnection();
     PreparedStatement ps = conn.prepareStatement(sql)) {
    ps.setInt(1, 101);        // 1-based parameter index
    ps.setString(2, "Aarav");
    ps.setDouble(3, 9.15);
    int rows = ps.executeUpdate();
}

String selectSql = "SELECT roll_no, name, cgpa FROM students WHERE cgpa >= ?";
try (PreparedStatement ps = conn.prepareStatement(selectSql)) {
    ps.setDouble(1, 8.5);
    try (ResultSet rs = ps.executeQuery()) {
        while (rs.next()) {
            System.out.printf("%d | %s | %.2f%n",
                    rs.getInt("roll_no"), rs.getString("name"), rs.getDouble("cgpa"));
        }
    }
}
```

### 2.6 `CallableStatement` & PL/SQL Stored Procedures / Functions

#### Sample PL/SQL Stored Procedure & Function (Oracle/MySQL style)
```sql
-- Stored Procedure with IN and OUT parameters
CREATE OR REPLACE PROCEDURE get_student_name (
    p_roll IN NUMBER,
    p_name OUT VARCHAR2
) AS
BEGIN
    SELECT name INTO p_name FROM students WHERE roll_no = p_roll;
END;
/

-- Stored Function returning a value
CREATE OR REPLACE FUNCTION calc_bonus (p_salary IN NUMBER)
RETURN NUMBER AS
BEGIN
    RETURN p_salary * 0.10;
END;
/
```

#### Executing Procedures and Functions in JDBC
```java
// 1. Calling Stored Procedure: {call proc_name(?, ?)}
try (CallableStatement cs = conn.prepareCall("{call get_student_name(?, ?)}")) {
    cs.setInt(1, 101);                         // IN parameter
    cs.registerOutParameter(2, Types.VARCHAR); // OUT parameter
    cs.execute();
    String name = cs.getString(2);
}

// 2. Calling Stored Function: {? = call func_name(?)}
try (CallableStatement cs = conn.prepareCall("{? = call calc_bonus(?)}")) {
    cs.registerOutParameter(1, Types.DOUBLE);  // Return value at index 1
    cs.setDouble(2, 50000.0);                  // IN parameter at index 2
    cs.execute();
    double bonus = cs.getDouble(1);
}
```

### 2.7 Batch Updation & Transactions

#### Batch Updation
Groups multiple `INSERT`/`UPDATE`/`DELETE` operations into a single network round-trip:
```java
try (PreparedStatement ps = conn.prepareStatement("INSERT INTO logs(msg) VALUES (?)")) {
    for (int i = 1; i <= 1000; i++) {
        ps.setString(1, "Event #" + i);
        ps.addBatch();
        if (i % 250 == 0) ps.executeBatch();
    }
    int[] counts = ps.executeBatch(); // Returns affected counts per command
}
```

#### Transacting Queries (ACID Atomicity)
By default, JDBC runs with **`autoCommit = true`** (every statement commits immediately). For multi-step atomic operations (e.g., bank transfer):
```java
conn.setAutoCommit(false); // Begin transaction
Savepoint sp = null;
try {
    debit(conn, fromAcc, 5000);
    sp = conn.setSavepoint("AfterDebit"); // Optional partial rollback point
    credit(conn, toAcc, 5000);
    conn.commit(); // Make all changes permanent
} catch (SQLException e) {
    if (sp != null) conn.rollback(sp); else conn.rollback();
    throw e;
} finally {
    conn.setAutoCommit(true);
}
```

### 2.8 Programmatic Initialization of Database
Instead of manual DB setup scripts, an application can initialize schema tables and seed data at startup using DDL over `Statement` (`CREATE TABLE IF NOT EXISTS ...`) inside a bootstrap helper or SQL script runner.

### 2.9 `ResultSetMetaData` & `DatabaseMetaData`
- **`ResultSetMetaData`** (describes columns of a dynamic `ResultSet`):
  ```java
  ResultSetMetaData rsmd = rs.getMetaData();
  int cols = rsmd.getColumnCount();
  for (int i = 1; i <= cols; i++) {
      System.out.println(rsmd.getColumnName(i) + " : " + rsmd.getColumnTypeName(i));
  }
  ```
- **`DatabaseMetaData`** (describes the database engine, driver, and catalog schema):
  ```java
  DatabaseMetaData dbmd = conn.getMetaData();
  System.out.println("DB: " + dbmd.getDatabaseProductName() + " " + dbmd.getDatabaseProductVersion());
  System.out.println("Driver: " + dbmd.getDriverName() + " | Transactions: " + dbmd.supportsTransactions());
  try (ResultSet tables = dbmd.getTables(null, null, "%", new String[]{"TABLE"})) {
      while (tables.next()) System.out.println("Table: " + tables.getString("TABLE_NAME"));
  }
  ```

---

## 3. Java I/O Streams & `RandomAccessFile` (`java.io`)

Java models I/O as a sequential flow of data (**streams**):

| Stream Category | Base Abstract Classes | Unit | Common Classes | Use Case |
| :--- | :--- | :--- | :--- | :--- |
| **Byte Streams** | `InputStream`, `OutputStream` | 8-bit bytes | `FileInputStream`, `FileOutputStream`, `ByteArrayInputStream` | Binary files (images, PDFs, audio, `.class` files) |
| **Character Streams** | `Reader`, `Writer` | 16-bit Unicode chars | `FileReader`, `FileWriter`, `InputStreamReader`, `OutputStreamWriter` | Text files (UTF-8, logs, CSV, JSON) |
| **Standard Streams** | `InputStream` / `PrintStream` | Bytes / Text | `System.in`, `System.out`, `System.err` | Console I/O |

### 3.1 Stream Filters (Decorator Pattern)
**Filter streams** (`FilterInputStream`, `FilterOutputStream`, `FilterReader`, `FilterWriter`) wrap an underlying stream to layer extra capabilities (buffering, primitive parsing, checksums, compression) transparently:
```java
DataInputStream dis = new DataInputStream(
        new BufferedInputStream(
                new FileInputStream("records.bin")));
```

### 3.2 Buffered Streams
Unbuffered file streams perform an expensive **OS system call on every byte/character**. Buffered wrappers maintain an in-memory buffer (default **8 KB**) to read/write chunks in bulk:
- **Byte:** `BufferedInputStream`, `BufferedOutputStream`.
- **Character:** `BufferedReader` (adds **`readLine()`**), `BufferedWriter` (adds **`newLine()`**).

### 3.3 `DataInputStream` & `DataOutputStream`
Used for **machine-independent binary I/O** of Java primitive types and UTF strings:
- `DataOutputStream`: `writeInt()`, `writeDouble()`, `writeBoolean()`, `writeUTF(String)`.
- `DataInputStream`: `readInt()`, `readDouble()`, `readBoolean()`, `readUTF()` *(must read in the exact order written!)*.

### 3.4 `PrintStream`
- Wraps an `OutputStream` (`System.out` and `System.err` are `PrintStream` instances) to format human-readable output: `print()`, `println()`, `printf()`, `format()`.
- **Key behavior:** Never throws `IOException` from print methods; instead sets an internal error flag testable via `checkError()`. Supports optional auto-flush on newline. *(For character-encoding-aware text output, `PrintWriter` is preferred over `PrintStream`.)*

### 3.5 `RandomAccessFile`
Unlike sequential streams (read-only OR write-only from start to finish), **`java.io.RandomAccessFile`** treats a file as a large byte array supporting **both reading and writing at any arbitrary byte offset** via a movable **file pointer**:
- Implements both `DataInput` and `DataOutput` (`readInt()`, `writeUTF()`, etc.).
- **Modes:** `"r"` (read-only), `"rw"` (read/write), `"rws"` (sync content + metadata), `"rwd"` (sync content).
- **Key Methods:** `seek(long pos)`, `getFilePointer()`, `length()`, `skipBytes(int n)`.

```java
try (RandomAccessFile raf = new RandomAccessFile("scores.dat", "rw")) {
    raf.writeInt(100);          // Bytes 0..3
    raf.writeInt(200);          // Bytes 4..7
    raf.seek(4);                // Jump directly to second integer
    raf.writeInt(999);          // Overwrite 200 in-place
    raf.seek(0);
    System.out.println(raf.readInt() + ", " + raf.readInt()); // 100, 999
}
```

---

## 4. Reflection API & Java 9 Features

### 4.1 Reflection API (`java.lang.Class` & `java.lang.reflect.*`)
**Reflection** allows a running Java program to inspect and dynamically manipulate classes, interfaces, constructors, fields, and methods at **runtime** without knowing their names at compile time (used heavily by Spring, Hibernate, JUnit, Jackson).

#### Three Ways to Obtain a `Class<?>` Object
1. `Class<?> c1 = Class.forName("java.util.ArrayList");` (dynamic by string name)
2. `Class<?> c2 = Student.class;` (class literal)
3. `Class<?> c3 = obj.getClass();` (from existing instance)

Core metadata classes in `java.lang.reflect`: `Field`, `Method`, `Constructor`, `Modifier`, `Parameter`.

### 4.2 `newInstance()` Method: Legacy vs. Modern
- **`Class.newInstance()` (Deprecated since Java 9):** Only invokes the no-arg constructor and dangerously bypasses compile-time checked-exception checking by throwing checked exceptions directly.
- **`Constructor.newInstance(...)` (Recommended):**
  ```java
  Class<?> clazz = Class.forName("java.lang.StringBuilder");
  Constructor<?> ctor = clazz.getDeclaredConstructor(String.class);
  Object sb = ctor.newInstance("Hello Reflection");
  ```
  Supports parameterized constructors and wraps thrown constructor exceptions cleanly in `InvocationTargetException`.

### 4.3 `javap` Tool & Creating a Custom `javap` Tool
**`javap`** is the JDK's class file disassembler CLI:
- `javap java.lang.String` — prints public/protected constructors, fields, and methods.
- `javap -p MyClass` — includes **`private`** members.
- `javap -c MyClass` — prints **JVM bytecode** instructions.
- `javap -v MyClass` — verbose output (constant pool, stack size, flags).

#### Creating a Custom `javap` Using Reflection
```java
Class<?> c = Class.forName(className);
System.out.println("Class: " + Modifier.toString(c.getModifiers()) + " " + c.getName());
for (Constructor<?> ctor : c.getDeclaredConstructors()) System.out.println("  " + ctor);
for (Field f : c.getDeclaredFields()) System.out.println("  " + f);
for (Method m : c.getDeclaredMethods()) System.out.println("  " + m);
```

### 4.4 Creating an Applet Viewer (Reflection + AWT)
Standard JDK `appletviewer` reads an HTML file, extracts `<applet code="MyApplet" width="400" height="300">`, and hosts the applet inside a standalone AWT `Frame` instead of a browser:
1. Parse the `code`, `width`, and `height` attributes from the `.html` file.
2. Load the applet dynamically using Reflection:
   ```java
   Class<?> appletClass = Class.forName(className);
   Applet applet = (Applet) appletClass.getDeclaredConstructor().newInstance();
   ```
3. Attach an `AppletStub` (supplying `<param>` values & document base), embed `applet` into a `Frame` sized `(width, height)`, add a `WindowListener` to call `applet.stop()` and `applet.destroy()` on close, and invoke `applet.init()` followed by `applet.start()`.

### 4.5 Calling a `private` Method Using Reflection
By bypassing Java access checks with **`setAccessible(true)`**:
```java
SecretBox box = new SecretBox();
Method m = SecretBox.class.getDeclaredMethod("secretFormula", int.class);
m.setAccessible(true); // Bypasses private access check
Object result = m.invoke(box, 7);
```
*(Note: In Java 9+, strong module encapsulation prevents `setAccessible(true)` on internal JDK classes unless `--add-opens` is passed on the command line.)*

### 4.6 Key Features of Java 9 (JDK 9, September 2017)

| Feature | Summary & Example |
| :--- | :--- |
| **1. Java Platform Module System (JPMS / Project Jigsaw)** | Modularized the monolithic JDK (`rt.jar` replaced by `jmods`). Modules declare dependencies via `module-info.java` (`requires`, `exports`), enabling smaller custom runtimes (`jlink`) and strong encapsulation. |
| **2. JShell (Interactive REPL)** | Official Read-Eval-Print-Loop CLI (`jshell`) to evaluate Java expressions, variables, and methods interactively without writing `public static void main`. |
| **3. Immutable Collection Factory Methods** | Concise creation of unmodifiable collections: `List.of("A", "B")`, `Set.of(1, 2, 3)`, `Map.of("k1", 1, "k2", 2)` (disallow `null` elements/keys). |
| **4. `private` Methods in Interfaces** | Interfaces can define `private` and `private static` helper methods to share code across `default` methods without exposing internals. |
| **5. Try-With-Resources Enhancement** | Effectively final variables declared before `try` can be passed directly: `BufferedReader br = ...; try (br) { ... }`. |
| **6. Diamond Operator with Anonymous Inner Classes** | `Handler<String> h = new Handler<>() { ... };` now compiles cleanly. |
| **7. Stream API & `Optional` Enhancements** | `Stream.takeWhile()`, `Stream.dropWhile()`, `Stream.ofNullable()`, `Stream.iterate(seed, hasNext, next)`, `Optional.ifPresentOrElse()`, `Optional.or()`. |
| **8. `ProcessHandle` API & HTTP/2 Client** | Native OS process inspection (`ProcessHandle.current().pid()`, `info()`) and incubated modern `HttpClient` supporting HTTP/2 & WebSockets (standardized in Java 11). |
| **9. Multi-Release JARs & Compact Strings** | Single JAR can bundle version-specific `.class` files (`META-INF/versions/9/`); `String` switched from `char[]` (2 bytes/char) to `byte[]` + coder flag, cutting ASCII heap usage roughly in half. |

---

## Quick Exam Revision Checklist (Unit 4)
1. `ArrayList` = dynamic array ($O(1)$ get); `LinkedList` = doubly linked list; `HashSet` = $O(1)$ unique; `TreeSet` = $O(\log n)$ sorted unique.
2. Always override **both** `equals()` and `hashCode()` together for `HashSet`/`HashMap` keys.
3. `Comparable` (`compareTo`) = natural order inside class; `Comparator` (`compare`) = external/multiple orders.
4. `Enumeration` is legacy & read-only; `Iterator` supports `remove()` & fail-fast; `ListIterator` is bidirectional.
5. JDBC Type 4 (Thin Pure-Java) is the standard driver; `PreparedStatement` prevents SQL injection and supports precompilation.
6. `CallableStatement` executes stored procedures (`{call p(?,?)}`) and functions (`{? = call f(?)}`) with `registerOutParameter()`.
7. `RandomAccessFile` supports non-sequential read/write via `seek(pos)` and implements both `DataInput` & `DataOutput`.
8. `Constructor.newInstance()` replaces deprecated `Class.newInstance()`; `setAccessible(true)` invokes `private` methods via Reflection.
9. Java 9 highlights: JPMS (`module-info.java`), `jshell`, `List.of`/`Set.of`/`Map.of`, `private` interface methods, enhanced try-with-resources, and Compact Strings.
