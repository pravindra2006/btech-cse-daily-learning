import java.awt.BorderLayout;
import java.awt.Color;
import java.awt.Dimension;
import java.awt.FlowLayout;
import java.awt.Graphics;
import java.awt.GraphicsEnvironment;
import java.awt.GridBagConstraints;
import java.awt.GridBagLayout;
import java.awt.Insets;
import java.awt.event.ActionEvent;
import java.awt.event.FocusAdapter;
import java.awt.event.FocusEvent;
import java.awt.event.KeyAdapter;
import java.awt.event.KeyEvent;
import java.awt.event.MouseAdapter;
import java.awt.event.MouseEvent;
import java.awt.event.WindowAdapter;
import java.awt.event.WindowEvent;
import javax.swing.JButton;
import javax.swing.JFrame;
import javax.swing.JLabel;
import javax.swing.JPanel;
import javax.swing.JTextField;
import javax.swing.SwingUtilities;

/**
 * Unit 3 Demo: Swing & AWT Containers, Layouts (BorderLayout, FlowLayout,
 * GridBagLayout), Insets & Dimension, Graphics paintComponent(), and Delegation
 * Event Model (ActionListener, MouseAdapter, KeyAdapter, FocusAdapter, WindowAdapter).
 */
public class Unit3SwingEventsDemo extends JFrame {

    static class DrawingCanvas extends JPanel {
        private int lastX = 120;
        private int lastY = 80;

        DrawingCanvas() {
            setPreferredSize(new Dimension(360, 160));
            setBackground(Color.WHITE);
            addMouseListener(new MouseAdapter() {
                @Override
                public void mouseClicked(MouseEvent e) {
                    lastX = e.getX();
                    lastY = e.getY();
                    repaint();
                }
            });
        }

        @Override
        protected void paintComponent(Graphics g) {
            super.paintComponent(g);
            g.setColor(new Color(37, 99, 235));
            g.fillOval(lastX - 12, lastY - 12, 24, 24);
            g.setColor(Color.DARK_GRAY);
            g.drawString("Click anywhere (" + lastX + ", " + lastY + ")", 12, 20);
        }
    }

    public Unit3SwingEventsDemo() {
        super("Unit 3: Swing Layouts & Events Demo");
        setLayout(new BorderLayout(8, 8));

        JLabel statusLabel = new JLabel("Status: Ready");
        JTextField inputField = new JTextField(16);
        JButton submitBtn = new JButton("Submit");

        // GridBagLayout form panel
        JPanel formPanel = new JPanel(new GridBagLayout());
        GridBagConstraints gbc = new GridBagConstraints();
        gbc.insets = new Insets(6, 6, 6, 6);
        gbc.gridx = 0;
        gbc.gridy = 0;
        formPanel.add(new JLabel("Name:"), gbc);
        gbc.gridx = 1;
        formPanel.add(inputField, gbc);
        gbc.gridx = 2;
        formPanel.add(submitBtn, gbc);

        // ActionListener
        submitBtn.addActionListener((ActionEvent e) ->
                statusLabel.setText("Action: " + e.getActionCommand() + " -> " + inputField.getText()));

        // KeyAdapter & FocusAdapter
        inputField.addKeyListener(new KeyAdapter() {
            @Override
            public void keyReleased(KeyEvent e) {
                statusLabel.setText("Key: " + KeyEvent.getKeyText(e.getKeyCode()));
            }
        });
        inputField.addFocusListener(new FocusAdapter() {
            @Override
            public void focusGained(FocusEvent e) {
                inputField.setBackground(new Color(239, 246, 255));
            }

            @Override
            public void focusLost(FocusEvent e) {
                inputField.setBackground(Color.WHITE);
            }
        });

        JPanel footer = new JPanel(new FlowLayout(FlowLayout.LEFT));
        footer.add(statusLabel);

        add(formPanel, BorderLayout.NORTH);
        add(new DrawingCanvas(), BorderLayout.CENTER);
        add(footer, BorderLayout.SOUTH);

        addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosing(WindowEvent e) {
                dispose();
            }
        });

        pack();
        setLocationRelativeTo(null);
    }

    public static void main(String[] args) {
        if (GraphicsEnvironment.isHeadless()) {
            System.out.println("Headless environment detected — Swing GUI compiled and ready.");
            return;
        }
        SwingUtilities.invokeLater(() -> new Unit3SwingEventsDemo().setVisible(true));
    }
}
