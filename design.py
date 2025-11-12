# design.py
import tkinter as tk
from tkinter import ttk

class GlassStyle:
    def __init__(self):
        # Цветовая палитра в стиле стекла
        self.colors = {
            'primary': '#2C3E50',        # Темно-синий
            'secondary': '#34495E',      # Немного светлее primary
            'accent': '#3498DB',         # Синий акцент
            'success': '#27AE60',        # Зеленый для кнопок
            'text_primary': '#000000',   # Черный текст
            'text_secondary': '#2C3E50', # Темно-синий текст
            'glass_light': '#ECF0F1',    # Светло-серый для фона
            'glass_dark': '#BDC3C7',     # Серый для границ
            'border': '#95A5A6',         # Светло-серый для границ
            'white': '#FFFFFF',          # Белый
            'highlight': '#2980B9',      # Более темный синий для hover
            'selection_bg': '#3498DB',   # Цвет выделения фона
            'selection_fg': '#000000'    # Черный текст при выделении (ИСПРАВЛЕНИЕ)
        }
        
    def apply_glass_style(self, root):
        """Применяет стеклянный стиль ко всему приложению"""
        self.setup_root_window(root)
        self.create_styles()
        
    def setup_root_window(self, root):
        """Настраивает главное окно"""
        # Устанавливаем цвет фона
        root.configure(bg=self.colors['primary'])
        
    def create_styles(self):
        """Создает кастомные стили для виджетов"""
        style = ttk.Style()
        
        # Настройка стиля для фреймов
        style.configure('Glass.TFrame', 
                       background=self.colors['secondary'])
        
        style.configure('Glass.TLabelframe',
                       background=self.colors['secondary'],
                       foreground=self.colors['text_primary'],
                       relief='solid',
                       borderwidth=1)
        
        style.configure('Glass.TLabelframe.Label',
                       background=self.colors['secondary'],
                       foreground=self.colors['text_primary'],
                       font=('Segoe UI', 10, 'bold'))
        
        # Настройка стиля для кнопок (зеленые)
        style.configure('Glass.TButton',
                       background=self.colors['success'],
                       foreground=self.colors['text_primary'],
                       borderwidth=0,
                       focuscolor='none',
                       font=('Segoe UI', 9, 'bold'),
                       padding=(15, 8))
        
        style.map('Glass.TButton',
                 background=[('active', '#2ECC71'), 
                           ('pressed', '#229954')],
                 foreground=[('active', self.colors['text_primary'])]
        )
        
        # Настройка стиля для вкладок
        style.configure('Glass.TNotebook',
                       background=self.colors['primary'])
        
        style.configure('Glass.TNotebook.Tab',
                       background=self.colors['secondary'],
                       foreground=self.colors['text_primary'],
                       padding=(20, 8),
                       font=('Segoe UI', 9))
        
        style.map('Glass.TNotebook.Tab',
                 background=[('selected', self.colors['accent']),
                           ('active', self.colors['secondary'])],
                 foreground=[('selected', self.colors['text_primary']),
                           ('active', self.colors['text_primary'])]
        )
        
        # Настройка стиля для Treeview (таблиц) - ИСПРАВЛЕНИЕ ЦВЕТОВ ВЫДЕЛЕНИЯ
        style.configure('Glass.Treeview',
                       background=self.colors['white'],
                       foreground=self.colors['text_primary'],
                       fieldbackground=self.colors['white'],
                       borderwidth=1,
                       relief='solid',
                       font=('Segoe UI', 9))
        
        style.configure('Glass.Treeview.Heading',
                       background=self.colors['primary'],
                       foreground=self.colors['white'],
                       relief='raised',
                       borderwidth=1,
                       font=('Segoe UI', 9, 'bold'))
        
        # ОСНОВНОЕ ИСПРАВЛЕНИЕ: черный текст при выделении
        style.map('Glass.Treeview',
                 background=[('selected', self.colors['selection_bg'])],
                 foreground=[('selected', self.colors['selection_fg'])]  # Черный текст при выделении
        )
        
        # Настройка стиля для полей ввода
        style.configure('Glass.TEntry',
                       fieldbackground=self.colors['white'],
                       foreground=self.colors['text_primary'],
                       borderwidth=1,
                       relief='solid',
                       insertcolor=self.colors['text_primary'])
        
        style.configure('Glass.TCombobox',
                       fieldbackground=self.colors['white'],
                       foreground=self.colors['text_primary'],
                       background=self.colors['white'],
                       borderwidth=1,
                       relief='solid')
        
        # Настройка стиля для меток
        style.configure('Glass.TLabel',
                       background=self.colors['secondary'],
                       foreground=self.colors['text_primary'],
                       font=('Segoe UI', 9))
        
        # Настройка стиля для чекбоксов
        style.configure('Glass.TCheckbutton',
                       background=self.colors['secondary'],
                       foreground=self.colors['text_primary'],
                       focuscolor='none')
        
        # Настройка стиля для Scrollbar
        style.configure('Glass.Vertical.TScrollbar',
                       background=self.colors['primary'],
                       troughcolor=self.colors['secondary'],
                       borderwidth=0,
                       relief='flat')
        
    def create_glass_frame(self, parent, **kwargs):
        """Создает фрейм со стеклянным эффектом"""
        frame = ttk.Frame(parent, style='Glass.TFrame', **kwargs)
        return frame
        
    def create_glass_button(self, parent, text, command, **kwargs):
        """Создает кнопку со стеклянным эффектом"""
        button = ttk.Button(parent, text=text, command=command, 
                           style='Glass.TButton', **kwargs)
        return button
        
    def create_glass_label(self, parent, text, **kwargs):
        """Создает метку со стеклянным эффектом"""
        label = ttk.Label(parent, text=text, style='Glass.TLabel', **kwargs)
        return label
        
    def create_glass_entry(self, parent, **kwargs):
        """Создает поле ввода со стеклянным эффектом"""
        entry = ttk.Entry(parent, style='Glass.TEntry', **kwargs)
        return entry
        
    def create_glass_treeview(self, parent, columns=None, show='headings', **kwargs):
        """Создает таблицу со стеклянным эффектом"""
        # Создаем фрейм для таблицы и скроллбара
        container = self.create_glass_frame(parent)
        
        # Создаем treeview
        treeview = ttk.Treeview(container, columns=columns, show=show, 
                               style='Glass.Treeview', **kwargs)
        
        # Создаем скроллбар
        scrollbar = ttk.Scrollbar(container, orient='vertical', 
                                 command=treeview.yview, style='Glass.Vertical.TScrollbar')
        treeview.configure(yscrollcommand=scrollbar.set)
        
        # Размещаем элементы
        treeview.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        return treeview
        
    def create_glass_notebook(self, parent, **kwargs):
        """Создает блокнот со стеклянным эффектом"""
        notebook = ttk.Notebook(parent, style='Glass.TNotebook', **kwargs)
        return notebook

# Создаем глобальный экземпляр стиля
glass_style = GlassStyle()

def apply_glass_theme(root):
    """Применяет стеклянную тему к приложению"""
    return glass_style.apply_glass_style(root)