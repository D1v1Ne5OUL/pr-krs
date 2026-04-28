import customtkinter as ctk
from PIL import Image
from tkinter import messagebox

# --- НАСТРОЙКА КОФЕЙНО-МОЛОЧНОЙ ТЕМЫ ---
coffee_theme = {
    "coffee_dark": "#3E2723",
    "coffee_medium": "#5D4037",
    "coffee_light": "#795548",
    "milk_dark": "#D7CCC8",
    "milk_medium": "#EFEBE9",
    "milk_light": "#F5F5F5",
    "cream": "#FFE0B2",
    "latte": "#BCAAA4",
    "cappuccino": "#A1887F",
}

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# --- ГЛАВНЫЙ КЛАСС ПРИЛОЖЕНИЯ ---
class FullWidgetDemo(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Кофейно-молочное приложение")
        self.geometry("1200x700")
        self.configure(fg_color=coffee_theme["coffee_dark"])
        
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = CTkSidebar(self)
        self.sidebar.grid(row=0, column=0, sticky="nsew")

        self.main_view = CTkMainView(self)
        self.main_view.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        self.sidebar.set_callback(self.main_view.switch_tab)

# --- БОКОВАЯ ПАНЕЛЬ ---
class CTkSidebar(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, width=240, corner_radius=10,
                        fg_color=coffee_theme["coffee_medium"],
                        border_color=coffee_theme["latte"],
                        border_width=2)
        self.pack_propagate(False)
        self.callback = None
        
        self.logo = ctk.CTkLabel(self, text="☕ Coffee Shop ☕", 
                                font=ctk.CTkFont(size=24, weight="bold"),
                                text_color=coffee_theme["cream"])
        self.logo.pack(pady=25)
        
        self.subtitle = ctk.CTkLabel(self, text="CustomTkinter Demo",
                                    font=ctk.CTkFont(size=12),
                                    text_color=coffee_theme["milk_medium"])
        self.subtitle.pack(pady=(0, 20))
        
        tabs = ["Стандартные", "Интерактивные", "Контейнеры", "Таблицы", "Диалоги"]
        for tab in tabs:
            btn = ctk.CTkButton(self, text=tab, 
                               fg_color=coffee_theme["coffee_dark"],
                               hover_color=coffee_theme["cappuccino"],
                               text_color=coffee_theme["milk_light"],
                               corner_radius=8,
                               command=lambda t=tab: self.navigate(t))
            btn.pack(pady=5, padx=15, fill="x")
        
        separator = ctk.CTkFrame(self, height=2, fg_color=coffee_theme["latte"])
        separator.pack(pady=20, fill="x", padx=15)
        
        ctk.CTkLabel(self, text="☕ Режим:", anchor="w",
                    text_color=coffee_theme["milk_light"]).pack(pady=(10, 0), padx=15, fill="x")
        self.theme_menu = ctk.CTkOptionMenu(self, values=["dark", "light"],
                                            command=self.change_theme,
                                            fg_color=coffee_theme["coffee_dark"],
                                            button_color=coffee_theme["cappuccino"],
                                            button_hover_color=coffee_theme["coffee_light"])
        self.theme_menu.pack(pady=5, padx=15, fill="x")
        self.theme_menu.set("dark")
        
        ctk.CTkLabel(self, text="🔍 Масштаб:", anchor="w",
                    text_color=coffee_theme["milk_light"]).pack(pady=(10, 0), padx=15, fill="x")
        self.scale_slider = ctk.CTkSlider(self, from_=0.8, to=1.2, command=self.change_scale,
                                         fg_color=coffee_theme["coffee_dark"],
                                         progress_color=coffee_theme["cream"])
        self.scale_slider.pack(pady=5, padx=15, fill="x")
        self.scale_slider.set(1.0)
        self.scale_label = ctk.CTkLabel(self, text="1.0", text_color=coffee_theme["milk_light"])
        self.scale_label.pack(pady=0, padx=15)
        
        cup_frame = ctk.CTkFrame(self, fg_color="transparent")
        cup_frame.pack(side="bottom", pady=20)
        ctk.CTkLabel(cup_frame, text="◯", font=ctk.CTkFont(size=30),
                    text_color=coffee_theme["cream"]).pack()
        ctk.CTkLabel(cup_frame, text="Enjoy Coffee!", font=ctk.CTkFont(size=10),
                    text_color=coffee_theme["milk_medium"]).pack()
        
    def navigate(self, tab_name):
        if self.callback:
            self.callback(tab_name)
            
    def change_theme(self, theme):
        ctk.set_appearance_mode(theme)
        if theme == "dark":
            self.master.configure(fg_color=coffee_theme["coffee_dark"])
        else:
            self.master.configure(fg_color=coffee_theme["milk_light"])
        
    def change_scale(self, value):
        ctk.set_widget_scaling(value)
        self.scale_label.configure(text=f"{value:.2f}")
        
    def set_callback(self, callback):
        self.callback = callback

# --- ОСНОВНАЯ ОБЛАСТЬ С ВКЛАДКАМИ ---
class CTkMainView(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master, fg_color=coffee_theme["coffee_dark"], corner_radius=10)
        
        # Исправлено: убраны неподдерживаемые параметры
        self.tabview = ctk.CTkTabview(self, 
                                      fg_color=coffee_theme["coffee_medium"],
                                      segmented_button_fg_color=coffee_theme["coffee_dark"],
                                      segmented_button_selected_color=coffee_theme["cream"],
                                      segmented_button_selected_hover_color=coffee_theme["latte"],
                                      segmented_button_unselected_color=coffee_theme["coffee_medium"],
                                      segmented_button_unselected_hover_color=coffee_theme["cappuccino"])
        self.tabview.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Создаём вкладки
        tabs = ["Стандартные", "Интерактивные", "Контейнеры", "Таблицы", "Диалоги"]
        for tab in tabs:
            self.tabview.add(tab)
            tab_frame = self.tabview.tab(tab)
            tab_frame.configure(fg_color=coffee_theme["coffee_dark"])
        
        # Настройка цвета текста для кнопок вкладок (через style)
        self.configure_tab_text_color()
        
        self.setup_basic_tab()
        self.setup_interactive_tab()
        self.setup_containers_tab()
        self.setup_table_tab()
        self.setup_dialogs_tab()
        
    def configure_tab_text_color(self):
        """Настройка цвета текста вкладок через внутренние виджеты"""
        try:
            # Получаем все кнопки-вкладки и меняем им цвет текста
            for child in self.tabview._segmented_button._buttons_dict.values():
                child.configure(text_color=coffee_theme["milk_light"])
            # Выделенная вкладка
            if hasattr(self.tabview._segmented_button, '_selected_button'):
                self.tabview._segmented_button._selected_button.configure(text_color=coffee_theme["coffee_dark"])
        except:
            pass  # Если не получилось - игнорируем
        
    def switch_tab(self, tab_name):
        self.tabview.set(tab_name)
        
    # ========== ВКЛАДКА 1: СТАНДАРТНЫЕ ВИДЖЕТЫ ==========
    def setup_basic_tab(self):
        tab = self.tabview.tab("Стандартные")
        scroll = ctk.CTkScrollableFrame(tab, fg_color=coffee_theme["coffee_dark"])
        scroll.pack(fill="both", expand=True, padx=10, pady=10)
        
        ctk.CTkLabel(scroll, text="CTkLabel - Текстовая метка", 
                    font=ctk.CTkFont(size=16, weight="bold"),
                    text_color=coffee_theme["cream"]).pack(pady=5)
        
        ctk.CTkButton(scroll, text="CTkButton - Кнопка", 
                     fg_color=coffee_theme["coffee_medium"],
                     hover_color=coffee_theme["cappuccino"],
                     text_color=coffee_theme["milk_light"],
                     command=lambda: print("Нажата кнопка")).pack(pady=5)
        
        entry = ctk.CTkEntry(scroll, placeholder_text="CTkEntry - поле ввода",
                            fg_color=coffee_theme["coffee_medium"],
                            border_color=coffee_theme["latte"],
                            text_color=coffee_theme["milk_light"])
        entry.pack(pady=5)
        
        textbox = ctk.CTkTextbox(scroll, height=120,
                                fg_color=coffee_theme["coffee_medium"],
                                text_color=coffee_theme["milk_light"])
        textbox.pack(pady=5, fill="x")
        textbox.insert("0.0", "CTkTextbox - многострочное поле\nВведите текст здесь...")
        
        frame = ctk.CTkFrame(scroll, fg_color="transparent", border_width=2,
                            border_color=coffee_theme["latte"])
        frame.pack(pady=10, fill="x")
        ctk.CTkLabel(frame, text="CTkFrame внутри фрейма",
                    text_color=coffee_theme["cream"]).pack(pady=5)
        ctk.CTkButton(frame, text="Кнопка внутри фрейма",
                     fg_color=coffee_theme["coffee_light"]).pack(pady=2)
        
        try:
            img = Image.new('RGB', (40, 40), color='#795548')
            ctk_img = ctk.CTkImage(light_image=img, dark_image=img, size=(30, 30))
            ctk.CTkLabel(scroll, text="CTkImage + текст", image=ctk_img, compound="left",
                        text_color=coffee_theme["cream"]).pack(pady=5)
        except:
            pass
        
    # ========== ВКЛАДКА 2: ИНТЕРАКТИВНЫЕ ВИДЖЕТЫ ==========
    def setup_interactive_tab(self):
        tab = self.tabview.tab("Интерактивные")
        scroll = ctk.CTkScrollableFrame(tab, fg_color=coffee_theme["coffee_dark"])
        scroll.pack(fill="both", expand=True, padx=10, pady=10)
        
        ctk.CTkCheckBox(scroll, text="CTkCheckBox - флажок",
                       fg_color=coffee_theme["coffee_medium"],
                       hover_color=coffee_theme["cappuccino"],
                       text_color=coffee_theme["milk_light"]).pack(pady=5)
        
        radio_var = ctk.StringVar(value="1")
        ctk.CTkRadioButton(scroll, text="Радио 1", variable=radio_var, value="1",
                          fg_color=coffee_theme["cream"],
                          hover_color=coffee_theme["latte"],
                          text_color=coffee_theme["milk_light"]).pack(pady=2)
        ctk.CTkRadioButton(scroll, text="Радио 2", variable=radio_var, value="2",
                          fg_color=coffee_theme["cream"],
                          hover_color=coffee_theme["latte"],
                          text_color=coffee_theme["milk_light"]).pack(pady=2)
        
        ctk.CTkSwitch(scroll, text="CTkSwitch - переключатель",
                     fg_color=coffee_theme["coffee_medium"],
                     progress_color=coffee_theme["cream"],
                     text_color=coffee_theme["milk_light"]).pack(pady=5)
        
        slider_label = ctk.CTkLabel(scroll, text="CTkSlider - ползунок: 50",
                                   text_color=coffee_theme["cream"])
        slider_label.pack(pady=2)
        slider = ctk.CTkSlider(scroll, from_=0, to=100,
                              fg_color=coffee_theme["coffee_medium"],
                              progress_color=coffee_theme["cream"],
                              button_color=coffee_theme["latte"],
                              button_hover_color=coffee_theme["cappuccino"],
                              command=lambda v: slider_label.configure(text=f"CTkSlider - ползунок: {int(v)}"))
        slider.pack(pady=5, fill="x")
        slider.set(50)
        
        progress = ctk.CTkProgressBar(scroll,
                                     fg_color=coffee_theme["coffee_medium"],
                                     progress_color=coffee_theme["cream"])
        progress.pack(pady=5, fill="x")
        progress.set(0.5)
        
        ctk.CTkOptionMenu(scroll, values=["Опция 1", "Опция 2", "Опция 3"],
                         fg_color=coffee_theme["coffee_medium"],
                         button_color=coffee_theme["cappuccino"],
                         button_hover_color=coffee_theme["coffee_light"]).pack(pady=5)
        
        ctk.CTkComboBox(scroll, values=["Выбор 1", "Выбор 2", "Выбор 3"],
                       fg_color=coffee_theme["coffee_medium"],
                       button_color=coffee_theme["cappuccino"],
                       button_hover_color=coffee_theme["coffee_light"],
                       text_color=coffee_theme["milk_light"]).pack(pady=5)
        
        segment = ctk.CTkSegmentedButton(scroll, values=["День", "Неделя", "Месяц"],
                                        fg_color=coffee_theme["coffee_medium"],
                                        selected_color=coffee_theme["cream"],
                                        selected_hover_color=coffee_theme["latte"],
                                        unselected_color=coffee_theme["coffee_dark"],
                                        unselected_hover_color=coffee_theme["cappuccino"])
        segment.pack(pady=5)
        
    # ========== ВКЛАДКА 3: КОНТЕЙНЕРЫ ==========
    def setup_containers_tab(self):
        tab = self.tabview.tab("Контейнеры")
        scroll = ctk.CTkScrollableFrame(tab, fg_color=coffee_theme["coffee_dark"])
        scroll.pack(fill="both", expand=True, padx=10, pady=10)
        
        ctk.CTkLabel(scroll, text="CTkScrollableFrame - прокручиваемый фрейм",
                    text_color=coffee_theme["cream"]).pack(pady=5)
        inner_scroll = ctk.CTkScrollableFrame(scroll, height=150,
                                             fg_color=coffee_theme["coffee_medium"])
        inner_scroll.pack(pady=5, fill="x")
        for i in range(15):
            ctk.CTkLabel(inner_scroll, text=f"Элемент {i+1}",
                        text_color=coffee_theme["milk_light"]).pack(pady=1)
        
        ctk.CTkLabel(scroll, text="CTkTabview - вкладки внутри вкладки",
                    text_color=coffee_theme["cream"]).pack(pady=(20, 5))
        inner_tab = ctk.CTkTabview(scroll, height=150,
                                  fg_color=coffee_theme["coffee_medium"],
                                  segmented_button_fg_color=coffee_theme["coffee_dark"],
                                  segmented_button_selected_color=coffee_theme["cream"])
        inner_tab.pack(pady=5, fill="x")
        inner_tab.add("Вкладка А")
        inner_tab.add("Вкладка Б")
        ctk.CTkLabel(inner_tab.tab("Вкладка А"), text="Содержимое вкладки А",
                    text_color=coffee_theme["cream"]).pack(pady=20)
        ctk.CTkLabel(inner_tab.tab("Вкладка Б"), text="Содержимое вкладки Б",
                    text_color=coffee_theme["cream"]).pack(pady=20)
        
    # ========== ВКЛАДКА 4: ТАБЛИЦЫ ==========
    def setup_table_tab(self):
        tab = self.tabview.tab("Таблицы")
        scroll = ctk.CTkScrollableFrame(tab, fg_color=coffee_theme["coffee_dark"])
        scroll.pack(fill="both", expand=True, padx=10, pady=10)
        
        ctk.CTkLabel(scroll, text="Таблицы через CTkFrame + CTkLabel",
                    text_color=coffee_theme["cream"]).pack(pady=10)
        
        headers = ["Имя", "Возраст", "Город"]
        data = [
            ["Иван", "25", "Москва"],
            ["Мария", "30", "СПб"],
            ["Петр", "28", "Казань"],
        ]
        
        header_frame = ctk.CTkFrame(scroll, fg_color=coffee_theme["coffee_medium"])
        header_frame.pack(pady=(10, 0), fill="x")
        for i, header in enumerate(headers):
            label = ctk.CTkLabel(header_frame, text=header,
                                font=ctk.CTkFont(weight="bold"),
                                text_color=coffee_theme["cream"],
                                width=150)
            label.grid(row=0, column=i, padx=5, pady=5)
            header_frame.grid_columnconfigure(i, weight=1)
        
        for row_idx, row_data in enumerate(data):
            row_frame = ctk.CTkFrame(scroll, fg_color=coffee_theme["coffee_dark"])
            row_frame.pack(pady=(2, 0), fill="x")
            for col_idx, value in enumerate(row_data):
                label = ctk.CTkLabel(row_frame, text=value,
                                    text_color=coffee_theme["milk_light"],
                                    width=150)
                label.grid(row=0, column=col_idx, padx=5, pady=5)
                row_frame.grid_columnconfigure(col_idx, weight=1)
        
        ctk.CTkLabel(scroll, text="\nПримечание: Для CTkTable выполните: pip install CTkTable",
                    text_color=coffee_theme["latte"]).pack(pady=20)
        
    # ========== ВКЛАДКА 5: ДИАЛОГОВЫЕ ОКНА ==========
    def setup_dialogs_tab(self):
        tab = self.tabview.tab("Диалоги")
        scroll = ctk.CTkScrollableFrame(tab, fg_color=coffee_theme["coffee_dark"])
        scroll.pack(fill="both", expand=True, padx=10, pady=10)
        
        ctk.CTkLabel(scroll, text="Диалоговые окна tkinter.messagebox",
                    font=ctk.CTkFont(size=14, weight="bold"),
                    text_color=coffee_theme["cream"]).pack(pady=10)
        
        btn_frame = ctk.CTkFrame(scroll, fg_color="transparent")
        btn_frame.pack(pady=10, fill="x")
        
        ctk.CTkButton(btn_frame, text="Информация",
                     fg_color=coffee_theme["coffee_medium"],
                     hover_color=coffee_theme["cappuccino"],
                     command=lambda: messagebox.showinfo("Инфо", "Информационное сообщение")).pack(side="left", padx=5)
        ctk.CTkButton(btn_frame, text="Предупреждение",
                     fg_color=coffee_theme["coffee_medium"],
                     hover_color=coffee_theme["cappuccino"],
                     command=lambda: messagebox.showwarning("Внимание", "Это предупреждение")).pack(side="left", padx=5)
        ctk.CTkButton(btn_frame, text="Ошибка",
                     fg_color=coffee_theme["coffee_medium"],
                     hover_color=coffee_theme["cappuccino"],
                     command=lambda: messagebox.showerror("Ошибка", "Произошла ошибка")).pack(side="left", padx=5)
        ctk.CTkButton(btn_frame, text="Вопрос Да/Нет",
                     fg_color=coffee_theme["coffee_medium"],
                     hover_color=coffee_theme["cappuccino"],
                     command=lambda: messagebox.askyesno("Вопрос", "Вы согласны?")).pack(side="left", padx=5)
        
        ctk.CTkLabel(scroll, text="CTkInputDialog - диалог ввода",
                    font=ctk.CTkFont(size=14, weight="bold"),
                    text_color=coffee_theme["cream"]).pack(pady=(30, 10))
        
        def show_input_dialog():
            dialog = ctk.CTkInputDialog(text="Введите ваше имя:", title="Ввод")
            result = dialog.get_input()
            if result:
                messagebox.showinfo("Результат", f"Вы ввели: {result}")
        
        ctk.CTkButton(scroll, text="Открыть диалог ввода",
                     fg_color=coffee_theme["coffee_medium"],
                     hover_color=coffee_theme["cappuccino"],
                     command=show_input_dialog).pack(pady=5)
        
        ctk.CTkLabel(scroll, text="Пример CTkFont",
                    font=ctk.CTkFont(size=14, weight="bold"),
                    text_color=coffee_theme["cream"]).pack(pady=(30, 10))
        ctk.CTkLabel(scroll, text="Этот текст использует кастомный шрифт",
                    font=ctk.CTkFont(family="Arial", size=16, weight="bold", slant="italic"),
                    text_color=coffee_theme["latte"]).pack(pady=5)

# --- ЗАПУСК ---
if __name__ == "__main__":
    app = FullWidgetDemo()
    app.mainloop()
