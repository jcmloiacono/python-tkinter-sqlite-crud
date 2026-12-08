# Python Tkinter SQLite CRUD

[English](#english) | [Italiano](#italiano)

## English

A small desktop CRUD exercise using Python, Tkinter and SQLite. It was developed while following the [Píldoras Informáticas Python course](https://www.youtube.com/watch?v=kbTl3DaFJUk) and separated from [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal/tree/master/Practicas%20Graficas/Graficas). This version updates the original exercise.

The Spanish-language interface creates, reads, updates and deletes local records by ID. The name is required; surname, address and comments are optional. Deletion requires confirmation. SQL statements use parameters and the app reports missing records and invalid IDs.

The original password field has been removed. This is a learning example without authentication or encryption; use fictitious data rather than sensitive information. The original database is not included or migrated.

### Run

Python 3, Tkinter and a graphical desktop environment are required. No third-party packages are needed.

```bash
python3 crud.py
```

A local `records.sqlite3` database is created in the working directory on first launch and excluded from Git. Use the record ID to read, update or delete an entry.

## Italiano

Un piccolo esercizio desktop CRUD con Python, Tkinter e SQLite. È stato sviluppato seguendo il [corso Python di Píldoras Informáticas](https://www.youtube.com/watch?v=kbTl3DaFJUk) e separato da [Python3 Personal](https://github.com/jcmloiacono/Python3-Personal/tree/master/Practicas%20Graficas/Graficas). Questa versione aggiorna l'esercizio originale.

L'interfaccia in spagnolo consente di creare, leggere, aggiornare ed eliminare record locali tramite ID. Il nome è obbligatorio; cognome, indirizzo e commenti sono facoltativi. L'eliminazione richiede conferma. Le istruzioni SQL usano parametri e l'app segnala record mancanti e ID non validi.

Il campo password originale è stato rimosso. È un esempio didattico senza autenticazione né cifratura: usare dati fittizi, non informazioni sensibili. Il database originale non è incluso né migrato.

### Avvio

Sono necessari Python 3, Tkinter e un ambiente desktop grafico. Non servono pacchetti di terze parti.

```bash
python3 crud.py
```

Al primo avvio viene creato un database locale `records.sqlite3` nella cartella di lavoro, escluso da Git. Utilizzare l'ID del record per leggerlo, aggiornarlo o eliminarlo.
