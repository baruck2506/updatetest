import requests
import json
import webbrowser
from packaging import version
import tkinter as tk
from tkinter import messagebox
import threading

class UpdateChecker:
    def __init__(self, current_version):
        self.current_version = current_version
        self.version_url = "https://raw.githubusercontent.com/baruck2506/updatetest/main/version.json"
    
    def check_for_updates(self):
        """Verifica se há atualizações disponíveis"""
        try:
            response = requests.get(self.version_url, timeout=10)
            response.raise_for_status()
            remote_data = response.json()
            
            if version.parse(remote_data['version']) > version.parse(self.current_version):
                return {
                    'update_available': True,
                    'latest_version': remote_data['version'],
                    'download_url': remote_data['download_url'],
                    'changelog': remote_data['changelog']
                }
            else:
                return {'update_available': False}
                
        except Exception as e:
            print(f"Erro ao verificar atualizações: {e}")
            return {'update_available': False, 'error': str(e)}
    
    def show_update_dialog(self, update_info):
        """Mostra diálogo de atualização"""
        root = tk.Tk()
        root.withdraw()
        
        result = messagebox.askyesno(
            "Atualização Disponível",
            f"Nova versão {update_info['latest_version']} disponível!\n\n"
            f"Novidades:\n{update_info['changelog']}\n\n"
            "Deseja baixar agora?"
        )
        
        if result:
            webbrowser.open(update_info['download_url'])
        
        root.destroy()

def check_updates_in_background(current_version):
    """Função para verificar atualizações em segundo plano"""
    checker = UpdateChecker(current_version)
    update_info = checker.check_for_updates()
    
    if update_info.get('update_available'):
        checker.show_update_dialog(update_info)

if __name__ == "__main__":
    # Teste do verificador de atualizações
    checker = UpdateChecker("1.0.0")
    result = checker.check_for_updates()
    print(result)