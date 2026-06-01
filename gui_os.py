"""
Quantum OS - Graphical User Interface
Full desktop environment like Windows/Mac
Modern, beautiful UI with animations
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
import math
from datetime import datetime
from core.quantum_kernel import QuantumKernel
from core.qubit_scheduler import QubitScheduler, QuantumTask, TaskPriority
from core.error_correction import AdaptiveErrorCorrection
from ai_engine.evolution_engine import EvolutionEngine
from quantum.quantum_gates import QuantumCircuit, QuantumAlgorithms
from quantum.quantum_executor import QuantumExecutor


class ModernButton(tk.Canvas):
    """Modern button with hover effects"""
    def __init__(self, parent, text, command, **kwargs):
        super().__init__(parent, highlightthickness=0, **kwargs)
        self.command = command
        self.text = text
        self.hovered = False
        
        self.bind('<Button-1>', lambda e: self.command())
        self.bind('<Enter>', self.on_enter)
        self.bind('<Leave>', self.on_leave)
        
        self.draw()
    
    def draw(self):
        self.delete('all')
        w, h = self.winfo_reqwidth(), self.winfo_reqheight()
        if w < 10:
            w, h = 200, 50
        
        # Gradient effect
        color = '#7070ff' if self.hovered else '#5e5eff'
        self.create_rectangle(0, 0, w, h, fill=color, outline='', tags='bg')
        self.create_text(w//2, h//2, text=self.text, fill='white', 
                        font=('Segoe UI', 11, 'bold'), tags='text')
    
    def on_enter(self, e):
        self.hovered = True
        self.draw()
    
    def on_leave(self, e):
        self.hovered = False
        self.draw()


class QuantumOSGUI:
    """Full graphical desktop environment for Quantum OS"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Quantum OS - Self-Evolving Operating System")
        self.root.geometry("1400x900")
        self.root.configure(bg='#0f0f1e')
        
        # Modern styling
        self.colors = {
            'bg_dark': '#0f0f1e',
            'bg_medium': '#1a1a2e',
            'bg_light': '#25254a',
            'accent': '#6366f1',
            'accent_hover': '#818cf8',
            'success': '#10b981',
            'warning': '#f59e0b',
            'danger': '#ef4444',
            'text': '#f8fafc',
            'text_dim': '#94a3b8'
        }
        
        # Initialize OS components
        self.kernel = QuantumKernel(num_qubits=100)
        self.scheduler = QubitScheduler()
        self.error_corrector = AdaptiveErrorCorrection()
        self.evolution_engine = EvolutionEngine(use_ml=True)  # REAL AI ENABLED!
        self.executor = QuantumExecutor(self.kernel)
        
        self.kernel.scheduler = self.scheduler
        self.kernel.error_corrector = self.error_corrector
        
        # State
        self.running = True
        self.evolution_log = []
        
        # Build UI
        self.create_menu_bar()
        self.create_taskbar()
        self.create_desktop()
        
        # Start background thread
        self.os_thread = threading.Thread(target=self.os_loop, daemon=True)
        self.os_thread.start()
        
        # Update UI periodically
        self.update_ui()
    
    def create_menu_bar(self):
        """Create modern top menu bar"""
        menubar_frame = tk.Frame(self.root, bg=self.colors['bg_light'], height=40)
        menubar_frame.pack(side=tk.TOP, fill=tk.X)
        menubar_frame.pack_propagate(False)
        
        # Logo
        logo = tk.Label(
            menubar_frame,
            text="⚛ Quantum OS",
            bg=self.colors['bg_light'],
            fg=self.colors['accent'],
            font=('Segoe UI', 12, 'bold')
        )
        logo.pack(side=tk.LEFT, padx=20, pady=8)
        
        # Menu buttons
        menu_items = [
            ("File", self.show_file_menu),
            ("View", self.show_view_menu),
            ("AI Evolution", self.show_ai_menu),
            ("Help", self.show_about)
        ]
        
        for text, command in menu_items:
            btn = tk.Label(
                menubar_frame,
                text=text,
                bg=self.colors['bg_light'],
                fg=self.colors['text'],
                font=('Segoe UI', 10),
                cursor='hand2'
            )
            btn.pack(side=tk.LEFT, padx=10)
            btn.bind('<Button-1>', lambda e, c=command: c())
            btn.bind('<Enter>', lambda e, b=btn: b.config(fg=self.colors['accent']))
            btn.bind('<Leave>', lambda e, b=btn: b.config(fg=self.colors['text']))
    
    def show_file_menu(self):
        """Show file menu"""
        menu = tk.Menu(self.root, tearoff=0, bg=self.colors['bg_light'], fg=self.colors['text'], 
                      activebackground=self.colors['accent'], activeforeground='white', bd=0)
        menu.add_command(label="📝 New Quantum Task", command=self.new_task_window)
        menu.add_separator()
        menu.add_command(label="❌ Exit", command=self.exit_os)
        menu.post(self.root.winfo_pointerx(), self.root.winfo_pointery())
    
    def show_view_menu(self):
        """Show view menu"""
        menu = tk.Menu(self.root, tearoff=0, bg=self.colors['bg_light'], fg=self.colors['text'],
                      activebackground=self.colors['accent'], activeforeground='white', bd=0)
        menu.add_command(label="📊 System Monitor", command=self.open_system_monitor)
        menu.add_command(label="🧬 Evolution Console", command=self.open_evolution_console)
        menu.add_command(label="⚡ Qubit Visualizer", command=self.open_qubit_visualizer)
        menu.post(self.root.winfo_pointerx(), self.root.winfo_pointery())
    
    def show_ai_menu(self):
        """Show AI menu"""
        menu = tk.Menu(self.root, tearoff=0, bg=self.colors['bg_light'], fg=self.colors['text'],
                      activebackground=self.colors['accent'], activeforeground='white', bd=0)
        menu.add_command(label="🚀 Force Evolution", command=self.force_evolution)
        menu.add_command(label="📜 Evolution History", command=self.show_evolution_history)
        menu.post(self.root.winfo_pointerx(), self.root.winfo_pointery())
    
    def create_taskbar(self):
        """Create modern bottom taskbar"""
        taskbar = tk.Frame(self.root, bg=self.colors['bg_light'], height=60)
        taskbar.pack(side=tk.BOTTOM, fill=tk.X)
        taskbar.pack_propagate(False)
        
        # Start button with glow effect
        start_frame = tk.Frame(taskbar, bg=self.colors['bg_light'])
        start_frame.pack(side=tk.LEFT, padx=15, pady=10)
        
        start_btn = tk.Label(
            start_frame,
            text="⚛",
            bg=self.colors['accent'],
            fg='white',
            font=('Segoe UI', 20, 'bold'),
            width=2,
            height=1,
            cursor='hand2',
            relief=tk.FLAT
        )
        start_btn.pack()
        start_btn.bind('<Button-1>', lambda e: self.show_start_menu())
        start_btn.bind('<Enter>', lambda e: start_btn.config(bg=self.colors['accent_hover']))
        start_btn.bind('<Leave>', lambda e: start_btn.config(bg=self.colors['accent']))
        
        # System status with icons
        status_frame = tk.Frame(taskbar, bg=self.colors['bg_light'])
        status_frame.pack(side=tk.LEFT, padx=20)
        
        self.status_label = tk.Label(
            status_frame,
            text="🟢 System: Online",
            bg=self.colors['bg_light'],
            fg=self.colors['success'],
            font=('Segoe UI', 10, 'bold')
        )
        self.status_label.pack()
        
        # Performance indicator
        self.perf_canvas = tk.Canvas(
            taskbar,
            width=200,
            height=40,
            bg=self.colors['bg_light'],
            highlightthickness=0
        )
        self.perf_canvas.pack(side=tk.LEFT, padx=20)
        
        # Clock with date
        clock_frame = tk.Frame(taskbar, bg=self.colors['bg_light'])
        clock_frame.pack(side=tk.RIGHT, padx=20)
        
        self.clock_label = tk.Label(
            clock_frame,
            text="",
            bg=self.colors['bg_light'],
            fg=self.colors['text'],
            font=('Segoe UI', 11, 'bold')
        )
        self.clock_label.pack()
        
        self.date_label = tk.Label(
            clock_frame,
            text="",
            bg=self.colors['bg_light'],
            fg=self.colors['text_dim'],
            font=('Segoe UI', 8)
        )
        self.date_label.pack()
        
        self.update_clock()
    
    def create_desktop(self):
        """Create modern desktop area with cards"""
        desktop = tk.Frame(self.root, bg=self.colors['bg_dark'])
        desktop.pack(fill=tk.BOTH, expand=True)
        
        # Animated background canvas
        self.bg_canvas = tk.Canvas(desktop, bg=self.colors['bg_dark'], highlightthickness=0)
        self.bg_canvas.place(x=0, y=0, relwidth=1, relheight=1)
        self.animate_background()
        
        # Welcome card with modern design
        welcome = tk.Frame(desktop, bg=self.colors['bg_medium'], relief=tk.FLAT)
        welcome.place(x=50, y=30, width=550, height=380)
        
        # Add shadow effect
        shadow = tk.Frame(desktop, bg='#000000')
        shadow.place(x=55, y=35, width=550, height=380)
        welcome.lift()
        
        # Header with gradient-like effect
        header = tk.Frame(welcome, bg=self.colors['accent'], height=80)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        tk.Label(
            header,
            text="🌟",
            bg=self.colors['accent'],
            fg='white',
            font=('Segoe UI', 32)
        ).pack(pady=10)
        
        tk.Label(
            header,
            text="Welcome to Quantum OS",
            bg=self.colors['accent'],
            fg='white',
            font=('Segoe UI', 18, 'bold')
        ).pack()
        
        # Content area
        content = tk.Frame(welcome, bg=self.colors['bg_medium'])
        content.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)
        
        tk.Label(
            content,
            text="Self-Evolving Quantum Operating System",
            bg=self.colors['bg_medium'],
            fg=self.colors['text'],
            font=('Segoe UI', 13, 'bold')
        ).pack(pady=(0, 5))
        
        tk.Label(
            content,
            text="The OS that redesigns itself using AI",
            bg=self.colors['bg_medium'],
            fg=self.colors['text_dim'],
            font=('Segoe UI', 10)
        ).pack(pady=(0, 20))
        
        # Modern action buttons
        buttons_data = [
            ("📊 System Monitor", self.open_system_monitor, self.colors['accent']),
            ("🧬 Evolution Console", self.open_evolution_console, self.colors['success']),
            ("⚡ Qubit Visualizer", self.open_qubit_visualizer, self.colors['warning'])
        ]
        
        for text, command, color in buttons_data:
            btn_frame = tk.Frame(content, bg=color, cursor='hand2')
            btn_frame.pack(fill=tk.X, pady=5)
            
            btn_label = tk.Label(
                btn_frame,
                text=text,
                bg=color,
                fg='white',
                font=('Segoe UI', 11, 'bold'),
                cursor='hand2',
                pady=12
            )
            btn_label.pack(fill=tk.X)
            
            # Bind events
            for widget in [btn_frame, btn_label]:
                widget.bind('<Button-1>', lambda e, c=command: c())
                widget.bind('<Enter>', lambda e, f=btn_frame: f.config(bg=self.colors['accent_hover']))
                widget.bind('<Leave>', lambda e, f=btn_frame, c=color: f.config(bg=c))
        
        # Live stats card
        stats_card = tk.Frame(desktop, bg=self.colors['bg_medium'], relief=tk.FLAT)
        stats_card.place(x=650, y=30, width=500, height=380)
        
        # Stats header
        stats_header = tk.Frame(stats_card, bg=self.colors['bg_light'], height=60)
        stats_header.pack(fill=tk.X)
        stats_header.pack_propagate(False)
        
        tk.Label(
            stats_header,
            text="📈 Live System Stats",
            bg=self.colors['bg_light'],
            fg=self.colors['text'],
            font=('Segoe UI', 14, 'bold')
        ).pack(side=tk.LEFT, padx=20, pady=15)
        
        # Stats content
        self.stats_text = tk.Text(
            stats_card,
            bg=self.colors['bg_medium'],
            fg=self.colors['success'],
            font=('Consolas', 10),
            relief=tk.FLAT,
            padx=20,
            pady=10,
            wrap=tk.WORD
        )
        self.stats_text.pack(fill=tk.BOTH, expand=True)
        
        # Mini qubit visualization
        self.mini_qubit_canvas = tk.Canvas(
            desktop,
            width=500,
            height=300,
            bg=self.colors['bg_medium'],
            highlightthickness=0
        )
        self.mini_qubit_canvas.place(x=50, y=450)
        self.animate_mini_qubits()
    
    def open_system_monitor(self):
        """Open modern system monitor window"""
        monitor = tk.Toplevel(self.root)
        monitor.title("System Monitor - Quantum OS")
        monitor.geometry("900x700")
        monitor.configure(bg=self.colors['bg_dark'])
        
        # Modern header
        header = tk.Frame(monitor, bg=self.colors['accent'], height=70)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        tk.Label(
            header,
            text="⚙️ System Monitor",
            bg=self.colors['accent'],
            fg='white',
            font=('Segoe UI', 18, 'bold')
        ).pack(side=tk.LEFT, padx=30, pady=20)
        
        # Close button
        close_btn = tk.Label(
            header,
            text="✕",
            bg=self.colors['accent'],
            fg='white',
            font=('Segoe UI', 16, 'bold'),
            cursor='hand2'
        )
        close_btn.pack(side=tk.RIGHT, padx=20)
        close_btn.bind('<Button-1>', lambda e: monitor.destroy())
        
        # Content area
        content = tk.Frame(monitor, bg=self.colors['bg_dark'])
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Stats cards
        cards_frame = tk.Frame(content, bg=self.colors['bg_dark'])
        cards_frame.pack(fill=tk.X, pady=(0, 20))
        
        metrics = self.kernel.get_system_metrics()
        scheduler_metrics = self.scheduler.get_metrics()
        
        stats = [
            ("Total Qubits", str(metrics['total_qubits']), self.colors['accent']),
            ("Active", str(metrics['allocated_qubits']), self.colors['success']),
            ("Queue", str(scheduler_metrics['queue_length']), self.colors['warning']),
            ("Utilization", f"{metrics['utilization']*100:.0f}%", self.colors['danger'])
        ]
        
        for i, (label, value, color) in enumerate(stats):
            card = tk.Frame(cards_frame, bg=self.colors['bg_medium'], width=200, height=100)
            card.grid(row=0, column=i, padx=10, sticky='ew')
            card.pack_propagate(False)
            
            tk.Label(
                card,
                text=value,
                bg=self.colors['bg_medium'],
                fg=color,
                font=('Segoe UI', 24, 'bold')
            ).pack(pady=(15, 0))
            
            tk.Label(
                card,
                text=label,
                bg=self.colors['bg_medium'],
                fg=self.colors['text_dim'],
                font=('Segoe UI', 10)
            ).pack()
        
        # Qubit visualization
        viz_frame = tk.Frame(content, bg=self.colors['bg_medium'])
        viz_frame.pack(fill=tk.BOTH, expand=True)
        
        tk.Label(
            viz_frame,
            text="Qubit Grid",
            bg=self.colors['bg_medium'],
            fg=self.colors['text'],
            font=('Segoe UI', 12, 'bold')
        ).pack(pady=10)
        
        self.monitor_canvas = tk.Canvas(
            viz_frame,
            bg=self.colors['bg_dark'],
            highlightthickness=0
        )
        self.monitor_canvas.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        self.update_monitor_canvas(monitor)
    
    def update_monitor_canvas(self, window):
        """Update monitor canvas with modern qubit grid"""
        if not window.winfo_exists():
            return
        
        self.monitor_canvas.delete('all')
        
        width = self.monitor_canvas.winfo_width()
        height = self.monitor_canvas.winfo_height()
        
        if width < 50:
            window.after(100, lambda: self.update_monitor_canvas(window))
            return
        
        # Draw modern qubit grid
        qubits_per_row = 20
        cell_size = min((width - 40) // qubits_per_row, 30)
        
        for i, qubit in enumerate(self.kernel.qubits):
            row = i // qubits_per_row
            col = i % qubits_per_row
            
            x = col * (cell_size + 5) + 20
            y = row * (cell_size + 5) + 20
            
            if y > height - 50:
                break
            
            # Glow effect for allocated qubits
            if qubit.allocated:
                self.monitor_canvas.create_oval(
                    x - 2, y - 2, x + cell_size + 2, y + cell_size + 2,
                    fill=self.colors['success'], outline=''
                )
            
            color = self.colors['accent'] if qubit.allocated else self.colors['bg_light']
            
            self.monitor_canvas.create_rectangle(
                x, y, x + cell_size, y + cell_size,
                fill=color, outline=self.colors['bg_medium'], width=2
            )
            
            if cell_size > 15:
                self.monitor_canvas.create_text(
                    x + cell_size // 2,
                    y + cell_size // 2,
                    text=str(i),
                    fill='white' if qubit.allocated else self.colors['text_dim'],
                    font=('Segoe UI', 7)
                )
        
        window.after(500, lambda: self.update_monitor_canvas(window))
    
    def draw_qubits(self, canvas):
        """Draw qubit grid on canvas"""
        canvas.delete("all")
        
        width = canvas.winfo_width()
        height = canvas.winfo_height()
        
        if width < 10 or height < 10:
            return
        
        qubits_per_row = 10
        cell_size = min(width // (qubits_per_row + 1), height // 12)
        
        for i, qubit in enumerate(self.kernel.qubits):
            row = i // qubits_per_row
            col = i % qubits_per_row
            
            x = col * cell_size + 20
            y = row * cell_size + 20
            
            color = '#ff5555' if qubit.allocated else '#55ff55'
            
            canvas.create_rectangle(
                x, y, x + cell_size - 5, y + cell_size - 5,
                fill=color,
                outline='white'
            )
            
            canvas.create_text(
                x + cell_size // 2 - 2,
                y + cell_size // 2 - 2,
                text=str(i),
                fill='white',
                font=('Arial', 8)
            )
    
    def open_evolution_console(self):
        """Open evolution console window"""
        console = tk.Toplevel(self.root)
        console.title("AI Evolution Console - Quantum OS")
        console.geometry("900x600")
        console.configure(bg='#1e1e2e')
        
        # Header
        header = tk.Frame(console, bg='#2e2e3e', height=60)
        header.pack(fill=tk.X)
        
        tk.Label(
            header,
            text="🧬 AI Evolution Console",
            bg='#2e2e3e',
            fg='white',
            font=('Arial', 16, 'bold')
        ).pack(side=tk.LEFT, padx=20, pady=10)
        
        tk.Button(
            header,
            text="Force Evolution Now",
            command=self.force_evolution,
            bg='#ff5555',
            fg='white',
            font=('Arial', 10, 'bold')
        ).pack(side=tk.RIGHT, padx=20, pady=10)
        
        # Evolution log
        log_frame = tk.Frame(console, bg='#1e1e2e')
        log_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        scrollbar = tk.Scrollbar(log_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.evolution_text = tk.Text(
            log_frame,
            bg='#1e1e2e',
            fg='#00ff00',
            font=('Courier', 10),
            yscrollcommand=scrollbar.set
        )
        self.evolution_text.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.evolution_text.yview)
        
        # Status panel
        status_frame = tk.Frame(console, bg='#2e2e3e', height=100)
        status_frame.pack(fill=tk.X, padx=10, pady=10)
        
        summary = self.evolution_engine.get_evolution_summary()
        
        tk.Label(
            status_frame,
            text=f"Generation: {summary['generation']}",
            bg='#2e2e3e',
            fg='white',
            font=('Arial', 12)
        ).pack(side=tk.LEFT, padx=20, pady=10)
        
        tk.Label(
            status_frame,
            text=f"Best Performance: {summary['best_performance']:.4f}",
            bg='#2e2e3e',
            fg='#00ff00',
            font=('Arial', 12)
        ).pack(side=tk.LEFT, padx=20, pady=10)
        
        # Populate log
        for entry in self.evolution_log:
            self.evolution_text.insert(tk.END, entry + "\n")
        self.evolution_text.see(tk.END)
    
    def open_qubit_visualizer(self):
        """Open qubit visualizer window"""
        visualizer = tk.Toplevel(self.root)
        visualizer.title("Qubit Visualizer - Quantum OS")
        visualizer.geometry("1000x700")
        visualizer.configure(bg='#1e1e2e')
        
        # Header
        tk.Label(
            visualizer,
            text="⚡ Quantum Qubit Visualizer",
            bg='#1e1e2e',
            fg='#5e5eff',
            font=('Arial', 18, 'bold')
        ).pack(pady=20)
        
        # Canvas for visualization
        canvas = tk.Canvas(visualizer, bg='#0a0a0a', highlightthickness=0)
        canvas.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        self.animate_qubits(canvas, visualizer)
    
    def animate_qubits(self, canvas, window):
        """Animate qubit states"""
        if not window.winfo_exists():
            return
        
        canvas.delete("all")
        
        width = canvas.winfo_width()
        height = canvas.winfo_height()
        
        if width < 10:
            window.after(100, lambda: self.animate_qubits(canvas, window))
            return
        
        # Draw qubits as circles
        import math
        radius = 200
        center_x = width // 2
        center_y = height // 2
        
        num_display = min(20, len(self.kernel.qubits))
        
        for i in range(num_display):
            angle = (2 * math.pi * i) / num_display
            x = center_x + radius * math.cos(angle)
            y = center_y + radius * math.sin(angle)
            
            qubit = self.kernel.qubits[i]
            color = '#ff3333' if qubit.allocated else '#3333ff'
            size = 15 if qubit.allocated else 10
            
            canvas.create_oval(
                x - size, y - size, x + size, y + size,
                fill=color,
                outline='white',
                width=2
            )
            
            canvas.create_text(
                x, y,
                text=str(i),
                fill='white',
                font=('Arial', 8, 'bold')
            )
            
            # Draw connections
            if i < num_display - 1:
                next_angle = (2 * math.pi * (i + 1)) / num_display
                next_x = center_x + radius * math.cos(next_angle)
                next_y = center_y + radius * math.sin(next_angle)
                canvas.create_line(x, y, next_x, next_y, fill='#333333', width=1)
        
        # Center text
        metrics = self.kernel.get_system_metrics()
        canvas.create_text(
            center_x, center_y,
            text=f"{metrics['allocated_qubits']}/{metrics['total_qubits']}\nQubits Active",
            fill='white',
            font=('Arial', 16, 'bold'),
            justify=tk.CENTER
        )
        
        window.after(500, lambda: self.animate_qubits(canvas, window))
    
    def new_task_window(self):
        """Open new task creation window"""
        task_win = tk.Toplevel(self.root)
        task_win.title("Create Quantum Task")
        task_win.geometry("500x450")
        task_win.configure(bg=self.colors['bg_dark'])
        
        # Header
        header = tk.Frame(task_win, bg=self.colors['accent'], height=60)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        tk.Label(
            header,
            text="⚡ Create Quantum Task",
            bg=self.colors['accent'],
            fg='white',
            font=('Segoe UI', 16, 'bold')
        ).pack(pady=15)
        
        # Content
        content = tk.Frame(task_win, bg=self.colors['bg_dark'])
        content.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)
        
        # Task Type
        tk.Label(content, text="Task Type:", bg=self.colors['bg_dark'], fg=self.colors['text'], font=('Segoe UI', 11)).pack(anchor='w', pady=(10, 5))
        task_type = ttk.Combobox(content, values=[
            "Bell State (Entanglement)",
            "Grover Search",
            "Quantum Fourier Transform",
            "Superdense Coding",
            "Random Circuit",
            "Quantum Teleportation"
        ], font=('Segoe UI', 10), state='readonly')
        task_type.set("Bell State (Entanglement)")
        task_type.pack(fill=tk.X, pady=5)
        
        # Qubits
        tk.Label(content, text="Required Qubits:", bg=self.colors['bg_dark'], fg=self.colors['text'], font=('Segoe UI', 11)).pack(anchor='w', pady=(10, 5))
        qubits_frame = tk.Frame(content, bg=self.colors['bg_dark'])
        qubits_frame.pack(fill=tk.X, pady=5)
        
        qubits = tk.Scale(qubits_frame, from_=2, to=20, orient=tk.HORIZONTAL, 
                         bg=self.colors['bg_medium'], fg=self.colors['text'],
                         highlightthickness=0, troughcolor=self.colors['bg_light'])
        qubits.set(3)
        qubits.pack(fill=tk.X)
        
        # Priority
        tk.Label(content, text="Priority:", bg=self.colors['bg_dark'], fg=self.colors['text'], font=('Segoe UI', 11)).pack(anchor='w', pady=(10, 5))
        priority = ttk.Combobox(content, values=["LOW", "MEDIUM", "HIGH", "CRITICAL"], 
                               font=('Segoe UI', 10), state='readonly')
        priority.set("MEDIUM")
        priority.pack(fill=tk.X, pady=5)
        
        def submit():
            num_qubits = qubits.get()
            task_name = task_type.get().split()[0]
            
            task = QuantumTask(
                id=f"{task_name}_{int(time.time())}",
                required_qubits=num_qubits,
                estimated_duration=100.0,
                priority=TaskPriority[priority.get()],
                circuit_depth=50
            )
            self.scheduler.submit_task(task)
            
            self.log_evolution(f"📝 Task submitted: {task.id} ({num_qubits} qubits, {priority.get()} priority)")
            
            messagebox.showinfo("Task Submitted", 
                              f"✓ Task: {task.id}\n"
                              f"✓ Qubits: {num_qubits}\n"
                              f"✓ Priority: {priority.get()}\n"
                              f"✓ Queue position: {self.scheduler.get_metrics()['queue_length']}")
            task_win.destroy()
        
        # Submit button
        submit_btn = tk.Frame(content, bg=self.colors['success'], cursor='hand2')
        submit_btn.pack(fill=tk.X, pady=20)
        
        submit_label = tk.Label(
            submit_btn,
            text="Submit Task to Queue",
            bg=self.colors['success'],
            fg='white',
            font=('Segoe UI', 12, 'bold'),
            cursor='hand2',
            pady=12
        )
        submit_label.pack()
        
        submit_btn.bind('<Button-1>', lambda e: submit())
        submit_label.bind('<Button-1>', lambda e: submit())
    
    def force_evolution(self):
        """Force an evolution cycle"""
        self.log_evolution("🧬 Forcing evolution cycle...")
        self.evolution_engine.evolve(self.kernel, self.scheduler, self.error_corrector)
        summary = self.evolution_engine.get_evolution_summary()
        self.log_evolution(f"✓ Evolution complete - Generation {summary['generation']}")
        messagebox.showinfo("Evolution Complete", f"Generation {summary['generation']}\nPerformance: {summary['best_performance']:.4f}")
    
    def show_evolution_history(self):
        """Show evolution history"""
        history_win = tk.Toplevel(self.root)
        history_win.title("Evolution History")
        history_win.geometry("600x400")
        history_win.configure(bg='#1e1e2e')
        
        text = tk.Text(history_win, bg='#1e1e2e', fg='#00ff00', font=('Courier', 10))
        text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        for entry in self.evolution_log:
            text.insert(tk.END, entry + "\n")
    
    def show_start_menu(self):
        """Show start menu"""
        menu = tk.Toplevel(self.root)
        menu.title("Start Menu")
        menu.geometry("300x400")
        menu.configure(bg='#2e2e3e')
        
        tk.Label(menu, text="Quantum OS", bg='#2e2e3e', fg='white', font=('Arial', 16, 'bold')).pack(pady=20)
        
        buttons = [
            ("📊 System Monitor", self.open_system_monitor),
            ("🧬 Evolution Console", self.open_evolution_console),
            ("⚡ Qubit Visualizer", self.open_qubit_visualizer),
            ("📝 New Task", self.new_task_window),
            ("❌ Exit", self.exit_os)
        ]
        
        for text, command in buttons:
            tk.Button(
                menu,
                text=text,
                command=lambda c=command, m=menu: (c(), m.destroy()),
                bg='#5e5eff',
                fg='white',
                font=('Arial', 11),
                width=20
            ).pack(pady=5)
    
    def show_about(self):
        """Show about dialog"""
        messagebox.showinfo(
            "About Quantum OS",
            "Quantum OS v1.0\n\n"
            "Self-Evolving Quantum Operating System\n\n"
            "The OS that redesigns itself using AI:\n"
            "• Memory Architecture\n"
            "• Qubit Scheduling\n"
            "• Error Correction\n"
            "• Instruction Language\n\n"
            "Powered by AI Evolution Engine"
        )
    
    def log_evolution(self, message):
        """Log evolution event"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        entry = f"[{timestamp}] {message}"
        self.evolution_log.append(entry)
        if hasattr(self, 'evolution_text'):
            self.evolution_text.insert(tk.END, entry + "\n")
            self.evolution_text.see(tk.END)
    
    def update_clock(self):
        """Update taskbar clock with modern styling"""
        current_time = datetime.now().strftime("%I:%M %p")
        current_date = datetime.now().strftime("%b %d, %Y")
        self.clock_label.config(text=current_time)
        self.date_label.config(text=current_date)
        
        # Update performance indicator
        self.draw_performance_indicator()
        
        self.root.after(1000, self.update_clock)
    
    def draw_performance_indicator(self):
        """Draw mini performance graph in taskbar"""
        self.perf_canvas.delete('all')
        
        metrics = self.kernel.get_system_metrics()
        utilization = metrics['utilization']
        
        # Draw bar
        bar_width = 180
        bar_height = 20
        x, y = 10, 10
        
        self.perf_canvas.create_rectangle(
            x, y, x + bar_width, y + bar_height,
            fill=self.colors['bg_dark'], outline=''
        )
        
        # Fill based on utilization
        fill_width = int(bar_width * utilization)
        color = self.colors['success'] if utilization < 0.7 else self.colors['warning'] if utilization < 0.9 else self.colors['danger']
        
        self.perf_canvas.create_rectangle(
            x, y, x + fill_width, y + bar_height,
            fill=color, outline=''
        )
        
        # Text
        self.perf_canvas.create_text(
            x + bar_width // 2, y + bar_height // 2,
            text=f"CPU: {utilization*100:.0f}%",
            fill=self.colors['text'],
            font=('Segoe UI', 9, 'bold')
        )
    
    def update_ui(self):
        """Update UI elements with modern styling"""
        if not self.running:
            return
        
        # Update status with emoji indicators
        metrics = self.kernel.get_system_metrics()
        queue_len = self.scheduler.get_metrics()['queue_length']
        
        status_emoji = "🟢" if metrics['utilization'] < 0.8 else "🟡" if metrics['utilization'] < 0.95 else "🔴"
        
        self.status_label.config(
            text=f"{status_emoji} Qubits: {metrics['allocated_qubits']}/{metrics['total_qubits']} | "
                 f"Queue: {queue_len} | Gen: {self.evolution_engine.evolution_generation}"
        )
        
        # Update stats panel with modern formatting
        self.stats_text.delete(1.0, tk.END)
        self.stats_text.insert(tk.END, "\n")
        self.stats_text.insert(tk.END, "  ╔══════════════════════════════════╗\n")
        self.stats_text.insert(tk.END, "  ║   QUANTUM OS LIVE METRICS       ║\n")
        self.stats_text.insert(tk.END, "  ╚══════════════════════════════════╝\n\n")
        
        self.stats_text.insert(tk.END, f"  🔷 Total Qubits       {metrics['total_qubits']}\n")
        self.stats_text.insert(tk.END, f"  ⚡ Active Qubits      {metrics['allocated_qubits']}\n")
        self.stats_text.insert(tk.END, f"  📊 Utilization        {metrics['utilization']*100:.1f}%\n")
        self.stats_text.insert(tk.END, f"  📝 Task Queue         {queue_len}\n")
        self.stats_text.insert(tk.END, f"  ⚠️  Error Rate         {metrics['avg_error_rate']:.4f}\n")
        self.stats_text.insert(tk.END, f"  ⏱️  Coherence Time     {metrics['avg_coherence_time']:.1f} μs\n\n")
        
        self.stats_text.insert(tk.END, "  ╔══════════════════════════════════╗\n")
        self.stats_text.insert(tk.END, "  ║   AI EVOLUTION STATUS           ║\n")
        self.stats_text.insert(tk.END, "  ╚══════════════════════════════════╝\n\n")
        
        self.stats_text.insert(tk.END, f"  🧬 Generation         {self.evolution_engine.evolution_generation}\n")
        self.stats_text.insert(tk.END, f"  🏆 Best Performance   {self.evolution_engine.best_performance:.4f}\n")
        self.stats_text.insert(tk.END, f"  🔧 Scheduler Policy   {self.scheduler.scheduling_policy}\n")
        
        self.root.after(1000, self.update_ui)
    
    def animate_background(self):
        """Animate background with particles"""
        if not hasattr(self, 'particles'):
            self.particles = []
            import random
            for _ in range(30):
                self.particles.append({
                    'x': random.randint(0, 1400),
                    'y': random.randint(0, 900),
                    'vx': random.uniform(-0.5, 0.5),
                    'vy': random.uniform(-0.5, 0.5),
                    'size': random.randint(1, 3)
                })
        
        self.bg_canvas.delete('particle')
        
        for p in self.particles:
            p['x'] += p['vx']
            p['y'] += p['vy']
            
            if p['x'] < 0 or p['x'] > 1400:
                p['vx'] *= -1
            if p['y'] < 0 or p['y'] > 900:
                p['vy'] *= -1
            
            self.bg_canvas.create_oval(
                p['x'], p['y'], p['x'] + p['size'], p['y'] + p['size'],
                fill=self.colors['accent'], outline='', tags='particle'
            )
        
        self.root.after(50, self.animate_background)
    
    def animate_mini_qubits(self):
        """Animate mini qubit visualization on desktop"""
        if not self.running:
            return
        
        self.mini_qubit_canvas.delete('all')
        
        # Draw title
        self.mini_qubit_canvas.create_text(
            250, 20,
            text="⚡ Qubit Activity Monitor",
            fill=self.colors['text'],
            font=('Segoe UI', 12, 'bold')
        )
        
        # Draw qubits as bars
        metrics = self.kernel.get_system_metrics()
        bar_width = 8
        spacing = 10
        start_x = 20
        start_y = 250
        
        for i in range(min(50, len(self.kernel.qubits))):
            qubit = self.kernel.qubits[i]
            x = start_x + i * spacing
            
            # Activity bar
            height = 180 if qubit.allocated else 50
            color = self.colors['success'] if qubit.allocated else self.colors['bg_light']
            
            self.mini_qubit_canvas.create_rectangle(
                x, start_y - height, x + bar_width, start_y,
                fill=color, outline=''
            )
        
        # Stats overlay
        self.mini_qubit_canvas.create_text(
            250, 270,
            text=f"Active: {metrics['allocated_qubits']}/{metrics['total_qubits']} qubits",
            fill=self.colors['text_dim'],
            font=('Segoe UI', 10)
        )
        
        self.root.after(100, self.animate_mini_qubits)
    
    def os_loop(self):
        """Background OS operations - ACTUALLY EXECUTES QUANTUM CIRCUITS"""
        cycle = 0
        while self.running:
            # Submit random tasks periodically
            if cycle % 8 == 0:
                import random
                task_types = ["Bell", "Grover", "QFT", "Random"]
                task_type = random.choice(task_types)
                
                task = QuantumTask(
                    id=f"{task_type}_{cycle}",
                    required_qubits=random.randint(2, 8),
                    estimated_duration=random.uniform(50, 500),
                    priority=TaskPriority(random.randint(0, 3)),
                    circuit_depth=random.randint(10, 100)
                )
                self.scheduler.submit_task(task)
                self.log_evolution(f"📝 Auto-submitted: {task.id}")
            
            # Execute tasks from queue
            metrics = self.kernel.get_system_metrics()
            available = metrics['total_qubits'] - metrics['allocated_qubits']
            
            task = self.scheduler.schedule_next(available)
            if task:
                try:
                    # Allocate qubits
                    qubit_ids = self.kernel.allocate_qubits(task.required_qubits)
                    self.log_evolution(f"⚡ Executing: {task.id} on qubits {qubit_ids}")
                    
                    # Create appropriate circuit based on task name
                    circuit = QuantumCircuit(num_qubits=task.required_qubits)
                    
                    if "Bell" in task.id:
                        if task.required_qubits >= 2:
                            QuantumAlgorithms.bell_state(circuit)
                    elif "Grover" in task.id:
                        QuantumAlgorithms.grover_search(circuit, marked_state=0)
                    elif "QFT" in task.id:
                        QuantumAlgorithms.quantum_fourier_transform(circuit)
                    elif "Superdense" in task.id:
                        if task.required_qubits >= 2:
                            QuantumAlgorithms.superdense_coding(circuit, message='10')
                    elif "Teleportation" in task.id:
                        if task.required_qubits >= 3:
                            QuantumAlgorithms.quantum_teleportation(circuit)
                    else:
                        # Random circuit
                        for _ in range(5):
                            gate = random.choice(['H', 'X', 'Y', 'Z'])
                            qubit = random.randint(0, task.required_qubits - 1)
                            circuit.apply_gate(gate, qubit)
                    
                    # Execute circuit on OS qubits
                    result = self.executor.execute_circuit(circuit, qubit_ids)
                    
                    self.log_evolution(f"✓ Completed: {task.id} → |{result['result']}⟩")
                    
                    # Simulate execution time
                    time.sleep(0.5)
                    
                    # Check for errors and correct
                    qubit_states = [self.kernel.qubits[qid].state_vector for qid in qubit_ids]
                    syndromes = self.error_corrector.detect_errors(qubit_states)
                    if syndromes:
                        corrections = self.error_corrector.correct_errors(syndromes)
                        self.log_evolution(f"⚠️  Corrected {len(corrections)} errors")
                    
                    # Release qubits
                    self.kernel.release_qubits(qubit_ids)
                    
                except Exception as e:
                    self.log_evolution(f"❌ Error executing {task.id}: {str(e)}")
            
            # Evolve every 20 cycles
            if cycle > 0 and cycle % 20 == 0:
                self.log_evolution(f"🧬 Auto-evolution cycle {cycle}")
                self.evolution_engine.evolve(self.kernel, self.scheduler, self.error_corrector)
                summary = self.evolution_engine.get_evolution_summary()
                self.log_evolution(f"✓ Generation {summary['generation']} - Performance: {summary['best_performance']:.4f}")
            
            cycle += 1
            time.sleep(1)
    
    def exit_os(self):
        """Exit the OS"""
        if messagebox.askokcancel("Exit", "Are you sure you want to shut down Quantum OS?"):
            self.running = False
            self.root.quit()
    
    def run(self):
        """Start the GUI"""
        self.root.mainloop()


def main():
    os_gui = QuantumOSGUI()
    os_gui.run()


if __name__ == "__main__":
    main()
