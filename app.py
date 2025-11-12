# app.py
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from models import Medication, Supplier, Sale, create_tables, db
import decimal
from design import apply_glass_theme, glass_style

class TextWithContextMenu(tk.Text):
    """Текстовое поле с контекстным меню"""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.configure(
            bg='#FFFFFF',
            fg='#000000',
            insertbackground='#000000',
            selectbackground='#3498DB',
            selectforeground='#000000',
            font=('Segoe UI', 9),
            relief='solid',
            borderwidth=1
        )
        self.create_context_menu()
        
    def create_context_menu(self):
        """Создает контекстное меню с основными командами"""
        self.context_menu = tk.Menu(self, tearoff=0, bg='#2C3E50', fg='#FFFFFF')
        self.context_menu.add_command(label="Вырезать", command=self.cut, accelerator="Ctrl+X")
        self.context_menu.add_command(label="Копировать", command=self.copy, accelerator="Ctrl+C")
        self.context_menu.add_command(label="Вставить", command=self.paste, accelerator="Ctrl+V")
        
        self.bind("<Button-3>", self.show_context_menu)
        
    def show_context_menu(self, event):
        """Показывает контекстное меню"""
        try:
            self.context_menu.tk_popup(event.x_root, event.y_root)
        finally:
            self.context_menu.grab_release()
        
    def cut(self):
        """Вырезать текст"""
        self.event_generate("<<Cut>>")
        
    def copy(self):
        """Копировать текст"""
        self.event_generate("<<Copy>>")
        
    def paste(self):
        """Вставить текст"""
        self.event_generate("<<Paste>>")

class EntryWithContextMenu(ttk.Entry):
    """Поле ввода с контекстным меню"""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs, style='Glass.TEntry')
        self.create_context_menu()
        
    def create_context_menu(self):
        """Создает контекстное меню"""
        self.context_menu = tk.Menu(self, tearoff=0, bg='#2C3E50', fg='#FFFFFF')
        self.context_menu.add_command(label="Вырезать", command=self.cut, accelerator="Ctrl+X")
        self.context_menu.add_command(label="Копировать", command=self.copy, accelerator="Ctrl+C")
        self.context_menu.add_command(label="Вставить", command=self.paste, accelerator="Ctrl+V")
        
        self.bind("<Button-3>", self.show_context_menu)
        
    def show_context_menu(self, event):
        """Показывает контекстное меню"""
        try:
            self.context_menu.tk_popup(event.x_root, event.y_root)
        finally:
            self.context_menu.grab_release()
        
    def cut(self):
        """Вырезать текст"""
        self.event_generate("<<Cut>>")
        
    def copy(self):
        """Копировать текст"""
        self.event_generate("<<Copy>>")
        
    def paste(self):
        """Вставить текст"""
        self.event_generate("<<Paste>>")

class PharmacyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Система управления аптекой - Glass Style")
        self.root.geometry("1200x700")
        
        # Применяем стеклянный стиль
        apply_glass_theme(root)
        
        # Подключение к базе данных
        try:
            db.connect()
            create_tables()
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось подключиться к БД: {e}")
            return
        
        self.create_widgets()
        self.load_medications()
        self.load_suppliers()
        self.load_sales()
        
        # Устанавливаем глобальные горячие клавиши (работают на любой раскладке)
        self.setup_global_shortcuts()
        
    def setup_global_shortcuts(self):
        """Устанавливает глобальные горячие клавиши для всего приложения"""
        # Используем keycode вместо символов для работы на любой раскладке
        self.root.bind_all("<Control-KeyPress>", self.global_keypress)
        
    def global_keypress(self, event):
        """Глобальный обработчик горячих клавиш (работает на любой раскладке)"""
        # Keycodes: 67=C, 86=V, 88=X (не зависят от раскладки)
        if event.keycode == 86:  # Ctrl+V - Вставить
            self.handle_paste(event)
        elif event.keycode == 67:  # Ctrl+C - Копировать
            self.handle_copy(event)
        elif event.keycode == 88:  # Ctrl+X - Вырезать
            self.handle_cut(event)
        
    def handle_copy(self, event):
        """Обработчик копирования"""
        widget = event.widget
        
        if isinstance(widget, (tk.Entry, ttk.Entry, tk.Text)):
            try:
                widget.event_generate("<<Copy>>")
            except:
                pass
        elif isinstance(widget, ttk.Treeview):
            self.copy_treeview_data(widget)
            
        return "break"  # Предотвращаем дальнейшую обработку
        
    def handle_cut(self, event):
        """Обработчик вырезания"""
        widget = event.widget
        
        if isinstance(widget, (tk.Entry, ttk.Entry, tk.Text)):
            try:
                widget.event_generate("<<Cut>>")
            except:
                pass
                
        return "break"  # Предотвращаем дальнейшую обработку
        
    def handle_paste(self, event):
        """Обработчик вставки"""
        widget = event.widget
        
        if isinstance(widget, (tk.Entry, ttk.Entry, tk.Text)):
            try:
                widget.event_generate("<<Paste>>")
            except:
                pass
                
        return "break"  # Предотвращаем дальнейшую обработку
        
    def create_widgets(self):
        """Создает все виджеты интерфейса"""
        # Создание вкладок
        self.notebook = glass_style.create_glass_notebook(self.root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Вкладка лекарств
        self.medication_frame = glass_style.create_glass_frame(self.notebook)
        self.notebook.add(self.medication_frame, text="Лекарства")
        
        # Вкладка поставщиков
        self.supplier_frame = glass_style.create_glass_frame(self.notebook)
        self.notebook.add(self.supplier_frame, text="Поставщики")
        
        # Вкладка продаж
        self.sale_frame = glass_style.create_glass_frame(self.notebook)
        self.notebook.add(self.sale_frame, text="Продажи")
        
        self.setup_medication_tab()
        self.setup_supplier_tab()
        self.setup_sale_tab()
        
        # Добавляем подсказку о горячих клавишах
        help_label = ttk.Label(self.root, 
                              text="Подсказка: Ctrl+C - копировать, Ctrl+V - вставить, Ctrl+X - вырезать", 
                              foreground="#FFFFFF",
                              background="#2C3E50",
                              font=('Segoe UI', 8))
        help_label.pack(side='bottom', pady=5)
        
    def setup_medication_tab(self):
        """Настраивает вкладку лекарств"""
        # Форма для добавления/редактирования лекарств
        form_frame = ttk.LabelFrame(self.medication_frame, text="Данные лекарства", style='Glass.TLabelframe')
        form_frame.pack(fill='x', padx=10, pady=5)
        
        # Поля формы
        ttk.Label(form_frame, text="Название:", style='Glass.TLabel').grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.med_name = EntryWithContextMenu(form_frame, width=30)
        self.med_name.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(form_frame, text="Описание:", style='Glass.TLabel').grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.med_description = TextWithContextMenu(form_frame, width=30, height=3)
        self.med_description.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(form_frame, text="Цена:", style='Glass.TLabel').grid(row=2, column=0, padx=5, pady=5, sticky='w')
        self.med_price = EntryWithContextMenu(form_frame, width=30)
        self.med_price.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Label(form_frame, text="Количество:", style='Glass.TLabel').grid(row=3, column=0, padx=5, pady=5, sticky='w')
        self.med_quantity = EntryWithContextMenu(form_frame, width=30)
        self.med_quantity.grid(row=3, column=1, padx=5, pady=5)
        
        ttk.Label(form_frame, text="Срок годности (ГГГГ-ММ-ДД):", style='Glass.TLabel').grid(row=4, column=0, padx=5, pady=5, sticky='w')
        self.med_expiration = EntryWithContextMenu(form_frame, width=30)
        self.med_expiration.grid(row=4, column=1, padx=5, pady=5)
        
        ttk.Label(form_frame, text="Производитель:", style='Glass.TLabel').grid(row=5, column=0, padx=5, pady=5, sticky='w')
        self.med_manufacturer = EntryWithContextMenu(form_frame, width=30)
        self.med_manufacturer.grid(row=5, column=1, padx=5, pady=5)
        
        self.med_prescription = tk.BooleanVar()
        ttk.Checkbutton(form_frame, text="Требуется рецепт", 
                       variable=self.med_prescription, style='Glass.TCheckbutton').grid(row=6, column=1, padx=5, pady=5, sticky='w')
        
        # Кнопки управления
        button_frame = ttk.Frame(form_frame, style='Glass.TFrame')
        button_frame.grid(row=7, column=0, columnspan=2, pady=10)
        
        glass_style.create_glass_button(button_frame, "Добавить", self.add_medication).pack(side='left', padx=5)
        glass_style.create_glass_button(button_frame, "Обновить", self.update_medication).pack(side='left', padx=5)
        glass_style.create_glass_button(button_frame, "Удалить", self.delete_medication).pack(side='left', padx=5)
        glass_style.create_glass_button(button_frame, "Очистить", self.clear_medication_form).pack(side='left', padx=5)
        
        # Таблица лекарств
        table_frame = ttk.LabelFrame(self.medication_frame, text="Список лекарств", style='Glass.TLabelframe')
        table_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        columns = ('ID', 'Название', 'Цена', 'Количество', 'Срок годности', 'Производитель', 'Рецепт')
        self.medication_tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.medication_tree.heading(col, text=col)
            self.medication_tree.column(col, width=100)
        
        # Добавляем скроллбар для таблицы
        scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.medication_tree.yview)
        self.medication_tree.configure(yscrollcommand=scrollbar.set)
        
        self.medication_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Добавляем контекстное меню для таблицы
        self.create_tree_context_menu(self.medication_tree)
        
        # Привязка события выбора
        self.medication_tree.bind('<<TreeviewSelect>>', self.on_medication_select)
        
    def setup_supplier_tab(self):
        """Настраивает вкладку поставщиков"""
        # Форма для поставщиков
        form_frame = ttk.LabelFrame(self.supplier_frame, text="Данные поставщика", style='Glass.TLabelframe')
        form_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(form_frame, text="Название:", style='Glass.TLabel').grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.sup_name = EntryWithContextMenu(form_frame, width=30)
        self.sup_name.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(form_frame, text="Контактное лицо:", style='Glass.TLabel').grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.sup_contact = EntryWithContextMenu(form_frame, width=30)
        self.sup_contact.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(form_frame, text="Телефон:", style='Glass.TLabel').grid(row=2, column=0, padx=5, pady=5, sticky='w')
        self.sup_phone = EntryWithContextMenu(form_frame, width=30)
        self.sup_phone.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Label(form_frame, text="Email:", style='Glass.TLabel').grid(row=3, column=0, padx=5, pady=5, sticky='w')
        self.sup_email = EntryWithContextMenu(form_frame, width=30)
        self.sup_email.grid(row=3, column=1, padx=5, pady=5)
        
        ttk.Label(form_frame, text="Адрес:", style='Glass.TLabel').grid(row=4, column=0, padx=5, pady=5, sticky='w')
        self.sup_address = TextWithContextMenu(form_frame, width=30, height=3)
        self.sup_address.grid(row=4, column=1, padx=5, pady=5)
        
        button_frame = ttk.Frame(form_frame, style='Glass.TFrame')
        button_frame.grid(row=5, column=0, columnspan=2, pady=10)
        
        glass_style.create_glass_button(button_frame, "Добавить", self.add_supplier).pack(side='left', padx=5)
        glass_style.create_glass_button(button_frame, "Обновить", self.update_supplier).pack(side='left', padx=5)
        glass_style.create_glass_button(button_frame, "Удалить", self.delete_supplier).pack(side='left', padx=5)
        glass_style.create_glass_button(button_frame, "Очистить", self.clear_supplier_form).pack(side='left', padx=5)
        
        # Таблица поставщиков
        table_frame = ttk.LabelFrame(self.supplier_frame, text="Список поставщиков", style='Glass.TLabelframe')
        table_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        columns = ('ID', 'Название', 'Контакт', 'Телефон', 'Email', 'Адрес')
        self.supplier_tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)
        
        self.supplier_tree.heading('ID', text='ID')
        self.supplier_tree.heading('Название', text='Название')
        self.supplier_tree.heading('Контакт', text='Контакт')
        self.supplier_tree.heading('Телефон', text='Телефон')
        self.supplier_tree.heading('Email', text='Email')
        self.supplier_tree.heading('Адрес', text='Адрес')
        
        self.supplier_tree.column('ID', width=50)
        self.supplier_tree.column('Название', width=150)
        self.supplier_tree.column('Контакт', width=120)
        self.supplier_tree.column('Телефон', width=120)
        self.supplier_tree.column('Email', width=150)
        self.supplier_tree.column('Адрес', width=200)
        
        # Добавляем скроллбар для таблицы
        scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.supplier_tree.yview)
        self.supplier_tree.configure(yscrollcommand=scrollbar.set)
        
        self.supplier_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.create_tree_context_menu(self.supplier_tree)
        self.supplier_tree.bind('<<TreeviewSelect>>', self.on_supplier_select)
        
    def setup_sale_tab(self):
        """Настраивает вкладку продаж"""
        # Форма для продаж
        form_frame = ttk.LabelFrame(self.sale_frame, text="Данные продажи", style='Glass.TLabelframe')
        form_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(form_frame, text="Лекарство:", style='Glass.TLabel').grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.sale_medication = ttk.Combobox(form_frame, width=27, state='readonly')
        self.sale_medication.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(form_frame, text="Количество:", style='Glass.TLabel').grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.sale_quantity = EntryWithContextMenu(form_frame, width=30)
        self.sale_quantity.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(form_frame, text="Общая сумма:", style='Glass.TLabel').grid(row=2, column=0, padx=5, pady=5, sticky='w')
        self.sale_total = EntryWithContextMenu(form_frame, width=30, state='readonly')
        self.sale_total.grid(row=2, column=1, padx=5, pady=5)
        
        button_frame = ttk.Frame(form_frame, style='Glass.TFrame')
        button_frame.grid(row=3, column=0, columnspan=2, pady=10)
        
        glass_style.create_glass_button(button_frame, "Продать", self.add_sale).pack(side='left', padx=5)
        glass_style.create_glass_button(button_frame, "Очистить", self.clear_sale_form).pack(side='left', padx=5)
        
        # Таблица продаж
        table_frame = ttk.LabelFrame(self.sale_frame, text="История продаж", style='Glass.TLabelframe')
        table_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        columns = ('ID', 'Лекарство', 'Количество', 'Сумма', 'Дата')
        self.sale_tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.sale_tree.heading(col, text=col)
            self.sale_tree.column(col, width=120)
        
        # Добавляем скроллбар для таблицы
        scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.sale_tree.yview)
        self.sale_tree.configure(yscrollcommand=scrollbar.set)
        
        self.sale_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.create_tree_context_menu(self.sale_tree)
        
    def create_tree_context_menu(self, treeview):
        """Создает контекстное меню для Treeview"""
        context_menu = tk.Menu(treeview, tearoff=0, bg='#2C3E50', fg='#FFFFFF')
        context_menu.add_command(label="Копировать", 
                               command=lambda: self.copy_treeview_data(treeview))
        
        treeview.bind("<Button-3>", lambda event: self.show_tree_context_menu(event, context_menu))
        
    def show_tree_context_menu(self, event, context_menu):
        """Показывает контекстное меню для Treeview"""
        item = event.widget.identify_row(event.y)
        if item:
            event.widget.selection_set(item)
            try:
                context_menu.tk_popup(event.x_root, event.y_root)
            finally:
                context_menu.grab_release()
        
    def copy_treeview_data(self, treeview):
        """Копирует данные из выделенной строки Treeview в буфер обмена"""
        selected_item = treeview.selection()
        if selected_item:
            values = treeview.item(selected_item[0])['values']
            text_to_copy = '\t'.join(str(value) for value in values)
            self.root.clipboard_clear()
            self.root.clipboard_append(text_to_copy)
            messagebox.showinfo("Успех", "Данные скопированы в буфер обмена")

    # Методы для работы с лекарствами
    def load_medications(self):
        """Загрузка списка лекарств в таблицу"""
        for item in self.medication_tree.get_children():
            self.medication_tree.delete(item)
            
        medications = Medication.select()
        for med in medications:
            self.medication_tree.insert('', 'end', values=(
                med.id,
                med.name,
                f"{med.price} руб.",
                med.quantity,
                med.expiration_date,
                med.manufacturer,
                "Да" if med.prescription_required else "Нет"
            ))
    
    def add_medication(self):
        """Добавление нового лекарства"""
        try:
            if not self.med_name.get().strip():
                messagebox.showerror("Ошибка", "Название лекарства обязательно для заполнения")
                return
                
            Medication.create(
                name=self.med_name.get().strip(),
                description=self.med_description.get('1.0', tk.END).strip(),
                price=decimal.Decimal(self.med_price.get() or 0),
                quantity=int(self.med_quantity.get() or 0),
                expiration_date=datetime.strptime(self.med_expiration.get(), '%Y-%m-%d').date(),
                manufacturer=self.med_manufacturer.get().strip(),
                prescription_required=self.med_prescription.get()
            )
            self.load_medications()
            self.clear_medication_form()
            messagebox.showinfo("Успех", "Лекарство добавлено успешно!")
        except ValueError as e:
            messagebox.showerror("Ошибка", f"Некорректные данные: {e}")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось добавить лекарство: {e}")
    
    def update_medication(self):
        """Обновление выбранного лекарства"""
        selected = self.medication_tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите лекарство для редактирования")
            return
            
        try:
            med_id = self.medication_tree.item(selected[0])['values'][0]
            medication = Medication.get(Medication.id == med_id)
            
            if not self.med_name.get().strip():
                messagebox.showerror("Ошибка", "Название лекарства обязательно для заполнения")
                return
            
            medication.name = self.med_name.get().strip()
            medication.description = self.med_description.get('1.0', tk.END).strip()
            medication.price = decimal.Decimal(self.med_price.get() or 0)
            medication.quantity = int(self.med_quantity.get() or 0)
            medication.expiration_date = datetime.strptime(self.med_expiration.get(), '%Y-%m-%d').date()
            medication.manufacturer = self.med_manufacturer.get().strip()
            medication.prescription_required = self.med_prescription.get()
            
            medication.save()
            self.load_medications()
            messagebox.showinfo("Успех", "Лекарство обновлено успешно!")
        except ValueError as e:
            messagebox.showerror("Ошибка", f"Некорректные данные: {e}")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось обновить лекарство: {e}")
    
    def delete_medication(self):
        """Удаление выбранного лекарства"""
        selected = self.medication_tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите лекарство для удаления")
            return
            
        if messagebox.askyesno("Подтверждение", "Вы уверены, что хотите удалить это лекарство?"):
            try:
                med_id = self.medication_tree.item(selected[0])['values'][0]
                medication = Medication.get(Medication.id == med_id)
                medication.delete_instance()
                self.load_medications()
                self.clear_medication_form()
                messagebox.showinfo("Успех", "Лекарство удалено успешно!")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось удалить лекарство: {e}")
    
    def clear_medication_form(self):
        """Очистка формы лекарства"""
        self.med_name.delete(0, tk.END)
        self.med_description.delete('1.0', tk.END)
        self.med_price.delete(0, tk.END)
        self.med_quantity.delete(0, tk.END)
        self.med_expiration.delete(0, tk.END)
        self.med_manufacturer.delete(0, tk.END)
        self.med_prescription.set(False)
    
    def on_medication_select(self, event):
        """Обработка выбора лекарства в таблице"""
        selected = self.medication_tree.selection()
        if selected:
            try:
                med_id = self.medication_tree.item(selected[0])['values'][0]
                medication = Medication.get(Medication.id == med_id)
                
                self.clear_medication_form()
                
                self.med_name.insert(0, medication.name)
                self.med_description.insert('1.0', medication.description or '')
                self.med_price.insert(0, str(medication.price))
                self.med_quantity.insert(0, str(medication.quantity))
                self.med_expiration.insert(0, str(medication.expiration_date))
                self.med_manufacturer.insert(0, medication.manufacturer)
                self.med_prescription.set(medication.prescription_required)
                
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось загрузить данные: {e}")
    
    # Методы для работы с поставщиками
    def load_suppliers(self):
        """Загрузка списка поставщиков"""
        for item in self.supplier_tree.get_children():
            self.supplier_tree.delete(item)
            
        suppliers = Supplier.select()
        for sup in suppliers:
            address_display = sup.address if sup.address else ""
            
            self.supplier_tree.insert('', 'end', values=(
                sup.id,
                sup.name,
                sup.contact_person or "",
                sup.phone,
                sup.email or "",
                address_display
            ))
    
    def add_supplier(self):
        """Добавление нового поставщика"""
        try:
            if not self.sup_name.get().strip():
                messagebox.showerror("Ошибка", "Название поставщика обязательно для заполнения")
                return
                
            Supplier.create(
                name=self.sup_name.get().strip(),
                contact_person=self.sup_contact.get().strip(),
                phone=self.sup_phone.get().strip(),
                email=self.sup_email.get().strip(),
                address=self.sup_address.get('1.0', tk.END).strip()
            )
            self.load_suppliers()
            self.clear_supplier_form()
            messagebox.showinfo("Успех", "Поставщик добавлен успешно!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось добавить поставщика: {e}")
    
    def update_supplier(self):
        """Обновление выбранного поставщика"""
        selected = self.supplier_tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите поставщика для редактирования")
            return
            
        try:
            sup_id = self.supplier_tree.item(selected[0])['values'][0]
            supplier = Supplier.get(Supplier.id == sup_id)
            
            if not self.sup_name.get().strip():
                messagebox.showerror("Ошибка", "Название поставщика обязательно для заполнения")
                return
            
            supplier.name = self.sup_name.get().strip()
            supplier.contact_person = self.sup_contact.get().strip()
            supplier.phone = self.sup_phone.get().strip()
            supplier.email = self.sup_email.get().strip()
            supplier.address = self.sup_address.get('1.0', tk.END).strip()
            
            supplier.save()
            self.load_suppliers()
            messagebox.showinfo("Успех", "Поставщик обновлен успешно!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось обновить поставщика: {e}")
    
    def delete_supplier(self):
        """Удаление выбранного поставщика"""
        selected = self.supplier_tree.selection()
        if not selected:
            messagebox.showwarning("Внимание", "Выберите поставщика для удаления")
            return
            
        if messagebox.askyesno("Подтверждение", "Вы уверены, что хотите удалить этого поставщика?"):
            try:
                sup_id = self.supplier_tree.item(selected[0])['values'][0]
                supplier = Supplier.get(Supplier.id == sup_id)
                supplier.delete_instance()
                self.load_suppliers()
                self.clear_supplier_form()
                messagebox.showinfo("Успех", "Поставщик удален успешно!")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось удалить поставщика: {e}")
    
    def clear_supplier_form(self):
        """Очистка формы поставщика"""
        self.sup_name.delete(0, tk.END)
        self.sup_contact.delete(0, tk.END)
        self.sup_phone.delete(0, tk.END)
        self.sup_email.delete(0, tk.END)
        self.sup_address.delete('1.0', tk.END)
    
    def on_supplier_select(self, event):
        """Обработка выбора поставщика в таблице"""
        selected = self.supplier_tree.selection()
        if selected:
            try:
                sup_id = self.supplier_tree.item(selected[0])['values'][0]
                supplier = Supplier.get(Supplier.id == sup_id)
                
                self.clear_supplier_form()
                
                self.sup_name.insert(0, supplier.name)
                self.sup_contact.insert(0, supplier.contact_person or '')
                self.sup_phone.insert(0, supplier.phone)
                self.sup_email.insert(0, supplier.email or '')
                self.sup_address.insert('1.0', supplier.address or '')
                
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось загрузить данные: {e}")
    
    # Методы для работы с продажами
    def load_sales(self):
        """Загрузка списка продаж"""
        for item in self.sale_tree.get_children():
            self.sale_tree.delete(item)
            
        sales = Sale.select().join(Medication)
        for sale in sales:
            self.sale_tree.insert('', 'end', values=(
                sale.id,
                sale.medication.name,
                sale.quantity_sold,
                f"{sale.total_amount} руб.",
                sale.sale_date.strftime('%Y-%m-%d %H:%M')
            ))
    
    def add_sale(self):
        """Добавление новой продажи"""
        try:
            med_name = self.sale_medication.get()
            if not med_name:
                messagebox.showerror("Ошибка", "Выберите лекарство")
                return
                
            quantity = int(self.sale_quantity.get() or 0)
            if quantity <= 0:
                messagebox.showerror("Ошибка", "Введите корректное количество")
                return
            
            medication = Medication.get(Medication.name == med_name)
            
            if medication.quantity < quantity:
                messagebox.showerror("Ошибка", f"Недостаточно товара на складе. Доступно: {medication.quantity}")
                return
            
            total = medication.price * quantity
            
            Sale.create(
                medication=medication,
                quantity_sold=quantity,
                total_amount=total
            )
            
            medication.quantity -= quantity
            medication.save()
            
            self.load_sales()
            self.load_medications()
            self.update_medication_combobox()
            self.clear_sale_form()
            messagebox.showinfo("Успех", "Продажа оформлена успешно!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось оформить продажу: {e}")
    
    def clear_sale_form(self):
        """Очистка формы продажи"""
        self.sale_quantity.delete(0, tk.END)
        self.sale_total.config(state='normal')
        self.sale_total.delete(0, tk.END)
        self.sale_total.config(state='readonly')
    
    def update_medication_combobox(self):
        """Обновление списка лекарств в комбобоксе"""
        medications = Medication.select().where(Medication.quantity > 0)
        med_names = [med.name for med in medications]
        self.sale_medication['values'] = med_names
        if med_names:
            self.sale_medication.set(med_names[0])
    
    def on_medication_combobox_select(self, event):
        """Обработка выбора лекарства в комбобоксе"""
        try:
            med_name = self.sale_medication.get()
            if med_name:
                medication = Medication.get(Medication.name == med_name)
                if self.sale_quantity.get():
                    quantity = int(self.sale_quantity.get())
                    total = medication.price * quantity
                    self.sale_total.config(state='normal')
                    self.sale_total.delete(0, tk.END)
                    self.sale_total.insert(0, f"{total} руб.")
                    self.sale_total.config(state='readonly')
        except:
            pass
    
    def __del__(self):
        """Закрытие соединения с БД при уничтожении объекта"""
        if not db.is_closed():
            db.close()

def main():
    """Главная функция приложения"""
    root = tk.Tk()
    app = PharmacyApp(root)
    
    def on_tab_change(event):
        """Обработчик смены вкладки"""
        if event.widget.tab('current')['text'] == 'Продажи':
            app.update_medication_combobox()
    
    app.notebook.bind('<<NotebookTabChanged>>', on_tab_change)
    
    app.sale_medication.bind('<<ComboboxSelected>>', app.on_medication_combobox_select)
    app.sale_quantity.bind('<KeyRelease>', app.on_medication_combobox_select)
    
    root.mainloop()

if __name__ == '__main__':
    main()