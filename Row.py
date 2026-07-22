codigo = input()

# Reemplazamos los códigos de dos letras primero
codigo = codigo.replace("--", 2)
codigo = codigo.replace("-.", 1)

# Reemplazamos el de una letra al final
codigo = codigo.replace(".", 0)

print(int(codigo))