import tkinter as tk
from tkinter import ttk, messagebox
import items, usage, purchase_orders, users, db

CURRENT_USER = None

# ------------------ Modern Color Scheme ------------------
COLORS = {
    'primary': '#4285f4',
    'primary_hover': '#3367d6',
    'secondary': '#34a853',
    'secondary_hover': '#2d8f47',
    'danger': '#ea4335',
    'danger_hover': '#d33b2c',
    'warning': '#fbbc04',
    'warning_hover': '#f9ab00',
    'purple': '#9c27b0',
    'purple_hover': '#8e24aa',
    'dark': '#202124',
    'medium': '#5f6368',
    'light': '#9aa0a6',
    'lighter': '#f1f3f4',
    'lightest': '#ffffff',
    'background': '#f8f9fa',
    'card_shadow': '#dadce0',
}

# ------------------ Modern Button Component ------------------
class ModernButton:
    def __init__(self, parent, text, command, style='primary', width=120, height=36):
        self.parent = parent
        self.command = command
        
        styles = {
            'primary': {'bg': COLORS['primary'], 'hover': COLORS['primary_hover'], 'fg': COLORS['lightest']},
            'secondary': {'bg': COLORS['secondary'], 'hover': COLORS['secondary_hover'], 'fg': COLORS['lightest']},
            'danger': {'bg': COLORS['danger'], 'hover': COLORS['danger_hover'], 'fg': COLORS['lightest']},
            'warning': {'bg': COLORS['warning'], 'hover': COLORS['warning_hover'], 'fg': COLORS['dark']},
        }
        
        self.style_config = styles.get(style, styles['primary'])
        
        self.shadow_frame = tk.Frame(parent, bg=COLORS['card_shadow'], bd=0)
        self.frame = tk.Frame(self.shadow_frame, bg=self.style_config['bg'], cursor='hand2', 
                             relief='flat', bd=0, highlightthickness=0)
        self.frame.pack(padx=(0, 2), pady=(0, 2), fill='both', expand=True)
        self.frame.configure(width=width, height=height)
        self.frame.pack_propagate(False)
        
        self.shadow_frame.configure(width=width+2, height=height+2)
        self.shadow_frame.pack_propagate(False)
        
        self.label = tk.Label(
            self.frame, 
            text=text, 
            bg=self.style_config['bg'], 
            fg=self.style_config['fg'],
            font=('Segoe UI', 9, 'bold'),
            cursor='hand2',
            bd=0,
            highlightthickness=0
        )
        self.label.place(relx=0.5, rely=0.5, anchor='center')
        
        self.bind_events()
    
    def bind_events(self):
        widgets = [self.frame, self.label]
        for widget in widgets:
            widget.bind('<Button-1>', lambda e: self.command())
            widget.bind('<Enter>', self.on_enter)
            widget.bind('<Leave>', self.on_leave)
    
    def on_enter(self, e):
        self.frame.config(bg=self.style_config['hover'])
        self.label.config(bg=self.style_config['hover'])
    
    def on_leave(self, e):
        self.frame.config(bg=self.style_config['bg'])
        self.label.config(bg=self.style_config['bg'])
    
    def pack(self, **kwargs):
        return self.shadow_frame.pack(**kwargs)
    
    def grid(self, **kwargs):
        return self.shadow_frame.grid(**kwargs)

# ------------------ Card Components ------------------
def create_stat_card(parent, value, label_text, icon, color):
    """Create statistics card with value, label, and icon - fixed text visibility"""
    card_shadow = tk.Frame(parent, bg=COLORS['card_shadow'], bd=0)
    card_frame = tk.Frame(card_shadow, bg=color, bd=0, relief='flat', height=90)
    card_frame.pack(padx=(0, 3), pady=(0, 3), fill='both', expand=True)
    card_frame.pack_propagate(False)
    
    content = tk.Frame(card_frame, bg=color)
    content.pack(fill='both', expand=True, padx=18, pady=14)
    
    # Icon on the right - smaller to give more space for text
    tk.Label(content, text=icon, font=('Segoe UI', 24), 
            bg=color, fg=COLORS['lightest']).pack(side='right', padx=(12, 0))
    
    # Text on the left with value and label - more space allocated
    text_frame = tk.Frame(content, bg=color)
    text_frame.pack(side='left', fill='both', expand=True)
    
    # Large value
    tk.Label(text_frame, text=str(value), font=('Segoe UI', 22, 'bold'), 
            bg=color, fg=COLORS['lightest']).pack(anchor='w')
    # Descriptive label below - ensure it's fully visible
    tk.Label(text_frame, text=label_text, font=('Segoe UI', 9), 
            bg=color, fg=COLORS['lightest'], wraplength=200, justify='left').pack(anchor='w', pady=(3, 0))
    
    return card_shadow

def create_content_card(parent, title="", padding=20):
    shadow_frame = tk.Frame(parent, bg=COLORS['card_shadow'], bd=0)
    card_frame = tk.Frame(shadow_frame, bg=COLORS['lightest'], bd=0, relief='flat')
    card_frame.pack(padx=(0, 3), pady=(0, 3), fill='both', expand=True)
    
    if title:
        title_frame = tk.Frame(card_frame, bg=COLORS['lightest'])
        title_frame.pack(fill='x', padx=padding, pady=(padding, 0))
        
        tk.Label(title_frame, text=title, bg=COLORS['lightest'], 
                fg=COLORS['dark'], font=('Segoe UI', 13, 'bold')).pack(anchor='w')
    
    content_frame = tk.Frame(card_frame, bg=COLORS['lightest'])
    content_frame.pack(fill='both', expand=True, padx=padding, pady=padding)
    
    return shadow_frame, content_frame

def create_modern_entry(parent):
    entry_frame = tk.Frame(parent, bg=COLORS['lightest'], bd=1, relief='solid')
    entry_frame.configure(highlightcolor=COLORS['primary'], highlightthickness=1)
    
    entry = tk.Entry(entry_frame, font=('Segoe UI', 10), bg=COLORS['lightest'], 
                    fg=COLORS['dark'], bd=0, highlightthickness=0)
    entry.pack(padx=10, pady=8, fill='x')
    
    return entry_frame, entry

# ------------------ Apply Modern Theme ------------------
def apply_modern_style(root=None):
    style = ttk.Style()
    try: 
        style.theme_use("clam")
    except: 
        pass
    
    if root:
        root.configure(bg=COLORS['background'])
    
    style.configure("Modern.TCombobox",
                   font=('Segoe UI', 10),
                   fieldbackground=COLORS['lightest'],
                   background=COLORS['lightest'],
                   borderwidth=1,
                   relief='solid')

# ------------------ Modern Login Screen ------------------
def show_login(root):
    root.title("Hotel Inventory Management System")
    root.state('zoomed')
    apply_modern_style(root)
    
    main_container = tk.Frame(root, bg=COLORS['background'])
    main_container.pack(fill='both', expand=True)
    
    left_panel = tk.Frame(main_container, width=500)
    left_panel.pack(side='left', fill='y', padx=0, pady=0)
    left_panel.pack_propagate(False)
    
    gradient_colors = ['#4285f4', '#5a91f5', '#6c9df6', '#7ea9f7', '#90b5f8']
    for i, color in enumerate(gradient_colors):
        gradient_frame = tk.Frame(left_panel, bg=color, height=200)
        gradient_frame.pack(fill='x')
    
    overlay = tk.Frame(left_panel, bg='')
    overlay.place(x=0, y=0, relwidth=1, relheight=1)
    overlay.configure(bg=gradient_colors[2])
    
    brand_frame = tk.Frame(overlay, bg=gradient_colors[2])
    brand_frame.pack(expand=True, fill='both', padx=50, pady=50)
    
    tk.Label(brand_frame, text="🏨", font=('Segoe UI', 70), 
            bg=gradient_colors[2], fg=COLORS['lightest']).pack(pady=(60, 25))
    
    tk.Label(brand_frame, text="Hotel Inventory", 
            font=('Segoe UI', 26, 'bold'), 
            bg=gradient_colors[2], fg=COLORS['lightest']).pack(pady=(0, 10))
    
    tk.Label(brand_frame, text="Management System", 
            font=('Segoe UI', 16), 
            bg=gradient_colors[2], fg=COLORS['lightest']).pack(pady=(0, 30))
    
    description = ("Streamline your hotel operations with our\ncomprehensive inventory solution")
    
    tk.Label(brand_frame, text=description, 
            font=('Segoe UI', 12), 
            bg=gradient_colors[2], fg=COLORS['lightest'],
            justify='center').pack(pady=30)
    
    right_panel = tk.Frame(main_container, bg=COLORS['background'])
    right_panel.pack(side='right', fill='both', expand=True)
    
    login_container = tk.Frame(right_panel, bg=COLORS['background'])
    login_container.pack(expand=True)
    
    login_card, login_content = create_content_card(login_container, "", padding=40)
    login_card.pack(expand=True, padx=100, pady=100)
    
    tk.Label(login_content, text="Welcome Back", 
            font=('Segoe UI', 18, 'bold'), 
            bg=COLORS['lightest'], fg=COLORS['dark']).pack(pady=(15, 8))
    
    tk.Label(login_content, text="Please sign in to your account", 
            font=('Segoe UI', 11), 
            bg=COLORS['lightest'], fg=COLORS['medium']).pack(pady=(0, 30))
    
    tk.Label(login_content, text="Username", 
            font=('Segoe UI', 10, 'bold'), 
            bg=COLORS['lightest'], fg=COLORS['dark']).pack(anchor='w', pady=(0, 6))
    
    username_frame, username_entry = create_modern_entry(login_content)
    username_frame.pack(fill='x', pady=(0, 20))
    
    tk.Label(login_content, text="Password", 
            font=('Segoe UI', 10, 'bold'), 
            bg=COLORS['lightest'], fg=COLORS['dark']).pack(anchor='w', pady=(0, 6))
    
    password_frame, password_entry = create_modern_entry(login_content)
    password_entry.config(show="*")
    password_frame.pack(fill='x', pady=(0, 30))
    
    def attempt_login():
        username = username_entry.get().strip()
        password = password_entry.get()
        user = users.authenticate(username, password)
        if user:
            global CURRENT_USER
            CURRENT_USER = user
            for widget in root.winfo_children(): 
                widget.destroy()
            show_dashboard(root)
        else:
            messagebox.showerror("Login Failed", "Invalid username or password")
    
    login_btn = ModernButton(login_content, "Sign In", attempt_login, 
                            style='primary', width=150, height=40)
    login_btn.pack(pady=25)
    
    root.bind('<Return>', lambda e: attempt_login())
    username_entry.focus()

# ------------------ Logout Function ------------------
def logout(root):
    if messagebox.askyesno("Confirm Logout", "Are you sure you want to logout?"):
        global CURRENT_USER
        CURRENT_USER = None
        for w in root.winfo_children(): 
            w.destroy()
        show_login(root)
# ------------------ Modern Dashboard ------------------
def show_dashboard(root):
    root.title("Hotel Inventory Management System")
    root.state("zoomed")
    apply_modern_style(root)
    
    main_container = tk.Frame(root, bg=COLORS['background'])
    main_container.pack(fill='both', expand=True)
    
    # Header
    header_frame = tk.Frame(main_container, bg=COLORS['lightest'], height=65)
    header_frame.pack(fill='x', padx=15, pady=(15, 0))
    header_frame.pack_propagate(False)
    
    header_shadow = tk.Frame(main_container, bg=COLORS['card_shadow'], height=2)
    header_shadow.pack(fill='x', padx=15)
    
    header_content = tk.Frame(header_frame, bg=COLORS['lightest'])
    header_content.pack(fill='both', expand=True, padx=25, pady=10)
    
    # Logo section
    logo_frame = tk.Frame(header_content, bg=COLORS['lightest'])
    logo_frame.pack(side='left')
    
    tk.Label(logo_frame, text="🏨", font=('Segoe UI', 24), bg=COLORS['lightest']).pack(side='left', padx=(0, 12))
    
    title_frame = tk.Frame(logo_frame, bg=COLORS['lightest'])
    title_frame.pack(side='left')
    
    tk.Label(title_frame, text="Hotel Inventory", font=('Segoe UI', 13, 'bold'), 
            bg=COLORS['lightest'], fg=COLORS['dark']).pack(anchor='w')
    tk.Label(title_frame, text="Management System", font=('Segoe UI', 9), 
            bg=COLORS['lightest'], fg=COLORS['medium']).pack(anchor='w')
    
    # User section
    user_frame = tk.Frame(header_content, bg=COLORS['lightest'])
    user_frame.pack(side='right')
    
    user_info_frame = tk.Frame(user_frame, bg=COLORS['lightest'])
    user_info_frame.pack(side='left', padx=(0, 15))
    
    tk.Label(user_info_frame, text=CURRENT_USER.get('username', 'admin'), 
            font=('Segoe UI', 10, 'bold'), bg=COLORS['lightest'], fg=COLORS['dark']).pack(anchor='w')
    tk.Label(user_info_frame, text=CURRENT_USER.get('role', 'Administrator'), 
            font=('Segoe UI', 9), bg=COLORS['lightest'], fg=COLORS['medium']).pack(anchor='w')
    
    logout_btn = ModernButton(user_frame, "Logout", lambda: logout(root), 
                             style='danger', width=80, height=32)
    logout_btn.pack(side='right')
    
    # Content area
    content_frame = tk.Frame(main_container, bg=COLORS['background'])
    content_frame.pack(fill='both', expand=True, padx=15, pady=15)
    
    # Tab navigation
    tab_nav = tk.Frame(content_frame, bg=COLORS['background'])
    tab_nav.pack(fill='x', pady=(0, 15))
    
    current_tab = tk.StringVar(value="inventory")
    
    def switch_tab(tab_name):
        current_tab.set(tab_name)
        inventory_content.pack_forget()
        usage_content.pack_forget()
        purchase_content.pack_forget()
        
        if tab_name == "inventory":
            inventory_content.pack(fill='both', expand=True)
            root.after(100, refresh_items)  # Delay to ensure proper rendering
        elif tab_name == "usage":
            usage_content.pack(fill='both', expand=True)
            refresh_usage()
        elif tab_name == "purchase":
            purchase_content.pack(fill='both', expand=True)
            refresh_po()
    
    # Tab buttons
    tab_buttons_frame = tk.Frame(tab_nav, bg=COLORS['background'])
    tab_buttons_frame.pack(side='left')
    
    inventory_btn = ModernButton(tab_buttons_frame, "📦 Inventory Items", 
                                lambda: switch_tab("inventory"), style='primary', width=140, height=36)
    inventory_btn.pack(side='left', padx=(0, 8))
    
    usage_btn = ModernButton(tab_buttons_frame, "📝 Usage Tracking", 
                            lambda: switch_tab("usage"), style='primary', width=140, height=36)
    usage_btn.pack(side='left', padx=(0, 8))
    
    purchase_btn = ModernButton(tab_buttons_frame, "🛒 Purchase Orders", 
                               lambda: switch_tab("purchase"), style='primary', width=140, height=36)
    purchase_btn.pack(side='left')
    
    # Statistics Cards with descriptive labels - proper height
    stats_frame = tk.Frame(content_frame, bg=COLORS['background'], height=95)
    stats_frame.pack(fill='x', pady=(0, 15))
    stats_frame.pack_propagate(False)
    
    def update_statistics():
        for widget in stats_frame.winfo_children():
            widget.destroy()
        
        try:
            item_data = items.read_items()
            total_items = len(item_data)
            low_stock = sum(1 for item in item_data if item['quantity'] <= item['reorder_level'])
            total_value = sum(item['quantity'] * float(item['unit_price']) for item in item_data)
            
            cur, conn = db.get_cursor()
            cur.execute("SELECT COUNT(*) FROM purchase_orders WHERE status = 'Pending'")
            result = cur.fetchone()
            pending_orders = result[0] if result else 0
            cur.close()
            conn.close()
            
            stats_grid = tk.Frame(stats_frame, bg=COLORS['background'])
            stats_grid.pack(fill='both', expand=True)
            
            # Create stat cards with clear labels
            card1 = create_stat_card(stats_grid, total_items, "Total Items", "📦", COLORS['primary'])
            card1.pack(side='left', fill='both', expand=True, padx=(0, 12))
            
            card2 = create_stat_card(stats_grid, low_stock, "Low Stock Items", "⚠️", COLORS['warning'])  
            card2.pack(side='left', fill='both', expand=True, padx=(0, 12))
            
            card3 = create_stat_card(stats_grid, f"${total_value:,.1f}", "Total Value", "💰", COLORS['secondary'])
            card3.pack(side='left', fill='both', expand=True, padx=(0, 12))
            
            card4 = create_stat_card(stats_grid, pending_orders, "Pending Orders", "🛒", COLORS['purple'])
            card4.pack(side='left', fill='both', expand=True)
            
        except Exception as e:
            print(f"Stats error: {e}")
    
    # ------------------ Inventory Items Content - Scrollable 3-Column Grid ------------------
    inventory_content = tk.Frame(content_frame, bg=COLORS['background'])
    
    # Create scrollable canvas
    canvas_container = tk.Frame(inventory_content, bg=COLORS['background'])
    canvas_container.pack(fill='both', expand=True)
    
    items_canvas = tk.Canvas(canvas_container, bg=COLORS['background'], highlightthickness=0)
    items_scrollbar = ttk.Scrollbar(canvas_container, orient="vertical", command=items_canvas.yview)
    scrollable_frame = tk.Frame(items_canvas, bg=COLORS['background'])
    
    def on_frame_configure(event=None):
        items_canvas.configure(scrollregion=items_canvas.bbox("all"))
        # Update canvas window width to match canvas width
        canvas_width = items_canvas.winfo_width()
        if canvas_width > 1:  # Only update if canvas has been rendered
            items_canvas.itemconfig(canvas_window, width=canvas_width)
    
    scrollable_frame.bind("<Configure>", on_frame_configure)
    canvas_window = items_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    items_canvas.configure(yscrollcommand=items_scrollbar.set)
    
    # Bind canvas resize to update window width
    def on_canvas_configure(event):
        canvas_width = event.width
        items_canvas.itemconfig(canvas_window, width=canvas_width)
    
    items_canvas.bind("<Configure>", on_canvas_configure)
    
    # Mouse wheel scrolling
    def _on_mouse_wheel(event):
        items_canvas.yview_scroll(-1 * int(event.delta / 120), "units")
    
    items_canvas.bind("<Enter>", lambda e: items_canvas.bind_all("<MouseWheel>", _on_mouse_wheel))
    items_canvas.bind("<Leave>", lambda e: items_canvas.unbind_all("<MouseWheel>"))
    
    items_canvas.pack(side="left", fill="both", expand=True)
    items_scrollbar.pack(side="right", fill="y")
    
    def create_item_card(parent, item_data):
        """Create bigger item card that fills horizontal space - without stock level bar"""
        card_shadow, card_content = create_content_card(parent, padding=20)
        
        # Item header
        header = tk.Frame(card_content, bg=COLORS['lightest'])
        header.pack(fill='x', pady=(0, 12))
        
        tk.Label(header, text=item_data['name'], font=('Segoe UI', 12, 'bold'), 
                bg=COLORS['lightest'], fg=COLORS['dark']).pack(side='left')
        
        # Stock status badge
        stock_ok = item_data['quantity'] > item_data['reorder_level']
        status_text = "In Stock" if stock_ok else "Low Stock"
        status_color = COLORS['secondary'] if stock_ok else COLORS['danger']
        
        status_label = tk.Label(header, text=status_text, font=('Segoe UI', 9, 'bold'), 
                bg=status_color, fg=COLORS['lightest'], padx=10, pady=3)
        status_label.pack(side='right')
        
        # Category
        tk.Label(card_content, text=item_data['category'], font=('Segoe UI', 10), 
                bg=COLORS['lightest'], fg=COLORS['medium']).pack(anchor='w', pady=(0, 15))
        
        # Stats in 2x2 grid
        stats_frame = tk.Frame(card_content, bg=COLORS['lightest'])
        stats_frame.pack(fill='x')
        
        # Row 1
        row1 = tk.Frame(stats_frame, bg=COLORS['lightest'])
        row1.pack(fill='x', pady=(0, 10))
        
        # Quantity
        qty_frame = tk.Frame(row1, bg=COLORS['lightest'])
        qty_frame.pack(side='left', fill='x', expand=True)
        tk.Label(qty_frame, text="Quantity:", font=('Segoe UI', 9), 
                bg=COLORS['lightest'], fg=COLORS['medium']).pack(anchor='w')
        tk.Label(qty_frame, text=str(item_data['quantity']), font=('Segoe UI', 16, 'bold'), 
                bg=COLORS['lightest'], fg=COLORS['dark']).pack(anchor='w')
        
        # Unit Price
        price_frame = tk.Frame(row1, bg=COLORS['lightest'])
        price_frame.pack(side='left', fill='x', expand=True)
        tk.Label(price_frame, text="Unit Price:", font=('Segoe UI', 9), 
                bg=COLORS['lightest'], fg=COLORS['medium']).pack(anchor='w')
        tk.Label(price_frame, text=f"${float(item_data['unit_price']):.2f}", font=('Segoe UI', 16, 'bold'), 
                bg=COLORS['lightest'], fg=COLORS['dark']).pack(anchor='w')
        
        # Row 2
        row2 = tk.Frame(stats_frame, bg=COLORS['lightest'])
        row2.pack(fill='x')
        
        # Total Value
        total_frame = tk.Frame(row2, bg=COLORS['lightest'])
        total_frame.pack(side='left', fill='x', expand=True)
        tk.Label(total_frame, text="Total Value:", font=('Segoe UI', 9), 
                bg=COLORS['lightest'], fg=COLORS['medium']).pack(anchor='w')
        total_val = item_data['quantity'] * float(item_data['unit_price'])
        tk.Label(total_frame, text=f"${total_val:.2f}", font=('Segoe UI', 16, 'bold'), 
                bg=COLORS['lightest'], fg=COLORS['primary']).pack(anchor='w')
        
        # Reorder Level
        reorder_frame = tk.Frame(row2, bg=COLORS['lightest'])
        reorder_frame.pack(side='left', fill='x', expand=True)
        tk.Label(reorder_frame, text="Reorder Level:", font=('Segoe UI', 9), 
                bg=COLORS['lightest'], fg=COLORS['medium']).pack(anchor='w')
        tk.Label(reorder_frame, text=str(item_data['reorder_level']), font=('Segoe UI', 16, 'bold'), 
                bg=COLORS['lightest'], fg=COLORS['dark']).pack(anchor='w')
        
        return card_shadow
    
    def refresh_items():
        # Clear all existing cards
        for widget in scrollable_frame.winfo_children():
            widget.destroy()
        
        try:
            item_data = items.read_items()
            
            if not item_data:
                no_data_label = tk.Label(scrollable_frame, text="No items found", 
                                       font=('Segoe UI', 14), bg=COLORS['background'], fg=COLORS['medium'])
                no_data_label.grid(row=0, column=0, columnspan=3, pady=50)
                return
            
            # Create 3-column grid
            num_cols = 3
            
            for idx, item in enumerate(item_data):
                row = idx // num_cols
                col = idx % num_cols
                
                card = create_item_card(scrollable_frame, item)
                # Grid with equal weights and proper padding
                card.grid(row=row, column=col, sticky='nsew', 
                         padx=(0, 15 if col < 2 else 0), pady=(0, 15))
            
            # Make columns expand equally to fill space
            for c in range(num_cols):
                scrollable_frame.grid_columnconfigure(c, weight=1, uniform="cols")
            
            # Update scroll region
            scrollable_frame.update_idletasks()
            items_canvas.configure(scrollregion=items_canvas.bbox("all"))
            
            update_statistics()
            
        except Exception as e:
            error_label = tk.Label(scrollable_frame, text=f"Error: {str(e)}", 
                                 font=('Segoe UI', 11), bg=COLORS['background'], fg=COLORS['danger'])
            error_label.grid(row=0, column=0, columnspan=3, pady=30)
            print(f"Error loading items: {e}")
    
    # ------------------ Usage Tracking Content ------------------
    usage_content = tk.Frame(content_frame, bg=COLORS['background'])
    
    usage_form_card, usage_form_content = create_content_card(usage_content, "📝 Record New Usage")
    usage_form_card.pack(fill='x', pady=(0, 15))
    
    form_grid = tk.Frame(usage_form_content, bg=COLORS['lightest'])
    form_grid.pack(fill='x', pady=8)
    
    # Remaining quantity label
    remaining_qty_label = tk.Label(form_grid, text="", font=('Segoe UI', 9, 'italic'), 
        bg=COLORS['lightest'], fg=COLORS['medium'])
    remaining_qty_label.grid(row=2, column=1, sticky='w', pady=(0, 12))
    
    tk.Label(form_grid, text="Item *", font=('Segoe UI', 9, 'bold'), 
            bg=COLORS['lightest'], fg=COLORS['dark']).grid(row=0, column=0, sticky='w', pady=4)
    usage_item_cb = ttk.Combobox(form_grid, state="readonly", width=20, style="Modern.TCombobox")
    usage_item_cb.grid(row=1, column=0, sticky='ew', padx=(0, 15), pady=(0, 12))
    
    tk.Label(form_grid, text="Quantity Used *", font=('Segoe UI', 9, 'bold'), 
            bg=COLORS['lightest'], fg=COLORS['dark']).grid(row=0, column=1, sticky='w', pady=4)
    usage_qty_frame, usage_qty = create_modern_entry(form_grid)
    usage_qty_frame.grid(row=1, column=1, sticky='ew', padx=(0, 15), pady=(0, 12))
    
    tk.Label(form_grid, text="Purpose *", font=('Segoe UI', 9, 'bold'), 
            bg=COLORS['lightest'], fg=COLORS['dark']).grid(row=0, column=2, sticky='w', pady=4)
    usage_purpose_frame, usage_purpose = create_modern_entry(form_grid)
    usage_purpose_frame.grid(row=1, column=2, sticky='ew', padx=(0, 15), pady=(0, 12))
    
    record_btn = ModernButton(form_grid, "Record Usage", lambda: do_log_usage(), 
                             style='warning', width=120, height=36)
    record_btn.grid(row=1, column=3, sticky='e', pady=(0, 12))
    
    form_grid.grid_columnconfigure(2, weight=1)
    
    def update_remaining_quantity(event=None):
        """Update the remaining quantity label when item is selected"""
        try:
            name = usage_item_cb.get()
            if not name:
                remaining_qty_label.config(text="")
                return
            item = next(i for i in items.read_items() if i['name'] == name)
            qty = item['quantity']
            # Color code based on stock level
            if qty <= item['reorder_level']:
                color = COLORS['danger']
                status = "⚠️ Low Stock"
            else:
                color = COLORS['secondary']
                status = "✓"
            remaining_qty_label.config(
            text=f"{status} Available: {qty} units",
            fg=color
        )
        except:
            remaining_qty_label.config(text="")

    usage_item_cb.bind("<<ComboboxSelected>>", update_remaining_quantity)
    
    def do_log_usage():
        try:
            name = usage_item_cb.get()
            if not name:
                messagebox.showwarning("Warning", "Please select an item")
                return
        
            qty_val = usage_qty.get().strip()
            if not qty_val:
                messagebox.showwarning("Warning", "Please enter quantity used")
                return
        
            try:
                qty_val = int(qty_val)
                if qty_val <= 0:
                    messagebox.showwarning("Warning", "Quantity must be greater than 0")
                    return
            except ValueError:
                messagebox.showwarning("Warning", "Please enter a valid number for quantity")
                return
        
            item_id = next(i['item_id'] for i in items.read_items() if i['name']==name)
            purpose_val = usage_purpose.get().strip() or None
        
            usage.log_usage(item_id, CURRENT_USER['user_id'], qty_val, purpose_val)
            messagebox.showinfo("Success", "Usage recorded successfully")
            usage_item_cb.set('')
            usage_qty.delete(0,'end')
            usage_purpose.delete(0,'end')
            remaining_qty_label.config(text="")
            refresh_items()
            refresh_usage()
            update_statistics()
        except ValueError as ve:
            messagebox.showerror("Validation Error", str(ve))
        except Exception as e: 
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    usage_history_card, usage_history_content = create_content_card(usage_content, "📊 Usage History")
    usage_history_card.pack(fill='both', expand=True)
    
    # Create scrollable canvas for usage history
    usage_canvas_frame = tk.Frame(usage_history_content, bg=COLORS['lightest'])
    usage_canvas_frame.pack(fill='both', expand=True)
    
    usage_canvas = tk.Canvas(usage_canvas_frame, bg=COLORS['lightest'], highlightthickness=0, height=400)
    usage_scrollbar = ttk.Scrollbar(usage_canvas_frame, orient="vertical", command=usage_canvas.yview)
    usage_scroll_frame = tk.Frame(usage_canvas, bg=COLORS['lightest'])
    
    def update_usage_scroll():
        usage_scroll_frame.update_idletasks()
        usage_canvas.configure(scrollregion=usage_canvas.bbox("all"))
    
    usage_scroll_frame.bind("<Configure>", lambda e: update_usage_scroll())
    usage_canvas_window = usage_canvas.create_window((0, 0), window=usage_scroll_frame, anchor="nw")
    usage_canvas.configure(yscrollcommand=usage_scrollbar.set)
    
    # Update window width when canvas resizes
    def on_usage_canvas_resize(event):
        canvas_width = event.width
        usage_canvas.itemconfig(usage_canvas_window, width=canvas_width)
    
    usage_canvas.bind("<Configure>", on_usage_canvas_resize)
    
    # Mouse wheel scrolling for usage
    def _usage_mouse_wheel(event):
        usage_canvas.yview_scroll(-1 * int(event.delta / 120), "units")
    
    usage_canvas.bind("<Enter>", lambda e: usage_canvas.bind_all("<MouseWheel>", _usage_mouse_wheel))
    usage_canvas.bind("<Leave>", lambda e: usage_canvas.unbind_all("<MouseWheel>"))
    
    usage_canvas.pack(side="left", fill="both", expand=True)
    usage_scrollbar.pack(side="right", fill="y")
    
    def refresh_usage():
        for widget in usage_scroll_frame.winfo_children():
            widget.destroy()
            
        try:
            cur, conn = db.get_cursor(dictionary=True)
            cur.execute("""
                SELECT u.usage_id, i.name AS item_name, us.username AS user_name, 
                       u.quantity_used, u.date_used, u.purpose
                FROM `usage` u
                JOIN items i ON u.item_id=i.item_id
                JOIN users us ON u.user_id=us.user_id
                ORDER BY u.usage_id DESC LIMIT 200
            """)
            rows = cur.fetchall()
            cur.close(); conn.close()
            
            if rows:
                # Header with proportional columns that fill width
                header_frame = tk.Frame(usage_scroll_frame, bg=COLORS['lighter'], height=35)
                header_frame.pack(fill='both', expand=True, pady=(0, 1))
                
                headers = ["Usage ID", "Item Name", "User", "Quantity", "Date Used", "Purpose"]
                weights = [1, 2, 1, 1, 2, 3]  # Proportional weights
                
                x_position = 0
                for i, (header, weight) in enumerate(zip(headers, weights)):
                    header_label = tk.Label(header_frame, text=header, font=('Segoe UI', 9, 'bold'), 
                            bg=COLORS['lighter'], fg=COLORS['dark'], anchor='w')
                    header_label.place(relx=x_position, rely=0.5, anchor='w', relwidth=weight/sum(weights))
                    x_position += weight/sum(weights)
                
                # Data rows with matching proportions
                for i, row in enumerate(rows):
                    row_bg = COLORS['lightest'] if i % 2 == 0 else COLORS['lighter']
                    row_frame = tk.Frame(usage_scroll_frame, bg=row_bg, height=32)
                    row_frame.pack(fill='both', expand=True, pady=(0, 1))
                    
                    values = [str(row['usage_id']), row['item_name'], row['user_name'], 
                             str(row['quantity_used']), str(row['date_used']), row['purpose'] or 'N/A']
                    
                    x_position = 0
                    for j, (value, weight) in enumerate(zip(values, weights)):
                        data_label = tk.Label(row_frame, text=value, font=('Segoe UI', 9), 
                                bg=row_bg, fg=COLORS['dark'], anchor='w')
                        data_label.place(relx=x_position, rely=0.5, anchor='w', relwidth=weight/sum(weights))
                        x_position += weight/sum(weights)
            else:
                tk.Label(usage_scroll_frame, text="No usage records found", 
                        font=('Segoe UI', 11), bg=COLORS['lightest'], fg=COLORS['medium']).pack(pady=40)
            
            usage_item_cb['values'] = [i['name'] for i in items.read_items()]
            
        except Exception as e:
            print(f"Error loading usage: {e}")
    
    # ------------------ Purchase Orders Content ------------------
    purchase_content = tk.Frame(content_frame, bg=COLORS['background'])
    
    po_form_card, po_form_content = create_content_card(purchase_content, "🛒 Create Purchase Order")
    po_form_card.pack(fill='x', pady=(0, 15))
    
    po_form_grid = tk.Frame(po_form_content, bg=COLORS['lightest'])
    po_form_grid.pack(fill='x', pady=8)
    
    tk.Label(po_form_grid, text="Item *", font=('Segoe UI', 9, 'bold'), 
            bg=COLORS['lightest'], fg=COLORS['dark']).grid(row=0, column=0, sticky='w', pady=4)
    po_item_cb = ttk.Combobox(po_form_grid, state="readonly", width=18, style="Modern.TCombobox")
    po_item_cb.grid(row=1, column=0, sticky='ew', padx=(0, 15), pady=(0, 12))
    
    tk.Label(po_form_grid, text="Supplier *", font=('Segoe UI', 9, 'bold'), 
            bg=COLORS['lightest'], fg=COLORS['dark']).grid(row=0, column=1, sticky='w', pady=4)
    po_supplier_frame, po_supplier_e = create_modern_entry(po_form_grid)
    po_supplier_frame.grid(row=1, column=1, sticky='ew', padx=(0, 15), pady=(0, 12))
    
    tk.Label(po_form_grid, text="Quantity *", font=('Segoe UI', 9, 'bold'), 
            bg=COLORS['lightest'], fg=COLORS['dark']).grid(row=0, column=2, sticky='w', pady=4)
    po_qty_frame, po_qty_e = create_modern_entry(po_form_grid)
    po_qty_frame.grid(row=1, column=2, sticky='ew', padx=(0, 15), pady=(0, 12))
    
    tk.Label(po_form_grid, text="Unit Price ($) *", font=('Segoe UI', 9, 'bold'), 
            bg=COLORS['lightest'], fg=COLORS['dark']).grid(row=0, column=3, sticky='w', pady=4)
    po_price_frame, po_price_e = create_modern_entry(po_form_grid)
    po_price_e.config(state="readonly", bg=COLORS['lighter'])
    po_price_frame.grid(row=1, column=3, sticky='ew', pady=(0, 12))
    
    create_po_btn = ModernButton(po_form_content, "Create Purchase Order", lambda: do_create_po(), 
                                style='primary', width=160, height=36)
    create_po_btn.pack(pady=8)
    
    po_form_grid.grid_columnconfigure(1, weight=1)
    
    def update_po_prices(event=None):
        try:
            name = po_item_cb.get()
            if not name:
                return
            item = next(i for i in items.read_items() if i['name']==name)
            unit_price = float(item['unit_price'])
            po_price_e.config(state="normal")
            po_price_e.delete(0,'end')
            po_price_e.insert(0, f"{unit_price:.2f}")
            po_price_e.config(state="readonly")
        except:
            pass
    
    po_item_cb.bind("<<ComboboxSelected>>", update_po_prices)
    
    def do_create_po():
        try:
            item_name = po_item_cb.get()
            if not item_name:
                messagebox.showwarning("Warning", "Please select an item")
                return
            item = next(i for i in items.read_items() if i['name']==item_name)
            supplier = po_supplier_e.get().strip()
            if not supplier:
                messagebox.showwarning("Warning", "Please enter supplier name")
                return
        
            qty_text = po_qty_e.get().strip()
            if not qty_text:
                messagebox.showwarning("Warning", "Please enter quantity")
                return
        
            try:
                qty = int(qty_text)
                if qty <= 0:
                    messagebox.showwarning("Warning", "Quantity must be greater than 0")
                    return
            except ValueError:
                messagebox.showwarning("Warning", "Please enter a valid number for quantity")
                return
        
            price = float(item['unit_price'])
            total_cost = qty * price
        
            # Confirmation popup
            confirm_msg = f"Are you sure you want to order?\n\n"
            confirm_msg += f"Item: {item_name}\n"
            confirm_msg += f"Quantity: {qty} units\n"
            confirm_msg += f"Supplier: {supplier}\n"
            confirm_msg += f"Unit Price: ${price:.2f}\n"
            confirm_msg += f"Total Cost: ${total_cost:.2f}"
        
            if not messagebox.askyesno("Confirm Purchase Order", confirm_msg):
                return
        
            purchase_orders.create_order(item['item_id'], supplier, qty, price, CURRENT_USER['user_id'])
            messagebox.showinfo("Success", "Purchase order created successfully!")
            po_item_cb.set('')
            po_supplier_e.delete(0,'end')
            po_qty_e.delete(0,'end')
            po_price_e.config(state="normal")
            po_price_e.delete(0,'end')
            po_price_e.config(state="readonly")
            refresh_po()
            update_statistics()
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    po_mgmt_card, po_mgmt_content = create_content_card(purchase_content, "📋 Purchase Orders Management")
    po_mgmt_card.pack(fill='both', expand=True)
    
    approve_frame = tk.Frame(po_mgmt_content, bg=COLORS['lightest'])
    approve_frame.pack(fill='x', pady=(0, 12))
    
    tk.Label(approve_frame, text="💡 Select an order from the table below and click 'Approve' to process it", 
            font=('Segoe UI', 9), bg=COLORS['lightest'], fg=COLORS['medium']).pack(side='left')
    
    approve_po_btn = ModernButton(approve_frame, "✅ Approve Selected Order", lambda: approve_selected_order(), 
                                 style='secondary', width=180, height=36)
    approve_po_btn.pack(side='right')
    
    # Create scrollable canvas for purchase orders
    po_canvas_frame = tk.Frame(po_mgmt_content, bg=COLORS['lightest'])
    po_canvas_frame.pack(fill='both', expand=True)
    
    po_canvas = tk.Canvas(po_canvas_frame, bg=COLORS['lightest'], highlightthickness=0)
    po_scrollbar = ttk.Scrollbar(po_canvas_frame, orient="vertical", command=po_canvas.yview)
    po_scroll_frame = tk.Frame(po_canvas, bg=COLORS['lightest'])
    
    po_scroll_frame.bind("<Configure>", lambda e: po_canvas.configure(scrollregion=po_canvas.bbox("all")))
    po_canvas_window = po_canvas.create_window((0, 0), window=po_scroll_frame, anchor="nw")
    po_canvas.configure(yscrollcommand=po_scrollbar.set)
    
    # Update window width when canvas resizes
    def on_po_canvas_resize(event):
        canvas_width = event.width
        po_canvas.itemconfig(po_canvas_window, width=canvas_width)
    
    po_canvas.bind("<Configure>", on_po_canvas_resize)
    
    # Mouse wheel scrolling for PO
    def _po_mouse_wheel(event):
        po_canvas.yview_scroll(-1 * int(event.delta / 120), "units")
    
    po_canvas.bind("<Enter>", lambda e: po_canvas.bind_all("<MouseWheel>", _po_mouse_wheel))
    po_canvas.bind("<Leave>", lambda e: po_canvas.unbind_all("<MouseWheel>"))
    
    po_canvas.pack(side="left", fill="both", expand=True)
    po_scrollbar.pack(side="right", fill="y")
    
    selected_po_id = tk.StringVar()
    
    def approve_selected_order():
        if not selected_po_id.get():
            messagebox.showinfo("Selection Required", "Please select an order to approve.")
            return
        
        try:
            purchase_orders.approve_order(int(selected_po_id.get()))
            messagebox.showinfo("Success", "Order approved and stock updated successfully!")
            refresh_po(); refresh_items(); update_statistics()
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def refresh_po():
        for widget in po_scroll_frame.winfo_children():
            widget.destroy()
            
        try:
            cur, conn = db.get_cursor(dictionary=True)
            cur.execute("""
                SELECT po.order_id, i.name AS item_name, po.supplier_name, po.quantity, po.unit_price,
                       (po.quantity * po.unit_price) AS total_price, po.order_date, po.status, u.username AS user_name
                FROM purchase_orders po
                JOIN items i ON po.item_id=i.item_id
                JOIN users u ON po.user_id=u.user_id
                ORDER BY po.order_id DESC LIMIT 200
            """)
            rows = cur.fetchall()
            cur.close(); conn.close()
            
            if rows:
                # Header with proportional columns that fill width
                header_frame = tk.Frame(po_scroll_frame, bg=COLORS['lighter'], height=35)
                header_frame.pack(fill='both', expand=True, pady=(0, 1))
                
                headers = ["Select", "Order ID", "Item Name", "Supplier", "Qty", "Unit Price", "Total", "Date", "Status", "User"]
                weights = [0.8, 1, 2, 1.5, 0.8, 1.2, 1.2, 2, 1.2, 1]  # Proportional weights
                
                x_position = 0
                for i, (header, weight) in enumerate(zip(headers, weights)):
                    header_label = tk.Label(header_frame, text=header, font=('Segoe UI', 9, 'bold'), 
                            bg=COLORS['lighter'], fg=COLORS['dark'], anchor='w')
                    header_label.place(relx=x_position, rely=0.5, anchor='w', relwidth=weight/sum(weights))
                    x_position += weight/sum(weights)
                
                # Data rows with matching proportions
                for i, row in enumerate(rows):
                    row_bg = COLORS['lightest'] if i % 2 == 0 else COLORS['lighter']
                    row_frame = tk.Frame(po_scroll_frame, bg=row_bg, height=32)
                    row_frame.pack(fill='both', expand=True, pady=(0, 1))
                    
                    # Radio button in first column
                    rb = tk.Radiobutton(row_frame, variable=selected_po_id, value=str(row['order_id']), 
                                       bg=row_bg, activebackground=row_bg)
                    rb.place(relx=0.01, rely=0.5, anchor='w')
                    
                    status_display = f"🟡 {row['status']}" if row['status'] == 'Pending' else f"🟢 {row['status']}"
                    
                    values = [str(row['order_id']), row['item_name'], row['supplier_name'], 
                             str(row['quantity']), f"${float(row['unit_price']):.2f}", f"${float(row['total_price']):.2f}",
                             str(row['order_date']), status_display, row['user_name']]
                    
                    x_position = weights[0]/sum(weights)  # Start after Select column
                    for j, (value, weight) in enumerate(zip(values, weights[1:])):
                        data_label = tk.Label(row_frame, text=value, font=('Segoe UI', 9), 
                                bg=row_bg, fg=COLORS['dark'], anchor='w')
                        data_label.place(relx=x_position, rely=0.5, anchor='w', relwidth=weight/sum(weights))
                        x_position += weight/sum(weights)
            else:
                tk.Label(po_scroll_frame, text="No purchase orders found", 
                        font=('Segoe UI', 11), bg=COLORS['lightest'], fg=COLORS['medium']).pack(pady=40)
            
            po_item_cb['values'] = [i['name'] for i in items.read_items()]
            
        except Exception as e:
            print(f"Error loading purchase orders: {e}")
    
    # Show initial tab
    inventory_content.pack(fill='both', expand=True)
    
    # Load initial data with delay for proper rendering
    root.after(100, lambda: (update_statistics(), refresh_items()))
    
    # Attach refresh functions to root
    root.refresh_items = refresh_items
    root.refresh_usage = refresh_usage
    root.refresh_po = refresh_po

# ------------------ Application Entry Point ------------------
if __name__ == "__main__":
    root = tk.Tk()
    show_login(root)
    root.mainloop()