# Java Programming: Unit 3 — Multithreading, Swing & AWT, Packages & Scopes, Exception Handling

Related notes & code: [Unit 1 Notes (Basics & JVM)](../Basics/unit1_introduction_jvm_security.md) | [Unit 2 Notes (OOP & Applets)](../OOP/unit2_oops_inheritance_polymorphism.md) | [Unit 4 Notes (Collections, JDBC, I/O & Reflection)](../Collections/unit4_collections_jdbc_io_reflection.md) | [Unit 3 Demo Program](../Programs/Unit3ThreadsExceptionsDemo.java) | [Unit 3 Swing Demo](../Programs/Unit3SwingEventsDemo.java)

---

## 1. Multithreading (`java.lang.Thread` & `Runnable`)

**Multithreading** is Java's built-in capability to execute multiple lightweight sub-processes (**threads**) concurrently within a single process. Every thread shares the process's **Heap** and **Method Area**, while maintaining its own **JVM Stack** and **Program Counter (PC) Register**.

### 1.1 Creating Threads: `Thread` Class vs. `Runnable` Interface

Java provides two primary ways to define a thread's task (`run()`):

#### Method 1: Extending `java.lang.Thread`
```java
class DownloadTask extends Thread {
    @Override
    public void run() {
        System.out.println("Running in: " + Thread.currentThread().getName());
    }
}

DownloadTask t1 = new DownloadTask();
t1.setName("Downloader-1");
t1.start(); // Allocates new call stack & schedules run()
```

#### Method 2: Implementing `java.lang.Runnable` (Preferred)
```java
class UploadTask implements Runnable {
    @Override
    public void run() {
        System.out.println("Uploading via: " + Thread.currentThread().getName());
    }
}

Thread t2 = new Thread(new UploadTask(), "Uploader-1");
t2.start();

// Using Lambda (since Runnable is a @FunctionalInterface in Java 8+)
Thread t3 = new Thread(() -> System.out.println("Lambda thread"), "Worker-Lambda");
t3.start();
```

| Aspect | Extending `Thread` | Implementing `Runnable` |
| :--- | :--- | :--- |
| **Inheritance** | Consumes your single `extends` slot (cannot extend another class) | Class can still `extends` another base class and `implements` other interfaces |
| **Design (OOP)** | Mixes task logic with thread management | Clean separation: `Runnable` = task, `Thread` = execution worker |
| **Sharing State** | Each `Thread` subclass object is a separate task | Multiple `Thread` instances can share the **same** `Runnable` object |
| **Executor Support** | Not suited for thread pools directly | Directly accepted by `ExecutorService`, `ThreadPoolExecutor`, and lambdas |

### 1.2 Starting Threads: Why `start()` Instead of `run()`?
- Calling **`t.start()`**:
  1. Registers the thread with the OS/JVM Thread Scheduler.
  2. Allocates a **new JVM Call Stack** for that thread.
  3. Changes state from `NEW` to `RUNNABLE` and invokes `run()` asynchronously on the new stack.
- Calling **`t.run()` directly**: Executes `run()` as an ordinary synchronous method on the **caller's stack** (e.g., `main` thread) — **no new thread is created**.
- Calling `t.start()` twice on the same `Thread` object throws `IllegalThreadStateException`.

### 1.3 Thread Priority
Every thread has an integer priority between **1** and **10** used as a scheduling hint by the JVM/OS thread scheduler:
- `Thread.MIN_PRIORITY` = `1`
- `Thread.NORM_PRIORITY` = `5` (default; child threads inherit parent's priority)
- `Thread.MAX_PRIORITY` = `10`
- Methods: `t.setPriority(int newPriority)` (throws `IllegalArgumentException` if outside `1..10`) and `t.getPriority()`.
- *Note:* Thread priority is **platform-dependent**; OS schedulers may treat it only as a hint and do not guarantee strict execution order.

### 1.4 Thread Life Cycle & Blocked States (`Thread.State`)

```mermaid
stateDiagram-v2
    [*] --> NEW: new Thread()
    NEW --> RUNNABLE: start()
    RUNNABLE --> TERMINATED: run() finishes / uncaught exception
    RUNNABLE --> BLOCKED: Waiting to acquire synchronized monitor lock
    BLOCKED --> RUNNABLE: Monitor lock acquired
    RUNNABLE --> WAITING: wait() / join() / LockSupport.park()
    WAITING --> RUNNABLE: notify() / notifyAll() / target thread terminates
    RUNNABLE --> TIMED_WAITING: sleep(ms) / wait(ms) / join(ms)
    TIMED_WAITING --> RUNNABLE: Timeout expires or notify()
```

| State (`Thread.State`) | Meaning & How a Thread Enters It | How It Leaves |
| :--- | :--- | :--- |
| **`NEW`** | Thread object instantiated, `start()` not yet called | `t.start()` |
| **`RUNNABLE`** | Ready to run or currently executing on CPU | `sleep()`, `wait()`, I/O wait, lock contention, or `run()` ends |
| **`BLOCKED`** | Blocked waiting to enter a `synchronized` block/method because another thread holds the monitor lock | Current owner exits `synchronized` block and scheduler grants lock |
| **`WAITING`** | Waiting indefinitely for another thread (`obj.wait()`, `t.join()`, `LockSupport.park()`) | `obj.notify()`, `obj.notifyAll()`, or `t` finishes |
| **`TIMED_WAITING`** | Waiting for a bounded duration (`Thread.sleep(ms)`, `obj.wait(ms)`, `t.join(ms)`) | Duration elapses or `notify()`/`interrupt()` occurs |
| **`TERMINATED`** | `run()` completed normally or terminated due to uncaught exception | Cannot be restarted |

*(Note: A thread blocked on synchronous I/O like `InputStream.read()` stays in `RUNNABLE` at the JVM level while the OS suspends the native thread until data arrives.)*

---

## 2. Thread Synchronization & Inter-Thread Communication

When multiple threads read and write shared mutable state concurrently without coordination, **race conditions** (lost updates, inconsistent reads) occur.

### 2.1 Monitor Locks & `synchronized`

Every Java object has an intrinsic lock called a **Monitor**. Only **one thread** can hold an object's monitor at a time.

#### A. Synchronizing Threads via `synchronized` Methods
- **Instance `synchronized` method:** Acquires the monitor lock on **`this`** (the current object instance).
  ```java
  class Counter {
      private int count = 0;

      public synchronized void increment() {
          count++; // Read-modify-write protected by 'this' monitor
      }

      public synchronized int getCount() {
          return count;
      }
  }
  ```
- **Static `synchronized` method:** Acquires the monitor lock on the **`Class` object** (`Counter.class`), protecting static shared data across all instances.

#### B. Synchronized Code Block
Synchronizing an entire method can reduce concurrency if only a small critical section accesses shared state. A **synchronized block** locks only the critical section using an explicit lock object:
```java
class BankVault {
    private double balance = 1000.0;
    private final Object lock = new Object(); // Dedicated private lock object

    public void deposit(double amount) {
        // Non-critical logging / validation can run concurrently
        synchronized (lock) {
            balance += amount;
        }
    }
}
```

#### C. Overriding `synchronized` Methods
> [!IMPORTANT]
> The `synchronized` modifier is **NOT inherited** as part of a method's signature in Java!
> If a subclass overrides a `synchronized` method without adding `synchronized`, the overriding method is **unsynchronized**.

```java
class BaseAccount {
    public synchronized void process() {
        // Thread-safe in BaseAccount
    }
}

class UnsafeChildAccount extends BaseAccount {
    @Override
    public void process() { // NOT synchronized! Race condition if accessed concurrently
        super.process();    // super.process() acquires lock only during super call
    }
}

class SafeChildAccount extends BaseAccount {
    @Override
    public synchronized void process() { // Explicitly re-declared synchronized
        super.process();
    }
}
```

### 2.2 Thread Communication: `wait()`, `notify()`, and `notifyAll()`

Instead of wasteful busy-waiting (`while (!ready) {}`), threads coordinate inside a monitor using three methods defined on **`java.lang.Object`** (not `Thread`, because every object has a monitor):

| Method | Behavior | Lock Ownership |
| :--- | :--- | :--- |
| `obj.wait()` | Releases the monitor lock on `obj` and puts current thread into `WAITING` until notified | Must hold `obj`'s monitor; **releases lock** while waiting, re-acquires before returning |
| `obj.notify()` | Wakes up **one** arbitrary thread waiting on `obj`'s monitor | Must hold `obj`'s monitor; woken thread resumes only after notifier exits `synchronized` |
| `obj.notifyAll()` | Wakes up **all** threads waiting on `obj`'s monitor (preferred when multiple conditions/consumers exist) | Must hold `obj`'s monitor; woken threads compete for lock after notifier exits |

Calling `wait()`, `notify()`, or `notifyAll()` outside a `synchronized` context on that same object throws **`IllegalMonitorStateException`**.

#### Classic Producer–Consumer Pattern (Always Use `while` Loop!)
Always check the wait condition in a **`while` loop** (not `if`) to guard against **spurious wakeups** and state changes between `notify()` and lock re-acquisition:

```java
class SharedBuffer {
    private int data;
    private boolean hasData = false;

    public synchronized void produce(int value) throws InterruptedException {
        while (hasData) {
            wait(); // Release lock until consumer consumes
        }
        data = value;
        hasData = true;
        System.out.println("Produced: " + value);
        notifyAll();
    }

    public synchronized int consume() throws InterruptedException {
        while (!hasData) {
            wait(); // Release lock until producer produces
        }
        hasData = false;
        System.out.println("Consumed: " + data);
        notifyAll();
        return data;
    }
}
```

### 2.3 `sleep()` vs. `wait()`

| Property | `Thread.sleep(ms)` | `obj.wait()` / `obj.wait(ms)` |
| :--- | :--- | :--- |
| **Defined in** | `java.lang.Thread` (static) | `java.lang.Object` (instance) |
| **Monitor Lock** | **Does NOT release** any held locks | **Releases** `obj`'s monitor lock |
| **Synchronized Required?** | No | **Yes** (else `IllegalMonitorStateException`) |
| **Wake-up Trigger** | Time expires or `interrupt()` | `notify()`, `notifyAll()`, timeout, or `interrupt()` |

---

## 3. Swing & AWT (GUI Programming in Java)

- **AWT (`java.awt` — Abstract Window Toolkit):** Java's original GUI toolkit using **heavyweight components** mapped 1-to-1 to native OS peers (looks different on Windows vs. Linux).
- **Swing (`javax.swing`):** Built on top of AWT using **lightweight components** (drawn entirely in Java via Java 2D, except top-level containers), supporting **MVC architecture** and **Pluggable Look and Feel** (`Metal`, `Nimbus`, `SystemLookAndFeel`).

### 3.1 AWT & Swing Class Hierarchy

```mermaid
flowchart TB
    OBJ["java.lang.Object"] --> COMP["java.awt.Component"]
    COMP --> CONT["java.awt.Container"]

    subgraph AWT["AWT Heavyweight Components"]
        CONT --> WIN["java.awt.Window"]
        WIN --> FRM["java.awt.Frame"]
        WIN --> DLG["java.awt.Dialog"]
        CONT --> PNL["java.awt.Panel"]
        PNL --> APL["java.applet.Applet"]
        COMP --> ABTN["Button / Label / TextField / Canvas"]
    end

    subgraph SWING["Swing Containers & Components (javax.swing)"]
        FRM --> JFRM["JFrame (Top-Level)"]
        DLG --> JDLG["JDialog (Top-Level)"]
        APL --> JAPL["JApplet (Top-Level)"]
        CONT --> JCOMP["JComponent (Lightweight Root)"]
        JCOMP --> JPNL["JPanel / JScrollPane / JSplitPane"]
        JCOMP --> JCTRL["JButton / JLabel / JTextField / JTable / JComboBox"]
    end
```

### 3.2 `Component`, `Container` & Graphics Context

1. **`Component` Class (`java.awt.Component`):** Abstract superclass of all non-menu AWT/Swing UI elements.
   - Key methods: `setSize(w, h)`, `setLocation(x, y)`, `setBounds(x, y, w, h)`, `setVisible(boolean)`, `setEnabled(boolean)`, `setFont(Font)`, `setForeground(Color)`, `setBackground(Color)`, `repaint()`, `addMouseListener(...)`, `addKeyListener(...)`.
2. **`Container` Class (`java.awt.Container`):** Subclass of `Component` capable of holding child components using a `LayoutManager`.
   - Key methods: `add(Component)`, `add(Component, constraints)`, `remove(Component)`, `setLayout(LayoutManager)`, `getInsets()`, `revalidate()`.
3. **Top-Level vs. Intermediate Containers in Swing:**
   - **Top-Level Containers:** `JFrame`, `JDialog`, `JWindow` (heavyweight OS window wrappers). Components are placed into `frame.getContentPane()` (in Java 5+, `frame.add(...)` delegates to `getContentPane()`).
   - **Intermediate Containers:** `JPanel`, `JScrollPane`, `JSplitPane`, `JTabbedPane`, `JToolBar`.
4. **Swing UI Components (`JComponent` subclasses):**
   - `JLabel`, `JButton`, `JCheckBox`, `JRadioButton` (grouped via `ButtonGroup`), `JTextField`, `JPasswordField`, `JTextArea`, `JComboBox<E>`, `JList<E>`, `JSlider`, `JProgressBar`, `JMenuBar` / `JMenu` / `JMenuItem`, `JOptionPane`.
5. **Graphics Context (`Graphics` & `Graphics2D`):**
   - A `Graphics` object encapsulates drawing state (current color, font, clip region, coordinate transform) for a surface.
   - In **AWT**, custom drawing overrides `paint(Graphics g)`.
   - In **Swing**, custom drawing overrides `protected void paintComponent(Graphics g)` on a `JPanel`, calling `super.paintComponent(g)` first to clear the background properly (automatic double-buffering avoids flicker).
   - Methods: `drawString()`, `drawLine()`, `drawRect()`, `fillRect()`, `drawOval()`, `fillOval()`, `setColor()`, `setFont()`. Request redraws asynchronously via `repaint()` (never call `paintComponent()` directly).

### 3.3 Layout Managers, `Insets`, `Dimension` & Defaults

Every `Container` delegates component sizing and positioning to an implementation of **`java.awt.LayoutManager`** (or `LayoutManager2` for constraint-based layouts) rather than hardcoding pixel coordinates.

- **`Dimension(int width, int height)`:** Encapsulates width/height pairs; used by `getPreferredSize()`, `getMinimumSize()`, `setPreferredSize(new Dimension(300, 200))`.
- **`Insets(int top, int left, int bottom, int right)`:** Represents container borders/padding space around edges. Overriding `getInsets()` on a `Container` (or setting Swing `EmptyBorder`) adds internal margins.

| Container | Default Layout Manager |
| :--- | :--- |
| `Panel`, `JPanel`, `Applet` | **`FlowLayout`** (centered, 5px hgap/vgap) |
| `Frame`, `JFrame`, `Dialog`, `JDialog`, `Window` | **`BorderLayout`** (applied to `ContentPane` in Swing) |

#### Five Core Layout Managers

| Layout Manager | Arrangement & Key Methods / Constraints | Best Use Case |
| :--- | :--- | :--- |
| **`FlowLayout`** | Places components left-to-right; wraps to next row when width is full. Alignment: `FlowLayout.LEFT`, `CENTER`, `RIGHT`. | Toolbars, simple button rows |
| **`BorderLayout`** | Divides container into 5 regions: `NORTH`, `SOUTH`, `EAST`, `WEST`, `CENTER` (`CENTER` absorbs all remaining space; default region if omitted). | Application main frames (menu top, status bottom, canvas center) |
| **`GridLayout`** | Divides container into `rows × cols` **equal-sized** cells (`new GridLayout(rows, cols, hgap, vgap)`). | Calculators, keypads, uniform tile grids |
| **`CardLayout`** | Stacks child panels like cards; shows **one** component at a time via `next(c)`, `previous(c)`, `first(c)`, `last(c)`, `show(c, name)`. | Wizards, multi-step forms, tab switches |
| **`GridBagLayout`** | Most flexible grid; cells can span rows/columns and resize proportionally via **`GridBagConstraints`** (`gridx`, `gridy`, `gridwidth`, `gridheight`, `weightx`, `weighty`, `fill`, `anchor`, `insets`). | Complex data-entry forms & dashboards |

```java
JPanel form = new JPanel(new GridBagLayout());
GridBagConstraints gbc = new GridBagConstraints();
gbc.insets = new Insets(6, 6, 6, 6);
gbc.fill = GridBagConstraints.HORIZONTAL;
gbc.gridx = 0; gbc.gridy = 0; form.add(new JLabel("Username:"), gbc);
gbc.gridx = 1; gbc.weightx = 1.0; form.add(new JTextField(15), gbc);
```

### 3.4 Event Handling: Delegation Event Model, Listeners & Adapters

Java 1.0 used a slow inheritance model (`handleEvent()`). Java 1.1+ uses the **Delegation Event Model**:

```mermaid
flowchart LR
    SRC["Event Source<br/>(e.g., JButton)"] -->|"Generates Event Object<br/>(e.g., ActionEvent)"| DISP["Event Dispatch Thread (EDT)"]
    DISP -->|"Calls handler method on<br/>registered Listener"| LST["Event Listener<br/>(implements ActionListener)"]
```

1. **Event Source:** UI component that generates events (`JButton`, `JTextField`, `JFrame`) and provides `add<Type>Listener(...)`.
2. **Event Object:** Subclass of `java.util.EventObject` / `java.awt.AWTEvent` carrying event metadata.
3. **Event Listener:** Interface in `java.awt.event` or `javax.swing.event` implemented by handlers.

#### Listener Interfaces vs. Adapter Classes
- Implementing a multi-method interface directly (e.g., `MouseListener` with 5 methods, `WindowListener` with 7 methods) forces you to write empty stubs for unused methods.
- **Adapter classes** (`MouseAdapter`, `MouseMotionAdapter`, `KeyAdapter`, `FocusAdapter`, `WindowAdapter`) provide empty default implementations so you can extend the adapter and override **only** the method(s) you need. *(Note: `ActionListener` has only 1 method, so it has no adapter and supports Java 8 lambdas!)*

| Event Class | Listener Interface | Adapter Class | Handler Methods & Key Event Methods |
| :--- | :--- | :--- | :--- |
| **`ActionEvent`** | `ActionListener` | *(None — single method)* | `actionPerformed(ActionEvent e)`<br/>Methods: `getActionCommand()`, `getSource()`, `getModifiers()`, `getWhen()`, `paramString()` |
| **`FocusEvent`** | `FocusListener` | `FocusAdapter` | `focusGained(FocusEvent e)`, `focusLost(FocusEvent e)`<br/>Methods: `isTemporary()`, `getOppositeComponent()` |
| **`KeyEvent`** | `KeyListener` | `KeyAdapter` | `keyTyped(e)`, `keyPressed(e)`, `keyReleased(e)`<br/>Methods: `getKeyChar()`, `getKeyCode()` (e.g., `KeyEvent.VK_ENTER`), `KeyEvent.getKeyText(code)` |
| **`MouseEvent`** | `MouseListener` & `MouseMotionListener` | `MouseAdapter` & `MouseMotionAdapter` | `mouseClicked`, `mousePressed`, `mouseReleased`, `mouseEntered`, `mouseExited`; `mouseMoved`, `mouseDragged`<br/>Methods: `getX()`, `getY()`, `getPoint()`, `getClickCount()`, `getButton()` |
| **`WindowEvent`** | `WindowListener` | `WindowAdapter` | `windowOpened`, `windowClosing`, `windowClosed`, `windowIconified`, `windowDeiconified`, `windowActivated`, `windowDeactivated`<br/>Methods: `getWindow()`, `getNewState()`, `getOldState()` |

---

## 4. Packages & Access Scopes

### 4.1 Need for Packages & Associating Classes
A **package** is a namespace that organizes related classes and interfaces (mirroring directory folders).
1. **Avoid Name Collisions:** `java.util.Date` vs. `java.sql.Date` coexist cleanly.
2. **Access Protection:** Enables `default` (package-private) and `protected` encapsulation across module boundaries.
3. **Logical Organization & Maintainability:** Groups UI, DB, model, and utility classes cleanly.

**Associating a Class to a Package:**
- Declare `package com.campus.model;` as the **very first non-comment statement** in `.java`.
- Compile with `-d` to auto-generate the matching folder tree:
  ```bash
  javac -d out src/com/campus/model/Student.java
  java -cp out com.campus.model.Student
  ```

### 4.2 `CLASSPATH` Environment Variable
`CLASSPATH` tells `javac` and `java` where to search for user-defined `.class` files and `.jar` libraries (beyond the JDK standard modules).
- Default (when unset): current working directory `.`.
- When setting `CLASSPATH` or `-cp`/`-classpath`, always include `.` if local classes are needed:
  ```bash
  export CLASSPATH=.:/opt/libs/mysql-connector-j.jar
  # Or per-command (recommended):
  java -cp .:lib/mysql-connector-j.jar com.campus.Main
  ```

### 4.3 `import` and `static import`
- **`import pkg.ClassName;`** — imports a single class (recommended for clarity).
- **`import pkg.*;`** — imports all public classes directly inside `pkg` (**does NOT** import subpackages; e.g., `import java.util.*;` does *not* import `java.util.concurrent.*`).
- **`java.lang.*`** is imported implicitly in every Java file.
- **`import static` (Java 5+):** Imports `static` fields and methods so they can be used without the class prefix:
  ```java
  import static java.lang.Math.PI;
  import static java.lang.Math.sqrt;
  import static java.lang.System.out;

  double hyp = sqrt(3 * 3 + 4 * 4);
  out.println("Area = " + (PI * 2 * 2));
  ```
  *Caution:* Overusing `import static` reduces readability and causes compile-time ambiguity if two classes define the same static member name.

### 4.4 Access Modifiers (Visibility Matrix)

| Modifier | Same Class | Same Package (Subclass) | Same Package (Non-Subclass) | Different Package (Subclass) | Different Package (Non-Subclass) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`private`** | Yes | No | No | No | No |
| **`default` (package-private)** | Yes | Yes | Yes | No | No |
| **`protected`** | Yes | Yes | Yes | **Yes** *(via inheritance)* | No |
| **`public`** | Yes | Yes | Yes | Yes | Yes |

*(Top-level classes/interfaces can only be `public` or `default`; members can use all four.)*

### 4.5 "Private Inheritance" in Java vs. C++
- In **C++**, `class Derived : private Base` makes all inherited public/protected members of `Base` private inside `Derived` (implementation reuse without exposing an `IS-A` relationship).
- **Java does NOT support `private` inheritance syntax** (`class B extends A` is always public inheritance preserving the `IS-A` contract, and subclass methods cannot narrow visibility — Liskov Substitution Principle).
- **How Java achieves the same goals:**
  1. **`private` members of a superclass are never inherited** directly by subclasses (accessed only via `protected`/`public` methods).
  2. **`private` constructors** prevent external subclassing entirely (used in Singleton / utility classes like `Math`).
  3. **Composition (`private` field):** To reuse `Base` implementation *without* exposing `Base`'s public API (`HAS-A` instead of `IS-A`), hold a `private final Base helper = new Base();` inside the class.
  4. **`private` Inner Class:** A `private class Inner extends Base` inside an enclosing class hides the inheritance hierarchy completely from outside classes.

---

## 5. Exception Handling

An **exception** is an abnormal event that disrupts normal program flow at runtime. Java's structured exception handling improves **robustness** by separating error-recovery code from core logic and preventing silent failures or crashes.

### 5.1 Exception Hierarchy: `Exception` vs. `Error`

```mermaid
flowchart TB
    TH["java.lang.Throwable"] --> ERR["java.lang.Error<br/>(Unchecked — Serious JVM/System Failures)"]
    TH --> EXC["java.lang.Exception<br/>(Recoverable Application Conditions)"]

    ERR --> OOM["OutOfMemoryError"]
    ERR --> SOF["StackOverflowError"]
    ERR --> NCDF["NoClassDefFoundError"]

    EXC --> CHK["Checked Exceptions<br/>(Compile-Time Enforced)"]
    EXC --> RTE["RuntimeException<br/>(Unchecked Exceptions)"]

    CHK --> IOE["IOException / FileNotFoundException"]
    CHK --> SQLE["SQLException"]
    CHK --> CNFE["ClassNotFoundException"]
    CHK --> IE["InterruptedException"]

    RTE --> NPE["NullPointerException"]
    RTE --> AE["ArithmeticException"]
    RTE --> AIOOBE["ArrayIndexOutOfBoundsException"]
    RTE --> NFE["NumberFormatException"]
    RTE --> CCE["ClassCastException"]
```

### 5.2 Checked vs. Unchecked Exceptions

| Feature | Checked Exceptions | Unchecked Exceptions (`RuntimeException` & `Error`) |
| :--- | :--- | :--- |
| **Compiler Check** | **Checked at compile time** ("Catch-or-Specify" rule: must handle with `try-catch` or declare `throws`) | **Not checked** at compile time |
| **Typical Cause** | External environment failures (missing file, broken DB/network) | Programming bugs (`null` dereference, divide by zero, bad index) or fatal JVM errors |
| **Examples** | `IOException`, `SQLException`, `ClassNotFoundException`, `InterruptedException` | `NullPointerException`, `ArithmeticException`, `ArrayIndexOutOfBoundsException`, `StackOverflowError` |

### 5.3 `try`, `catch`, Multiple Handlers, `throw`, `throws` & `finally`

```java
try {
    int[] arr = {10, 20};
    System.out.println(arr[5]); // Throws ArrayIndexOutOfBoundsException
} catch (ArrayIndexOutOfBoundsException | ArithmeticException e) { // Multi-catch (Java 7+)
    System.err.println("Handled: " + e.getMessage());
} catch (Exception e) { // More general handler MUST come after specific ones
    e.printStackTrace();
} finally {
    System.out.println("Cleanup runs whether exception occurred or not.");
}
```

- **Order rule:** Subclass `catch` blocks **must precede** superclass `catch` blocks, otherwise `javac` reports *"exception already caught"*.
- **`throw` vs. `throws`:**
  - `throw`: Used inside a method body to **explicitly throw** a single exception instance (`throw new IllegalArgumentException("Invalid age");`).
  - `throws`: Used in a method signature to **declare** checked exceptions that the method may propagate to its caller (`void readFile() throws IOException`).
- **Role of `finally`:** Always executes after `try`/`catch` (even if `return` is inside `try` or `catch`) to release resources like streams, sockets, or locks.
  - *When `finally` does NOT execute:* `System.exit(0)` is called, JVM crashes fatally, or the thread is killed / stuck in an infinite loop inside `try`.
  - *Modern Best Practice:* **Try-with-resources** (`try (BufferedReader br = ...) { ... }`) automatically closes any `AutoCloseable` resource without manual `finally` boilerplate.

### 5.4 User-Defined (Custom) Exceptions

Create domain-specific exceptions by extending **`Exception`** (for a **checked** exception) or **`RuntimeException`** (for an **unchecked** exception):

```java
// Checked User-Defined Exception
public class InsufficientBalanceException extends Exception {
    private final double shortfall;

    public InsufficientBalanceException(String message, double shortfall) {
        super(message);
        this.shortfall = shortfall;
    }

    public double getShortfall() {
        return shortfall;
    }
}

// Usage
void withdraw(double balance, double amount) throws InsufficientBalanceException {
    if (amount > balance) {
        throw new InsufficientBalanceException("Insufficient funds", amount - balance);
    }
}
```

---

## Quick Exam Revision Checklist (Unit 3)
1. `Runnable` is preferred over extending `Thread` because Java allows only single class inheritance and separates task from thread runner.
2. Calling `run()` directly runs on the caller's stack; only `start()` spawns a new call stack.
3. `synchronized` is **not** inherited when overriding a method; re-declare `synchronized` on the subclass override.
4. `wait()`, `notify()`, and `notifyAll()` belong to `Object`, must be called inside `synchronized`, and should always use a `while` condition check.
5. Swing is lightweight (Java-drawn, MVC); AWT is heavyweight (OS peers). Default layout of `JFrame` is `BorderLayout`; `JPanel` is `FlowLayout`.
6. Adapters (`MouseAdapter`, `WindowAdapter`, `KeyAdapter`, `FocusAdapter`) eliminate empty stub methods from multi-method listener interfaces.
7. Java has no `private` inheritance syntax; use `private` composition or `private` nested classes instead.
8. `finally` always executes except on `System.exit()` or JVM termination; checked exceptions require `try-catch` or `throws`.
