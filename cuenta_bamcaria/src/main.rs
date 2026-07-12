// Nombre del banco (constante)
const BANCO: &str = "Banco Rust";

// Definición de la clase (struct)
struct Cliente {
    nombre: String,
    saldo: f64,
}

// Implementación de los métodos de la clase
impl Cliente {
    // ==========================
    // Constructor
    // Inicializa el nombre con "Sin nombre"
    // y el saldo con 0.0
    // ==========================
    fn new() -> Cliente {
        Cliente {
            nombre: String::from("Sin nombre"),
            saldo: 0.0,
        }
    }

    // ==========================
    // Getter del nombre
    // Devuelve una referencia al nombre
    // ==========================
    fn get_nombre(&self) -> &String {
        &self.nombre
    }

    // ==========================
    // Getter del saldo
    // Devuelve el saldo actual
    // ==========================
    fn get_saldo(&self) -> f64 {
        self.saldo
    }

    // ==========================
    // Setter del nombre
    // Cambia el nombre del cliente
    // ==========================
    fn set_nombre(&mut self, nuevo_nombre: String) {
        self.nombre = nuevo_nombre;
    }

    // ==========================
    // Setter del saldo
    // Permite modificar el saldo
    // Solo acepta valores positivos
    // ==========================
    fn set_saldo(&mut self, nuevo_saldo: f64) {
        if nuevo_saldo >= 0.0 {
            self.saldo = nuevo_saldo;
        } else {
            println!("El saldo no puede ser negativo.");
        }
    }

    // ==========================
    // Depositar dinero
    // Aumenta el saldo
    // ==========================
    fn depositar(&mut self, monto: f64) {
        if monto > 0.0 {
            self.saldo += monto;
            println!("Depósito realizado por ${}", monto);
        } else {
            println!("El monto debe ser mayor que cero.");
        }
    }

    // ==========================
    // Retirar dinero
    // Verifica que exista saldo suficiente
    // ==========================
    fn retirar(&mut self, monto: f64) {
        if monto <= 0.0 {
            println!("El monto debe ser mayor que cero.");
        } else if monto > self.saldo {
            println!("Fondos insuficientes.");
        } else {
            self.saldo -= monto;
            println!("Retiro realizado por ${}", monto);
        }
    }

    // ==========================
    // Estado de cuenta
    // Muestra la información del cliente
    // ==========================
    fn estado_de_cuenta(&self) {
        println!("\n==============================");
        println!("{}", BANCO);
        println!("Estado de cuenta");
        println!("Nombre: {}", self.nombre);
        println!("Saldo: ${:.2}", self.saldo);
        println!("==============================\n");
    }
}

// ==========================
// Función principal
// Se prueban todos los métodos
// ==========================
fn main() {

    // Crear un objeto Cliente utilizando el constructor
    let mut cliente = Cliente::new();

    // Mostrar los valores iniciales
    println!("Valores iniciales");
    println!("Nombre: {}", cliente.get_nombre());
    println!("Saldo: ${}", cliente.get_saldo());

    println!();

    // Cambiar el nombre mediante el setter
    cliente.set_nombre(String::from("Juan Pérez"));

    // Asignar un saldo inicial mediante el setter
    cliente.set_saldo(1000.0);

    // Mostrar nuevamente los datos
    println!("Después de usar los setters");
    println!("Nombre: {}", cliente.get_nombre());
    println!("Saldo: ${}", cliente.get_saldo());

    println!();

    // Depositar dinero
    cliente.depositar(500.0);

    // Intentar retirar una cantidad válida
    cliente.retirar(300.0);

    // Intentar retirar más dinero del disponible
    cliente.retirar(2000.0);

    // Mostrar el estado final de la cuenta
    cliente.estado_de_cuenta();
}