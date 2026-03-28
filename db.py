import sqlite3

conn = sqlite3.connect('books.db')
curr = conn.cursor()
# curr.execute('''create table books(
#                     Name text,
#                     Email text,
#                     City text
             

#              )''')
try:

    curr.execute('insert into books values (?,?,?)', ('Smith', 'smith@gmail.com', 'Lahore'))
except Exception as e:
    print(e)
else:
    print('Record has been successfully inserted to Database')
conn.commit()
conn.close()