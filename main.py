import tkinter as tk
from tkinter import ttk
import threading
import time
from update_checker import check_updates_in_background

class HelloWorldApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Hello World - v1.0.0")
        self.root.geometry("400x300")
        
        self.setup_ui()
        self.check_for_updates()
    
    def setup_ui(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Título
        title_label = ttk.Label(main_frame, text="Hello World App", 
                               font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, pady=10)
        
        # Mensagem
        message_label = ttk.Label(main_frame, text="Bem-vindo ao meu aplicativo!", 
                                 font=("Arial", 12))
        message_label.grid(row=1, column=0, pady=5)
        
        # Botão
        button = ttk.Button(main_frame, text="Clique aqui!", 
                           command=self.show_message)
        button.grid(row=2, column=0, pady=20)
        
        # Status
        self.status_label = ttk.Label(main_frame, text="Verificando atualizações...", 
                                     font=("Arial", 10))
        self.status_label.grid(row=3, column=0, pady=10)
        
        # Configurar expansão
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
    
    def show_message(self):
        """Mostra uma mensagem quando o botão é clicado"""
        from tkinter import messagebox
        messagebox.showinfo("Mensagem", "Olá! Este é um aplicativo Hello World!")
    
    def check_for_updates(self):
        """Verifica atualizações em segundo plano"""
        def update_check():
            time.sleep(2)  # Espera inicial
            try:
                # Esta é a versão atual do aplicativo
                check_updates_in_background("1.0.0")
                self.status_label.config(text="Aplicativo pronto!")
            except Exception as e:
                self.status_label.config(text="Erro na verificação de atualizações")
        
        # Executa a verificação em uma thread separada
        thread = threading.Thread(target=update_check, daemon=True)
        thread.start()

def main():
    root = tk.Tk()
    app = HelloWorldApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()