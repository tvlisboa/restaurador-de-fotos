import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageEnhance, ImageFilter, ImageTk
import os

class PhotoRestorerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurador de Fotos Antigas")
        self.root.geometry("1400x900")
        
        self.image_path = None
        self.original_image = None
        self.processed_image = None
        self.save_directory = os.path.expanduser("~")  # Diretório padrão
        
        # Configuração da interface
        self.setup_ui()
    
    def setup_ui(self):
        # Inicializa lista de variáveis dos sliders
        self.slider_vars = []
        
        # Frame principal dividido em duas colunas
        main_container = tk.Frame(self.root)
        main_container.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Coluna esquerda - Controles
        left_frame = tk.Frame(main_container, width=400)
        left_frame.pack(side="left", fill="y", padx=(0, 10))
        left_frame.pack_propagate(False)
        
        # Coluna direita - Visualização
        right_frame = tk.Frame(main_container)
        right_frame.pack(side="right", fill="both", expand=True)
        
        # === COLUNA ESQUERDA - CONTROLES ===
        
        # Título
        title_label = tk.Label(
            left_frame, 
            text="🖼️ Restaurador\nde Fotos", 
            font=("Arial", 16, "bold"),
            pady=15
        )
        title_label.pack()
        
        # Botão selecionar arquivo
        select_btn = tk.Button(
            left_frame,
            text="📁 Selecionar Foto",
            command=self.select_image,
            font=("Arial", 11, "bold"),
            bg="#4CAF50",
            fg="white",
            padx=20,
            pady=12,
            cursor="hand2"
        )
        select_btn.pack(pady=10, fill="x", padx=20)
        
        self.file_label = tk.Label(
            left_frame, 
            text="Nenhum arquivo selecionado", 
            font=("Arial", 9),
            fg="gray",
            wraplength=350,
            justify="center"
        )
        self.file_label.pack(pady=5)
        
        # Separador
        ttk.Separator(left_frame, orient='horizontal').pack(fill='x', padx=20, pady=15)
        
        # Frame de opções de restauração
        options_frame = tk.LabelFrame(
            left_frame, 
            text="Ajustes de Restauração", 
            font=("Arial", 11, "bold"),
            pady=10,
            padx=10
        )
        options_frame.pack(fill="x", padx=20, pady=10)
        
        # Brilho
        self.brightness_scale = self.create_slider(options_frame, "Brilho:", 0, 0.5, 2.0, 1.0)
        self.brightness_var = self.slider_vars[-1]
        
        # Contraste
        self.contrast_scale = self.create_slider(options_frame, "Contraste:", 1, 0.5, 2.0, 1.0)
        self.contrast_var = self.slider_vars[-1]
        
        # Nitidez
        self.sharpness_scale = self.create_slider(options_frame, "Nitidez:", 2, 0.0, 3.0, 1.0)
        self.sharpness_var = self.slider_vars[-1]
        
        # Saturação
        self.saturation_scale = self.create_slider(options_frame, "Saturação:", 3, 0.0, 2.0, 1.0)
        self.saturation_var = self.slider_vars[-1]
        
        # Remoção de manchas
        tk.Label(options_frame, text="Redução de Ruído:", font=("Arial", 9)).grid(row=4, column=0, sticky="w", pady=8, padx=5)
        self.denoise_var = tk.IntVar(value=0)
        self.denoise_scale = tk.Scale(
            options_frame,
            from_=0,
            to=5,
            resolution=1,
            orient="horizontal",
            variable=self.denoise_var,
            length=220,
            command=lambda x: self.apply_adjustments_realtime()
        )
        self.denoise_scale.grid(row=4, column=1, pady=8, padx=5)
        self.denoise_scale.bind('<Double-Button-1>', lambda e: self.reset_single_slider(self.denoise_var, 0))
        
        denoise_label = tk.Label(options_frame, text="0", font=("Arial", 9), width=4)
        denoise_label.grid(row=4, column=2, pady=8)
        self.denoise_var.trace_add("write", lambda *args: denoise_label.config(text=f"{self.denoise_var.get()}"))
        
        # Botão aplicar ajustes
        apply_btn = tk.Button(
            left_frame,
            text="✨ Aplicar Ajustes",
            command=self.apply_adjustments,
            font=("Arial", 11, "bold"),
            bg="#2196F3",
            fg="white",
            padx=20,
            pady=10,
            cursor="hand2"
        )
        apply_btn.pack(pady=15, fill="x", padx=20)
        
        # Botão resetar
        reset_btn = tk.Button(
            left_frame,
            text="↺ Resetar Ajustes",
            command=self.reset_adjustments,
            font=("Arial", 9),
            bg="#757575",
            fg="white",
            padx=15,
            pady=8,
            cursor="hand2"
        )
        reset_btn.pack(pady=5, fill="x", padx=20)
        
        # Separador
        ttk.Separator(left_frame, orient='horizontal').pack(fill='x', padx=20, pady=15)
        
        # Frame de salvamento
        save_frame = tk.LabelFrame(
            left_frame, 
            text="Opções de Salvamento", 
            font=("Arial", 11, "bold"),
            pady=10,
            padx=10
        )
        save_frame.pack(fill="x", padx=20, pady=10)
        
        # Formatos
        tk.Label(save_frame, text="Formatos:", font=("Arial", 10, "bold")).pack(anchor="w", pady=(5,2))
        
        self.jpeg_var = tk.BooleanVar(value=True)
        self.png_var = tk.BooleanVar(value=False)
        self.tiff_var = tk.BooleanVar(value=False)
        
        tk.Checkbutton(save_frame, text="JPEG (Alta Qualidade - 95%)", variable=self.jpeg_var, font=("Arial", 9)).pack(anchor="w", padx=10)
        tk.Checkbutton(save_frame, text="PNG (Sem Perda)", variable=self.png_var, font=("Arial", 9)).pack(anchor="w", padx=10)
        tk.Checkbutton(save_frame, text="TIFF (Profissional)", variable=self.tiff_var, font=("Arial", 9)).pack(anchor="w", padx=10)
        
        # Tamanho da imagem
        tk.Label(save_frame, text="Tamanho de Saída:", font=("Arial", 10, "bold")).pack(anchor="w", pady=(10,2))
        
        self.size_var = tk.StringVar(value="original")
        size_options = [
            ("Tamanho Original", "original"),
            ("1920x1080 (Full HD)", "1920x1080"),
            ("1280x720 (HD)", "1280x720"),
            ("800x600 (Web)", "800x600")
        ]
        
        for text, value in size_options:
            tk.Radiobutton(save_frame, text=text, variable=self.size_var, value=value, font=("Arial", 9)).pack(anchor="w", padx=10)
        
        # Diretório de salvamento
        tk.Label(save_frame, text="Local de Salvamento:", font=("Arial", 10, "bold")).pack(anchor="w", pady=(10,5))
        
        dir_frame = tk.Frame(save_frame)
        dir_frame.pack(fill="x", padx=10, pady=5)
        
        self.dir_label = tk.Label(
            dir_frame,
            text=self.save_directory,
            font=("Arial", 8),
            fg="blue",
            anchor="w",
            wraplength=300,
            justify="left"
        )
        self.dir_label.pack(side="left", fill="x", expand=True)
        
        change_dir_btn = tk.Button(
            dir_frame,
            text="📂",
            command=self.change_save_directory,
            font=("Arial", 9),
            cursor="hand2"
        )
        change_dir_btn.pack(side="right")
        
        # Botão salvar
        save_btn = tk.Button(
            left_frame,
            text="💾 Salvar Foto Restaurada",
            command=self.save_image,
            font=("Arial", 11, "bold"),
            bg="#FF9800",
            fg="white",
            padx=20,
            pady=12,
            cursor="hand2",
            state="disabled"
        )
        save_btn.pack(pady=15, fill="x", padx=20)
        self.save_btn = save_btn
        
        # === COLUNA DIREITA - VISUALIZAÇÃO ===
        
        # Título da visualização
        preview_title = tk.Label(
            right_frame,
            text="Visualização: Antes e Depois",
            font=("Arial", 14, "bold"),
            pady=10
        )
        preview_title.pack()
        
        # Container para as duas imagens
        images_container = tk.Frame(right_frame)
        images_container.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Frame imagem original
        original_frame = tk.LabelFrame(
            images_container,
            text="📷 Original",
            font=("Arial", 11, "bold"),
            padx=5,
            pady=5
        )
        original_frame.pack(side="left", fill="both", expand=True, padx=(0, 5))
        
        self.original_canvas = tk.Canvas(original_frame, bg="gray90", highlightthickness=0)
        self.original_canvas.pack(fill="both", expand=True)
        
        # Frame imagem processada
        processed_frame = tk.LabelFrame(
            images_container,
            text="✨ Restaurada",
            font=("Arial", 11, "bold"),
            padx=5,
            pady=5
        )
        processed_frame.pack(side="right", fill="both", expand=True, padx=(5, 0))
        
        self.processed_canvas = tk.Canvas(processed_frame, bg="gray90", highlightthickness=0)
        self.processed_canvas.pack(fill="both", expand=True)
        
        # Label de instrução
        instruction_label = tk.Label(
            right_frame,
            text="💡 Dica: Carregue uma foto e ajuste os controles à esquerda",
            font=("Arial", 9, "italic"),
            fg="gray"
        )
        instruction_label.pack(pady=5)
    
    def create_slider(self, parent, label_text, row, from_val, to_val, default_val):
        """Cria um slider com label e atualização em tempo real"""
        tk.Label(parent, text=label_text, font=("Arial", 9)).grid(row=row, column=0, sticky="w", pady=8, padx=5)
        
        var = tk.DoubleVar(value=default_val)
        self.slider_vars.append(var)
        
        scale = tk.Scale(
            parent,
            from_=from_val,
            to=to_val,
            resolution=0.1,
            orient="horizontal",
            variable=var,
            length=220,
            command=lambda x: self.apply_adjustments_realtime()  # Aplica em tempo real
        )
        scale.grid(row=row, column=1, pady=8, padx=5)
        
        # Duplo clique reseta o slider
        scale.bind('<Double-Button-1>', lambda e: self.reset_single_slider(var, default_val))
        
        # Label para mostrar valor
        value_label = tk.Label(parent, text=f"{default_val:.1f}", font=("Arial", 9), width=4)
        value_label.grid(row=row, column=2, pady=8)
        
        # Atualiza o label quando o slider muda
        var.trace_add("write", lambda *args: value_label.config(text=f"{var.get():.1f}"))
        
        return scale
    
    def select_image(self):
        """Seleciona uma imagem para processar"""
        file_path = filedialog.askopenfilename(
            title="Selecione uma foto",
            filetypes=[
                ("Imagens", "*.jpg *.jpeg *.png *.bmp *.tiff *.gif"),
                ("Todos os arquivos", "*.*")
            ]
        )
        
        if file_path:
            try:
                self.image_path = file_path
                self.original_image = Image.open(file_path)
                
                # Converte para RGB se necessário
                if self.original_image.mode != 'RGB':
                    self.original_image = self.original_image.convert('RGB')
                
                # Copia para processada inicialmente
                self.processed_image = self.original_image.copy()
                
                filename = os.path.basename(file_path)
                size_mb = os.path.getsize(file_path) / (1024 * 1024)
                width, height = self.original_image.size
                
                self.file_label.config(
                    text=f"📷 {filename}\n{width}x{height} pixels | {size_mb:.2f} MB",
                    fg="black"
                )
                
                # Exibe as imagens
                self.display_images()
                
                # Habilita o botão de salvar
                self.save_btn.config(state="normal")
                
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao carregar imagem:\n{str(e)}")
    
    def display_processed_image(self):
        """Atualiza apenas a imagem processada (mais rápido para tempo real)"""
        if not self.processed_image:
            return
        
        # Obtém tamanho disponível do canvas
        self.processed_canvas.update()
        canvas_width = self.processed_canvas.winfo_width() - 10
        canvas_height = self.processed_canvas.winfo_height() - 10
        
        # Limita o tamanho máximo
        max_width = max(canvas_width, 400)
        max_height = max(canvas_height, 400)
        
        # Exibe imagem processada
        processed_display = self.resize_for_display(self.processed_image, max_width, max_height)
        self.processed_photo = ImageTk.PhotoImage(processed_display)
        
        self.processed_canvas.delete("all")
        self.processed_canvas.create_image(
            canvas_width // 2,
            canvas_height // 2,
            image=self.processed_photo,
            anchor="center"
        )
    
    def display_images(self):
        """Exibe as imagens original e processada nos canvas"""
        if not self.original_image:
            return
        
        # Obtém tamanho disponível dos canvas
        self.original_canvas.update()
        canvas_width = self.original_canvas.winfo_width() - 10
        canvas_height = self.original_canvas.winfo_height() - 10
        
        # Limita o tamanho máximo
        max_width = max(canvas_width, 400)
        max_height = max(canvas_height, 400)
        
        # Exibe imagem original
        original_display = self.resize_for_display(self.original_image, max_width, max_height)
        self.original_photo = ImageTk.PhotoImage(original_display)
        
        self.original_canvas.delete("all")
        self.original_canvas.create_image(
            canvas_width // 2,
            canvas_height // 2,
            image=self.original_photo,
            anchor="center"
        )
        
        # Exibe imagem processada
        if self.processed_image:
            processed_display = self.resize_for_display(self.processed_image, max_width, max_height)
            self.processed_photo = ImageTk.PhotoImage(processed_display)
            
            self.processed_canvas.delete("all")
            self.processed_canvas.create_image(
                canvas_width // 2,
                canvas_height // 2,
                image=self.processed_photo,
                anchor="center"
            )
    
    def resize_for_display(self, image, max_width, max_height):
        """Redimensiona imagem mantendo proporção para exibição"""
        img_width, img_height = image.size
        
        # Calcula proporção
        ratio = min(max_width / img_width, max_height / img_height)
        
        if ratio < 1:
            new_width = int(img_width * ratio)
            new_height = int(img_height * ratio)
            return image.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        return image
    
    def apply_adjustments_realtime(self):
        """Aplica os ajustes em tempo real enquanto mexe nos sliders"""
        if not self.original_image:
            return
        
        try:
            # Começa com a imagem original
            img = self.original_image.copy()
            
            # Aplica ajustes
            # Brilho
            enhancer = ImageEnhance.Brightness(img)
            img = enhancer.enhance(self.brightness_var.get())
            
            # Contraste
            enhancer = ImageEnhance.Contrast(img)
            img = enhancer.enhance(self.contrast_var.get())
            
            # Saturação
            enhancer = ImageEnhance.Color(img)
            img = enhancer.enhance(self.saturation_var.get())
            
            # Nitidez
            enhancer = ImageEnhance.Sharpness(img)
            img = enhancer.enhance(self.sharpness_var.get())
            
            # Filtro adicional de nitidez se necessário
            if self.sharpness_var.get() > 1.8:
                img = img.filter(ImageFilter.SHARPEN)
            
            # Redução de ruído/manchas
            denoise_level = self.denoise_var.get()
            if denoise_level > 0:
                # Aplica filtro de suavização múltiplas vezes baseado no nível
                for _ in range(denoise_level):
                    img = img.filter(ImageFilter.SMOOTH)
                
                # Se nível alto, aplica filtro mais forte
                if denoise_level >= 3:
                    img = img.filter(ImageFilter.MedianFilter(size=3))
            
            self.processed_image = img
            
            # Atualiza apenas a visualização processada
            self.display_processed_image()
            
        except Exception as e:
            print(f"Erro ao processar em tempo real: {str(e)}")
    
    def apply_adjustments(self):
        """Aplica os ajustes à imagem (mantido para compatibilidade com o botão)"""
        self.apply_adjustments_realtime()
    
    def reset_single_slider(self, var, default_value):
        """Reseta um slider individual ao dar duplo clique"""
        var.set(default_value)
        self.apply_adjustments_realtime()
    
    def reset_adjustments(self):
        """Reseta todos os ajustes para valores padrão"""
        self.brightness_var.set(1.0)
        self.contrast_var.set(1.0)
        self.sharpness_var.set(1.0)
        self.saturation_var.set(1.0)
        self.denoise_var.set(0)
        
        if self.original_image:
            self.processed_image = self.original_image.copy()
            self.display_images()
    
    def change_save_directory(self):
        """Permite ao usuário escolher o diretório de salvamento"""
        directory = filedialog.askdirectory(
            title="Selecione a pasta para salvar",
            initialdir=self.save_directory
        )
        
        if directory:
            self.save_directory = directory
            self.dir_label.config(text=directory)
    
    def save_image(self):
        """Salva a imagem processada nos formatos selecionados"""
        if not self.processed_image:
            messagebox.showwarning("Atenção", "Nenhuma imagem para salvar!")
            return
        
        # Verifica se pelo menos um formato foi selecionado
        if not (self.jpeg_var.get() or self.png_var.get() or self.tiff_var.get()):
            messagebox.showwarning("Atenção", "Selecione pelo menos um formato de salvamento!")
            return
        
        try:
            # Prepara a imagem para salvamento com o tamanho escolhido
            img_to_save = self.processed_image.copy()
            
            if self.size_var.get() != "original":
                target_size = self.size_var.get().split('x')
                target_width = int(target_size[0])
                target_height = int(target_size[1])
                
                # Redimensiona mantendo proporção
                img_to_save.thumbnail((target_width, target_height), Image.Resampling.LANCZOS)
            
            # Nome base do arquivo
            original_name = os.path.splitext(os.path.basename(self.image_path))[0]
            base_name = f"{original_name}_restaurada"
            
            saved_files = []
            total_size = 0
            
            # Salva em JPEG
            if self.jpeg_var.get():
                jpeg_path = os.path.join(self.save_directory, f"{base_name}.jpg")
                img_to_save.save(jpeg_path, "JPEG", quality=95, optimize=True)
                saved_files.append(f"JPEG ({os.path.getsize(jpeg_path) / 1024:.1f} KB)")
                total_size += os.path.getsize(jpeg_path)
            
            # Salva em PNG
            if self.png_var.get():
                png_path = os.path.join(self.save_directory, f"{base_name}.png")
                img_to_save.save(png_path, "PNG", optimize=True)
                saved_files.append(f"PNG ({os.path.getsize(png_path) / 1024:.1f} KB)")
                total_size += os.path.getsize(png_path)
            
            # Salva em TIFF
            if self.tiff_var.get():
                tiff_path = os.path.join(self.save_directory, f"{base_name}.tiff")
                img_to_save.save(tiff_path, "TIFF", compression="tiff_deflate")
                saved_files.append(f"TIFF ({os.path.getsize(tiff_path) / 1024:.1f} KB)")
                total_size += os.path.getsize(tiff_path)
            
            width, height = img_to_save.size
            
            messagebox.showinfo(
                "Sucesso!", 
                f"✅ Foto salva com sucesso!\n\n"
                f"Formatos salvos:\n" + "\n".join([f"  • {f}" for f in saved_files]) + "\n\n"
                f"Tamanho final: {width}x{height} pixels\n"
                f"Tamanho total: {total_size / (1024*1024):.2f} MB\n\n"
                f"Local:\n{self.save_directory}"
            )
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao salvar imagem:\n{str(e)}")

# Executa o aplicativo
if __name__ == "__main__":
    root = tk.Tk()
    app = PhotoRestorerApp(root)
    root.mainloop()