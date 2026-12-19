# r = read
# w = write
# a = append
f = open("diario.txt", "r", encoding="utf-8")
todo = f.read()
f.close()

print("El archivo diario.txt tiene", len(todo.splitlines()), "líneas.")