import customtkinter as ctk 

class App(ctk.CTk): 
    def __init__(self):
        super().__init__()  

        # Configurações iniciais da janela
        self.title("CustomTkinter App")
        self.geometry("400x300") 
        self.font_size = 14

        # Label com texto de exemplo
        self.label = ctk.CTkLabel(self, text="Olá, CustomTkinter!", font=("Arial", self.font_size))
        self.label.pack(pady=20)

        # Botão de exemplo
        self.button = ctk.CTkButton(self, text="Clique aqui", command=self.on_button_click, font=("Arial", self.font_size))
        self.button.pack(pady=10)

        # Frame para os botões "+" e "-"
        self.control_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.control_frame.place(relx=1.0, rely=0.0, anchor="ne", x=-10, y=10)

        # Botão para aumentar o tamanho da fonte
        self.increase_button = ctk.CTkButton(self.control_frame, text="+", width=30, command=self.increase_font)
        self.increase_button.pack(side="left", padx=5)

        # Botão para diminuir o tamanho da fonte
        self.decrease_button = ctk.CTkButton(self.control_frame, text="-", width=30, command=self.decrease_font)
        self.decrease_button.pack(side="left", padx=5)

    # Função chamada quando o botão "Clique aqui" é pressionado
    def on_button_click(self):
        self.label.configure(text="Botão acionado!")  # Atualiza o texto do label

    # Função para aumentar o tamanho da fonte
    def increase_font(self):
        self.font_size += 2  # Incrementa o tamanho da fonte em 2
        self.update_font()  # Atualiza a fonte dos widgets

    # Função para diminuir o tamanho da fonte
    def decrease_font(self):
        if self.font_size > 8:  # Garante que o tamanho da fonte não fique menor que 8
            self.font_size -= 2  # Decrementa o tamanho da fonte em 2
            self.update_font()  # Atualiza a fonte dos widgets

    # Função para atualizar a fonte dos widgets
    def update_font(self):
        self.label.configure(font=("Arial", self.font_size))  # Atualiza a fonte do label
        self.button.configure(font=("Arial", self.font_size))  # Atualiza a fonte do botão

if __name__ == "__main__":
    app = App() 
    app.mainloop()