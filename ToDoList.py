import customtkinter as ctk
import tkinter as tk
import os

task_storage = "tarefas.txt"

tasks = []

#funcoes
def carregar_task():
    if os.path.exists(task_storage):
        with open(task_storage, "r", encoding="utf-8") as f:
            for linha in f:
                if "|" in linha:
                    texto, flag = linha.strip().split("|")
                    tasks.append([texto, bool(int(flag))])
    atualizar_lista()

def salvar_task():
    with open(task_storage, "w", encoding="utf-8") as f:
        for t, c in tasks:
            f.write(f"{t}|{int(c)}\n")

def adicionar_task():
    task = caixadetexto.get()
    if task:
        tasks.append([task, False])
        caixadetexto.delete(0, "end")
        atualizar_lista()
        salvar_task()
    else:
       pass

def remover_task():
    selecionadas = lista_task.curselection()
    for s in selecionadas[::-1]:
        tasks.pop(s)
    atualizar_lista()
    salvar_task()

def atualizar_lista():
    lista_task.delete(0, "end")
    for i, (task, concluido) in enumerate(tasks, 1):
        texto = f"{i}. {task}"
        lista_task.insert("end", texto)
        if concluido:
            lista_task.itemconfig(i-1, fg="gray")
            lista_task.itemconfig(i-1,selectbackground="#888888")
        else:
            lista_task.itemconfig(i-1, fg="white")
            lista_task.itemconfig(i-1, selectbackground="#505050")
        

def concluir_task():
    selecionadas = lista_task.curselection()
    for s in selecionadas:
        tasks[s][1] = not tasks[s][1]
    atualizar_lista()
    salvar_task()


#interface
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

root = ctk.CTk()
root.title("ToDo-List")
root.geometry("800x600")
root.minsize(600, 300)

#widgets
titulo = ctk.CTkLabel(root, text="📌 To-Do List", font=("Segoe UI", 20, "bold"))
titulo.pack(pady=15)

caixadetexto = ctk.CTkEntry(root, width=300, placeholder_text="Digite sua próxima tarefa...")
caixadetexto.pack(pady=10, fill="x", padx=20)

borda_botoes = ctk.CTkFrame(root, fg_color="transparent")
borda_botoes.pack(pady=5)

btn_addtask = ctk.CTkButton(borda_botoes, text="➕ Adicionar", command=adicionar_task, width=120, corner_radius= 10, fg_color="#3C7588", hover_color= "#294D58")
btn_addtask.grid(row=0, column=0, padx=5)

btn_removertask = ctk.CTkButton(borda_botoes, text="🗑️ Remover", command=remover_task, width=120, corner_radius= 10, fg_color="#A01414", hover_color="#3b1b1b")
btn_removertask.grid(row=0, column=1, padx=5)

btn_concluirtask = ctk.CTkButton(borda_botoes, text="✅ Concluir/Desfazer", command=concluir_task, width=120, corner_radius= 10, fg_color="#548541", hover_color="#193A1C")
btn_concluirtask.grid(row=0, column=2, padx=5)


frame_lista = ctk.CTkFrame(root, fg_color="transparent")
frame_lista.pack(padx=20, pady=10, fill="both", expand=True)

scrollbar = tk.Scrollbar(frame_lista)
scrollbar.pack(side="right", fill="y")

lista_task = tk.Listbox(frame_lista, width=50, font=("Segoe UI", 11), bg="#2b2b2b", fg="white", selectbackground="#575757", yscrollcommand=scrollbar.set)
lista_task.pack(side="left", fill="both", expand=True)
scrollbar.config(command=lista_task.yview)

carregar_task()

root.mainloop()