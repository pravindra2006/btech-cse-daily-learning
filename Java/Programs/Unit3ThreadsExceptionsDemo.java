import static java.lang.Math.max;

/**
 * Unit 3 Demo: Multithreading (Thread, Runnable, Priorities, Synchronization,
 * Sync Block, Overriding Synced Methods, wait/notifyAll) and Exception Handling
 * (try-catch-finally, multi-catch, throw/throws, User-Defined Exception).
 */
public class Unit3ThreadsExceptionsDemo {

    // User-Defined Checked Exception
    static class InsufficientBalanceException extends Exception {
        private final double shortfall;

        InsufficientBalanceException(String message, double shortfall) {
            super(message);
            this.shortfall = shortfall;
        }

        double getShortfall() {
            return shortfall;
        }
    }

    // Shared Account demonstrating synchronized method, sync block & overriding rule
    static class BankAccount {
        private double balance;
        private final Object auditLock = new Object();
        private int auditOps = 0;

        BankAccount(double initialBalance) {
            this.balance = initialBalance;
        }

        // Synchronized instance method (locks 'this')
        public synchronized void deposit(double amount) {
            balance += amount;
            // Synchronized code block using separate lock object
            synchronized (auditLock) {
                auditOps++;
            }
        }

        public synchronized void withdraw(double amount) throws InsufficientBalanceException {
            if (amount > balance) {
                throw new InsufficientBalanceException(
                        "Cannot withdraw " + amount, amount - balance);
            }
            balance -= amount;
        }

        public synchronized double getBalance() {
            return balance;
        }

        public int getAuditOps() {
            synchronized (auditLock) {
                return auditOps;
            }
        }
    }

    // Subclass explicitly re-declaring 'synchronized' (since synchronized is not inherited)
    static class PremiumAccount extends BankAccount {
        PremiumAccount(double initialBalance) {
            super(initialBalance);
        }

        @Override
        public synchronized void deposit(double amount) {
            super.deposit(max(amount, 0.0)); // Uses static import Math.max
        }
    }

    // Producer-Consumer buffer demonstrating wait() and notifyAll()
    static class SharedMailbox {
        private String message;
        private boolean available = false;

        public synchronized void put(String msg) throws InterruptedException {
            while (available) {
                wait();
            }
            this.message = msg;
            this.available = true;
            notifyAll();
        }

        public synchronized String take() throws InterruptedException {
            while (!available) {
                wait();
            }
            this.available = false;
            notifyAll();
            return message;
        }
    }

    // Extending Thread class
    static class PriorityWorker extends Thread {
        PriorityWorker(String name, int priority) {
            super(name);
            setPriority(priority);
        }

        @Override
        public void run() {
            System.out.println("[" + getName() + "] priority=" + getPriority()
                    + " state=" + getState());
        }
    }

    public static void main(String[] args) throws InterruptedException {
        System.out.println("=== Unit 3: Threads & Exception Handling Demo ===");

        // 1. Thread subclass & priorities
        PriorityWorker w1 = new PriorityWorker("HighWorker", Thread.MAX_PRIORITY);
        PriorityWorker w2 = new PriorityWorker("LowWorker", Thread.MIN_PRIORITY);
        w1.start();
        w2.start();
        w1.join();
        w2.join();

        // 2. Runnable race-free deposits
        PremiumAccount acc = new PremiumAccount(1000.0);
        Runnable depositTask = () -> {
            for (int i = 0; i < 500; i++) {
                acc.deposit(1.0);
            }
        };
        Thread t1 = new Thread(depositTask, "Depositor-1");
        Thread t2 = new Thread(depositTask, "Depositor-2");
        t1.start();
        t2.start();
        t1.join();
        t2.join();
        System.out.println("Final Balance: " + acc.getBalance()
                + " | Audit Ops: " + acc.getAuditOps());

        // 3. Inter-thread communication: wait() / notifyAll()
        SharedMailbox mailbox = new SharedMailbox();
        Thread producer = new Thread(() -> {
            String[] msgs = {"Packet-1", "Packet-2", "DONE"};
            for (String m : msgs) {
                try {
                    mailbox.put(m);
                } catch (InterruptedException e) {
                    Thread.currentThread().interrupt();
                }
            }
        });
        Thread consumer = new Thread(() -> {
            while (true) {
                try {
                    String m = mailbox.take();
                    System.out.println("Consumed: " + m);
                    if ("DONE".equals(m)) break;
                } catch (InterruptedException e) {
                    Thread.currentThread().interrupt();
                    break;
                }
            }
        });
        producer.start();
        consumer.start();
        producer.join();
        consumer.join();

        // 4. Custom Checked Exception + try-catch-finally
        try {
            acc.withdraw(5000.0);
        } catch (InsufficientBalanceException e) {
            System.out.println("Caught Custom Exception: " + e.getMessage()
                    + " (shortfall=" + e.getShortfall() + ")");
        } finally {
            System.out.println("Finally block executed cleanly.");
        }
    }
}
