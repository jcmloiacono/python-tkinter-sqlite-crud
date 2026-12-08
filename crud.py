"""Educational Tkinter and SQLite CRUD interface."""

import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk

from storage import RecordStore


class CrudApp:
    def __init__(self, root, store):
        self.root = root
        self.store = store
        root.title('Práctica CRUD con SQLite')
        frame = ttk.Frame(root, padding=16)
        frame.grid(sticky='nsew')
        self.fields = {}
        for row, (key, label) in enumerate((('id', 'ID'), ('first_name', 'Nombre'),
                                             ('last_name', 'Apellido'), ('address', 'Dirección'))):
            ttk.Label(frame, text=label).grid(row=row, column=0, sticky='w', padx=4, pady=4)
            variable = tk.StringVar()
            self.fields[key] = variable
            ttk.Entry(frame, textvariable=variable, width=35).grid(row=row, column=1, sticky='ew', padx=4, pady=4)
        ttk.Label(frame, text='Comentarios').grid(row=4, column=0, sticky='nw', padx=4, pady=4)
        self.comments = tk.Text(frame, width=35, height=5)
        self.comments.grid(row=4, column=1, padx=4, pady=4)
        buttons = ttk.Frame(frame)
        buttons.grid(row=5, column=0, columnspan=2, pady=10)
        for label, callback in (('Crear', self.create), ('Leer', self.read),
                                ('Actualizar', self.update), ('Eliminar', self.delete),
                                ('Limpiar', self.clear)):
            ttk.Button(buttons, text=label, command=callback).pack(side='left', padx=2)

    def values(self):
        return (self.fields['first_name'].get(), self.fields['last_name'].get(),
                self.fields['address'].get(), self.comments.get('1.0', 'end-1c'))

    def record_id(self):
        value = self.fields['id'].get().strip()
        if not value.isascii() or not value.isdigit() or int(value) < 1:
            raise ValueError('Introduce un ID numérico mayor que cero.')
        record_id = int(value)
        if record_id > 2**63 - 1:
            raise ValueError('El ID es demasiado grande.')
        return record_id

    def run_action(self, action):
        try:
            action()
        except (ValueError, sqlite3.Error) as exc:
            messagebox.showerror('CRUD', str(exc), parent=self.root)

    def create(self):
        def action():
            record_id = self.store.create(*self.values())
            self.fields['id'].set(str(record_id))
            messagebox.showinfo('CRUD', f'Registro creado con ID {record_id}.', parent=self.root)
        self.run_action(action)

    def read(self):
        def action():
            record = self.store.read(self.record_id())
            if record is None:
                messagebox.showinfo('CRUD', 'Registro no encontrado.', parent=self.root)
                return
            for key, value in zip(('first_name', 'last_name', 'address'), record[1:4]):
                self.fields[key].set(value)
            self.comments.delete('1.0', 'end')
            self.comments.insert('1.0', record[4])
        self.run_action(action)

    def update(self):
        def action():
            updated = self.store.update(self.record_id(), *self.values())
            messagebox.showinfo('CRUD', 'Registro actualizado.' if updated else 'Registro no encontrado.', parent=self.root)
        self.run_action(action)

    def delete(self):
        def action():
            record_id = self.record_id()
            if not messagebox.askyesno('Eliminar', f'¿Eliminar el registro {record_id}?', parent=self.root):
                return
            deleted = self.store.delete(record_id)
            if deleted:
                self.clear()
            messagebox.showinfo('CRUD', 'Registro eliminado.' if deleted else 'Registro no encontrado.', parent=self.root)
        self.run_action(action)

    def clear(self):
        for variable in self.fields.values():
            variable.set('')
        self.comments.delete('1.0', 'end')


def main():
    root = tk.Tk()
    CrudApp(root, RecordStore())
    root.mainloop()


if __name__ == '__main__':
    main()
