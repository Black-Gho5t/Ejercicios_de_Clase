import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

class Producto {
    String clave;
    String nombre;
    double precio;
    int unidades;

    public Producto(String clave, String nombre, double precio, int unidades) {
        this.clave = clave;
        this.nombre = nombre;
        this.precio = precio;
        this.unidades = unidades;
    }
}

class Tienda {
    public static final String ROJO = "\033[31m";
    public static final String VERDE = "\033[32m";
    public static final String MAGENTA = "\033[35m";
    public static final String CYAN = "\033[36m";
    public static final String AZUL = "\033[34m";
    public static final String RESET = "\033[0m";

    private List<Producto> productos;

    public Tienda() {
        this.productos = new ArrayList<>();
    }

    public void agregarProducto(String clave, String nombre, double precio, int unidades) {
        productos.add(new Producto(clave, nombre, precio, unidades));
    }

    public void mostrarProductos() {
        System.out.println("Productos disponibles:");
        for (Producto p : productos) {
            System.out.printf("Nombre: %s%s%s, Precio: %s%.2f%s, Unidades: %s%d%s\n",
                    AZUL, p.nombre, RESET, VERDE, p.precio, RESET, CYAN, p.unidades, RESET);
        }
    }

    public void buscarProducto(String nombre) {
        System.out.println("\nBuscando el producto " + nombre);
        for (Producto p : productos) {
            if (p.nombre.equalsIgnoreCase(nombre)) {
                System.out.println("Producto encontrado");
                System.out.printf("Nombre: %s%s%s, Precio: %s%.2f%s, Unidades: %s%d%s\n",
                        AZUL, p.nombre, RESET, VERDE, p.precio, RESET, CYAN, p.unidades, RESET);
                return;
            }
        }
        System.out.printf("%sProducto %s no encontrado.%s\n", ROJO, nombre, RESET);
    }

    public void consultarInventario() {
        int totalProductos = 0;
        for (Producto p : productos) {
            System.out.printf("%s%s%s..............................%s%d unidades%s\n",
                    AZUL, p.nombre, RESET, VERDE, p.unidades, RESET);
            totalProductos += p.unidades;
        }
        System.out.printf("%sTotal de productos:%s %s%d%s\n\n", MAGENTA, RESET, AZUL, totalProductos, RESET);
    }

    public void venderProducto(String nombre, int unidades) {
        for (Producto p : productos) {
            if (p.nombre.equalsIgnoreCase(nombre)) {
                if (p.unidades >= unidades) {
                    p.unidades -= unidades;
                    double precioTotal = p.precio * unidades;
                    System.out.printf("Total a pagar..................................................... $%.2f\n", precioTotal);
                    System.out.printf("Se han vendido %d unidades de %s.\n", unidades, nombre);
                } else {
                    System.out.printf("%sNo hay suficientes unidades de %s para vender.%s\n", ROJO, nombre, RESET);
                }
                return;
            }
        }
        System.out.printf("%sProducto %s no encontrado.%s\n\n", ROJO, nombre, RESET);
    }
}

public class Main {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        Tienda tienda = new Tienda();

        tienda.agregarProducto("001", "Manzzzanas", 1.5, 100);
        tienda.agregarProducto("002", "Fijoles la costenia", 15.0, 20);

        String[] opciones = {
            "Agregar Producto", "Mostrar Productos", "Buscar Producto",
            "Consultar Inventario", "Vender Producto", "Salir"
        };

        while (true) {
            System.out.println("\nSelecciona una opción:");
            for (int i = 0; i < opciones.length; i++) {
                System.out.println((i + 1) + ". " + opciones[i]);
            }
            System.out.print("Opcion: ");
            
            int opcion;
            try {
                opcion = Integer.parseInt(scanner.nextLine());
            } catch (NumberFormatException e) {
                System.out.println("Por favor ingresa un número válido.");
                continue;
            }

            if (opcion < 1 || opcion > 6) continue;

            String action = opciones[opcion - 1];
            System.out.printf("\n%s\n====================================\n\n", action);

            switch (action) {
                case "Agregar Producto":
                    System.out.print("Ingresa la clave de producto: ");
                    String clave = scanner.nextLine();
                    System.out.print("Ingresa el nombre del producto: ");
                    String nombre = scanner.nextLine();
                    System.out.print("Ingresa el precio del producto: ");
                    double precio = Double.parseDouble(scanner.nextLine());
                    System.out.print("Ingresa la cantidad de unidades del producto: ");
                    int unidades = Integer.parseInt(scanner.nextLine());
                    tienda.agregarProducto(clave, nombre, precio, unidades);
                    break;
                case "Mostrar Productos":
                    tienda.mostrarProductos();
                    break;
                case "Buscar Producto":
                    System.out.print("Ingresa el nombre del producto a buscar: ");
                    String nombreBuscar = scanner.nextLine();
                    tienda.buscarProducto(nombreBuscar);
                    break;
                case "Consultar Inventario":
                    tienda.consultarInventario();
                    break;
                case "Vender Producto":
                    System.out.print("Ingresa el nombre del producto a vender: ");
                    String nombreVender = scanner.nextLine();
                    System.out.print("Ingresa la cantidad de unidades a vender: ");
                    int unidadesVender = Integer.parseInt(scanner.nextLine());
                    tienda.venderProducto(nombreVender, unidadesVender);
                    break;
                case "Salir":
                    scanner.close();
                    return;
            }
        }
    }
}