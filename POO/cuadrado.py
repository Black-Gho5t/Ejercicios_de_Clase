

class cuadrado():
    size = 3
    color = ""
    mod = ""
    charcter = ""

    def __init__(self, size, color, mod, charcter):
        self.size = size
        self.color = color
        self.mod = mod
        self.charcter = charcter

        # * getters ===================================================

    def get_size(self):
        return self.size
    
    def get_color(self):
        return self.color
    
    def get_mod(self):
        return self.mod
    
    def get_charcter(self):
        return self.charcter

        # ? setters ====================================================

    def set_size(self, size):
        if size < 3:
            print("El tamaño debe ser mayor o igual a 3")
        else:
            self.size = size

    def set_color(self, color):
        self.color = color
    
    def set_mod(self, mod):
        if mod != 1 and mod != 2:
            print("")
        else:
            self.mod = mod
    
    def set_charcter(self, charcter):
        self.charcter = charcter

    def color_list(self):
        match self.color:
            case "ROJO":
                return '\033[31m'
            case "VERDE":
                return '\033[32m'
            case "AMARILLO":
                return '\033[33m'
            case "AZUL":
                return '\033[34m'
            case "MAGENTA":
                return '\033[35m'
            case "CYAN":
                return '\033[36m'
            case "BLANCO":
                return '\033[37m'
            case _:
                print("Color no valido")
                return ""

    def draw(self):
        if self.mod == 1:
            for i in range(self.size):
                for j in range(self.size):
                    if i == 0 or i == self.size - 1 or j == 0 or j == self.size - 1:
                        print(self.color_list() + self.charcter + '\033[0m', end=" ")
                    else:
                        print(" ", end=" ")
                print()
        elif self.mod == 2:
            for i in range(self.size):
                for j in range(self.size):
                    print(self.color_list() + self.charcter + '\033[0m', end=" ")
                print()

cuadrado1 = cuadrado(5, "ROJO", 1, "*")

cuadrado1.draw()


# ROJO = '\033[31m'
# VERDE = '\033[32m'
# AMARILLO = '\033[33m'
# AZUL = '\033[34m'
# MAGENTA = '\033[35m'
# CYAN = '\033[36m'
# BLANCO = '\033[37m'
# RESET = '\033[0m'