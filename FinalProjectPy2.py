import os
import tkinter as tk
from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox


root = tk.Tk()
root.title("GUI CRUD")
root.geometry("1000x400")
namafile = tk.StringVar()


def file_input():
    filename = filename_entry.get()
    f = teks_entry.get('1.0', tk.END).strip()

    try: 
        with open(filename + '.txt', 'w') as file:
            file.write(f)
            messagebox.showinfo("Success", f"File {filename} Berhasil Dibuat")
            teks_entry.delete('1.0', tk.END)
    except Exception as e:
            messagebox.showerror("Error",f"File {filename} Gagal Dibuat")

    teks_entry.delete('1.0', tk.END)

def file_append():
    filename = filename_entry.get()
    f = teks_entry.get('1.0', tk.END).strip()

    try: 
        with open(filename + '.txt', 'a') as file:
            file.write("\n" + f)
            messagebox.showinfo("Success", f"Data berhasil ditambahkan pada File {filename}")
    except Exception as e:
            messagebox.showerror("Error",f"Data gagal ditambahkan pada File {filename}")
    
    teks_entry.delete('1.0', tk.END)

def file_read():
    filename = filename_entry.get()
    try: 
        with open(filename + '.txt', 'r') as file:
            isi = file.read()
            tampil_entry.delete('1.0', tk.END)
            tampil_entry.insert(tk.END, isi)

    except FileNotFoundError:
         tampil_entry.delete('1.0', tk.END)
         tampil_entry.insert(tk.END, "File tidak ditemukan")

def file_snu():
    filename = filename_entry.get()
    search_text = search_entry.get()
    update_text = update_entry.get()

    try:
        with open(filename + '.txt', 'r') as file:
            data = file.read()
            data = data.replace(search_text, update_text)
            tampil_entry.delete('1.0', tk.END)
            tampil_entry.insert(tk.END, "Teks berhasil diperbarui")
        with open(filename + '.txt', 'w') as file:
            file.write(data)
         
    except FileNotFoundError:
         tampil_entry.delete('1.0', tk.END)
         tampil_entry.insert(tk.END, "File tidak ditemukan")

    search_entry.delete('0', tk.END)
    update_entry.delete('0', tk.END)

def file_del():
    filename = filedel_entry.get()
    if not filename:
        messagebox.showinfo("Peringatan", "Masukkan nama file terlebih dahulu")
        return
    if not os.path.exists(filename + '.txt'):
        tampil_entry.delete('1.0', tk.END)
        tampil_entry.insert(tk.END, "File tidak ditemukan")
        return
    question = messagebox.askyesno("Konfirmasi",f"Apakah anda yakin ingin menghapus file {filename} ini?")
    if question == YES:
        try: 
            os.remove(filename + '.txt')
            tampil_entry.delete('1.0', tk.END)
            tampil_entry.insert(tk.END, "File berhasil dihapus")
        except Exception as e:
            messagebox.showerror("Error",f"File {filename} Tidak ditemukan")


filename_label = tk.Label(root, text = "Nama File : ", font = 5).grid(row = 0, column= 0, pady=(0,15))
filename_entry = tk.Entry(root, font = 5, textvariable=file_input, relief="ridge", width= 20, borderwidth=2)
filename_entry.grid(row = 0, column= 1, pady=(0,15))

teks_label = tk.Label(root, text = "Teks", font = 5).grid(row = 1, column = 0)
teks_entry = tk.Text(root, font = 5, relief="ridge", height = 10, width= 20, borderwidth=2)
teks_entry.grid(row = 1, column= 1)
create_btn = tk.Button(root, text = 'Create', font = 5, command = file_input).grid(row = 1, column= 2)
append_dbtn = tk.Button(root, text = 'Append', font = 5, command= file_append).grid(row = 1, column= 2, pady=(100,0))

tampil_label = tk.Label(root, text = "Tampil : ", font = 5).grid(row = 1, column= 3)
tampil_entry = tk.Text(root, font = 5, relief="ridge", height = 10, width= 20, borderwidth=2)
tampil_entry.grid(row = 1, column=4)
read_btn = tk.Button(root, text = 'Read', font = 5, command= file_read).grid(row = 1, column= 5, padx=(10,0))

search_label = tk.Label(root, text = "Search Text : ", font = 5).grid(row = 3, column= 0, padx = (15,0), pady=(15,0))
search_entry = tk.Entry(root, font = 5, relief="ridge", width= 20, borderwidth=2)
search_entry.grid(row = 3, column=1, pady=(15,0))
update_label = tk.Label(root, text = "Update Text : ", font = 5).grid(row = 3, column= 3, padx = (15,0), pady=(15,0))
update_entry = tk.Entry(root, font = 5, relief="ridge", width= 20, borderwidth=2)
update_entry.grid(row = 3, column=4, pady=(15,0))
update_btn = tk.Button(root, text = 'Update', font = 5, command = file_snu).grid(row = 3, column= 5, padx = (10, 0), pady=(15,0))

file_label = tk.Label(root, text = "File : ", font = 5).grid(row = 4, column= 0)
filedel_entry = tk.Entry(root, font = 5, relief="ridge", width = 20, borderwidth=2)
filedel_entry.grid(row = 4, column=1)
delete_btn = tk.Button(root, text = 'Delete', font = 5, command = file_del).grid(row = 4, column= 2, padx = (15,0))

root.mainloop()